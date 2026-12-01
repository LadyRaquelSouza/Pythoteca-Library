# Quando os números não são exatos — E. Domínio numérico e integridade dos dados

**Estado:** unidade editorial, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas603,608,307 e unidade D.
**Áreas:** Modelagem de Dados, Lógica, Java e representação numérica. SQL ilustrativo, sem execução obrigatória.

## Problema condutor

Um cadastro escolar aceita 10,004 e armazena 10,00. Uma lista de compras recebe 0,001 e armazena 0,00. O banco contém valores aparentemente válidos, mas as entradas obedeceram ao contrato? Como distinguir validade da representação, validade da entrada e integridade do estado?

## Objetivos

- Separar presença, sintaxe, conversão, faixa, escala, unidade e contexto.
- Interpretar precisão e escala de NUMERIC no PostgreSQL 18.
- Explicar coerção de escala, NULL e restrições de domínio.
- Distribuir garantias entre aplicação, restrições locais e regras de agregado.
- Construir dicionário e matriz de testes para M01.

## 1. Recuperação acadêmica: o domínio é parte do significado

603 distingue tipo, domínio e formato. O exemplo acadêmico de nota NUMERIC(4,2) possui domínio de 0 a 10, embora o tipo represente números fora desse intervalo. 608 distingue integridade de domínio, ausência, restrições e estado anterior/posterior. 307 separa entrada textual, conversão, cancelamento e validação. D define M01 com formato estrito e política de arredondamento.

Um tipo inteiro pode representar -3, mas quantidade de uma compra não admite -3. Um decimal 0,00 pode ser preço válido; ausência de preço não é desconto nem preço gratuito. Uma grandeza pode ter o valor numérico 12,50 em reais ou em centavos; a unidade faz parte de seu significado. Não transportar regras entre sistemas sem contrato.

## 2. Sete perguntas antes de aceitar

| Camada | Pergunta | Exemplo de falha |
|---|---|---|
| Presença | Existe entrada? | Diálogo cancelado |
| Sintaxe | O texto segue a gramática? | 1,25 quando M01 exige ponto |
| Conversão | É possível obter o tipo? | Inteiro excede faixa |
| Faixa | O valor pertence ao intervalo? | Quantidade 1001 |
| Escala | A granularidade é permitida? | Preço com três casas |
| Unidade | O significado da grandeza coincide? | Centavos enviados como reais |
| Contexto | O estado resultante respeita a regra? | Total da compra excedido |

As perguntas não impõem uma ordem universal de implementação: M01 verifica escala textual junto à sintaxe, antes de converter. Um preço 1.000 representa matematicamente 1, mas não possui o formato de entrada permitido. O texto 0001.00 é aceito; sua forma original não precisa ser preservada como valor decimal. Se a forma original for requisito de auditoria, modele campo textual separado e política de retenção; não guardar dados desnecessários.

## 3. Precisão e escala no banco

Para os exemplos, escolhemos explicitamente PostgreSQL 18. NUMERIC e DECIMAL são equivalentes nessa tecnologia. Na declaração usual NUMERIC(p,s), com 0 ≤ s ≤ p, p limita dígitos decimais e s fixa a escala da coluna; sobram p-s posições inteiras. Isso não equivale à precisão retornada pelo método BigDecimal.precision() de um valor individual.

NUMERIC(4,2) admite valores finitos de -99,99 a 99,99. A atribuição à coluna arredonda o valor para duas casas antes de verificar se a parte inteira cabe. Empates em numeric são arredondados afastando-se de zero. São regras documentadas do PostgreSQL 18, não promessa de portabilidade. Há ainda escalas negativas e escalas superiores à precisão nessa versão, fora do recorte desta unidade.

| Entrada numérica exata | Resultado previsto para NUMERIC(4,2) |
|---|---|
| 9,875 | 9,88 |
| -9,875 | -9,88 |
| 99,994 | 99,99 |
| 99,995 | Erro: 100,00 excede o tipo |
| 10,004 | 10,00 |
| 10,005 | 10,01 |

A coerção não preserva a escrita original nem garante rejeição de casas adicionais. O tipo permite NaN; infinitos não cabem nessa declaração limitada. Portanto a faixa finita é apenas parte da análise.

## 4. Restrições e ausência

Exemplo ilustrativo PostgreSQL 18, baseado na nota de 603:

```sql
CREATE TABLE avaliacao_exemplo (
    nota NUMERIC(4,2) NOT NULL,
    CONSTRAINT nota_intervalo CHECK (nota BETWEEN 0 AND 10)
);
```

CREATE TABLE define uma tabela, NOT NULL exige valor presente e CHECK impõe uma condição à linha. BETWEEN inclui extremos. A restrição avalia a nota convertida ao tipo da coluna: 10,004 pode ser aceita como 10,00, enquanto 10,005 torna-se 10,01 e é rejeitada. Se o requisito for rejeitar entrada com mais de duas casas ou qualquer valor original acima de 10, validar antes da coerção. Não usar esta tabela como prova de que a entrada original era válida.

SQL usa lógica de três valores: CHECK aceita condição verdadeira ou desconhecida; NULL pode produzir desconhecido em comparações. Por isso CHECK de intervalo não substitui NOT NULL. Zero é valor presente e está no domínio da nota. PostgreSQL ordena NaN acima dos valores numéricos não NaN e considera NaN igual a NaN; consequentemente o limite superior finito do CHECK rejeita NaN. Não transportar para SQL o comportamento de NaN == NaN do Java.

## 5. Dicionário de dados M01

Contrato fictício de D. O modelo abaixo usa apenas valores monetários BRL, não generaliza para outras moedas.

| Campo | Representação conceitual / Java | Domínio | Tipo PostgreSQL ilustrativo |
|---|---|---|---|
| preco_unitario | decimal / BigDecimal | 0,00–9999,99, duas casas | NUMERIC(6,2) |
| quantidade | inteiro / int | 1–1000 | INTEGER |
| desconto_percentual | inteiro / seleção | 0 ou 10 | INTEGER |
| subtotal | decimal derivado | preço × quantidade, 0–9999990,00 | NUMERIC(9,2), se armazenado |
| liquido | decimal derivado | subtotal × fator, HALF_UP por linha | NUMERIC(9,2), se armazenado |
| total | decimal derivado | soma dos líquidos, 0–9999999,99 | NUMERIC(9,2), se armazenado |

Todos os valores são obrigatórios quando uma linha é aceita. Subtotal, líquido e total podem ser calculados em vez de armazenados; se armazenados, precisam permanecer consistentes com as origens. A escolha de armazenar derivados é uma decisão de projeto, não uma exigência desta trilha. Desconto expresso em pontos percentuais inteiros, não fator decimal. No cálculo, 10 corresponde ao fator 0,90.

## 6. Garantias locais e globais

Esboço PostgreSQL 18 de uma linha já validada pela aplicação. É um exemplo parcial, não esquema de compras completo.

```sql
CREATE TABLE linha_exemplo (
    preco_unitario NUMERIC(6,2) NOT NULL
        CHECK (preco_unitario BETWEEN 0 AND 9999.99),
    quantidade INTEGER NOT NULL
        CHECK (quantidade BETWEEN 1 AND 1000),
    desconto_percentual INTEGER NOT NULL
        CHECK (desconto_percentual IN (0, 10)),
    liquido NUMERIC(9,2) NOT NULL
        CHECK (liquido BETWEEN 0 AND 9999990.00),
    CHECK (liquido = round(
        preco_unitario * quantidade *
        CASE WHEN desconto_percentual = 10
             THEN 0.90 ELSE 1.00 END, 2))
);
```

CASE escolhe um fator e round(valor,2) arredonda o numeric. A restrição de igualdade confere o líquido com os demais campos da mesma linha. As faixas finitas e NOT NULL excluem valores especiais e ausência nos campos obrigatórios. Essa tabela não garante formato textual de origem, nem identidade de uma compra, nem soma de todas as linhas. A coerção de escala pode acontecer também no líquido fornecido. Por isso não se deve tratá-la como implementação integral de M01.

Exemplo de contraexemplo global: duas linhas válidas de 6000000,00 cada (preço 6000,00, quantidade 1000, sem desconto) somam 12000000,00, excedendo o máximo de M01. Nenhuma restrição isolada de linha percebe isso. PostgreSQL não suporta CHECK como garantia que consulte outras linhas. No projeto escrito ou console de F, calcular o candidato total e aceitar linha e total juntos apenas se o limite for respeitado. Em persistência multiusuário seria necessário mecanismo transacional e estratégia de concorrência adequados; não serão implementados aqui.

| Regra | Onde verificar |
|---|---|
| Gramática ASCII e cancelamento | Aplicação, antes de converter |
| Faixa e obrigatoriedade | Aplicação e banco |
| Cálculo por linha | Aplicação; restrição local pode conferir |
| Limite agregado e atualização conjunta | Operação que controla o conjunto |
| Apresentação BRL | Interface, sem mudar valor |

## 7. Atividades de aplicação

### E1. Classificação
Nota 25,50 cabe em NUMERIC(4,2)? Pista: duas posições inteiras.
Solução: sim, mas viola domínio escolar 0–10.

### E2. Coerção
Preveja armazenamento de 99,994 e 99,995 em NUMERIC(4,2).
Pista: arredondar antes de verificar a parte inteira.
Solução: 99,99 e erro por 100,00 não caber.

### E3. Fronteira de negócio
Com a tabela de notas, compare 10,004 e 10,005.
Pista: CHECK vê valor convertido.
Solução: 10,00 aceito; 10,01 rejeitado. Contrato de entrada mais estrito deve atuar antes.

### E4. Ausência
CHECK (nota BETWEEN 0 AND 10) sozinho rejeita NULL?
Pista: desconhecido não viola CHECK.
Solução: não; adicionar NOT NULL se obrigatório. Zero continua válido.

### E5. NaN
Uma nota NaN passa no CHECK com limite superior 10 em PostgreSQL 18?
Pista: NaN é ordenado acima dos não NaN.
Solução: não. Não usar a semântica Java para justificar.

### E6. Escala
Escolha NUMERIC para preço máximo 9999,99.
Pista: quatro posições inteiras e duas fracionárias.
Solução: NUMERIC(6,2), mais restrição de domínio e validação textual separada.

### E7. Texto versus valor
M01 recebe "0001.00" e "1.000". Ambos valem um; ambos aceitos?
Pista: exatamente duas casas no formato.
Solução: somente o primeiro. O banco numérico não reconstrói a grafia original.

### E8. Unidade
Preço textual 1250 foi enviado por serviço que usa centavos, mas o destino espera reais e duas casas. O que fazer?
Pista: não confundir valor, unidade e formato.
Solução: rejeitar a entrada direta M01 e definir adaptação explícita de centavos para "12.50", após validar a origem. Não dividir automaticamente sem conhecer o contrato.

### E9. Campo derivado
Preço 12,50, quantidade 3, desconto 10%, líquido informado 33,74.
Pista: 37,50 × 0,90.
Solução: líquido correto 33,75; rejeitar inconsistência.

### E10. Regra global
Duas linhas de 6000000,00 satisfazem as faixas locais. A segunda deve ser aceita?
Pista: total máximo 9999999,99.
Solução: não; preservar primeira linha e total 6000000,00.

### E11. Matriz de testes
Para total inicial 9999999,98, testar independentemente linha 0,01, linha 0,02, preço ausente e quantidade 0.
Pista: sem desconto; reiniciar estado.
Solução: aceita 9999999,99; demais rejeitadas e total permanece 9999999,98. Categorias: limite, ausência e domínio.

### E12. Projeto de garantias
Por que validar somente no formulário é insuficiente? Por que somente no banco também não basta?
Pista: entrada textual, outros clientes e regras agregadas.
Solução: outros caminhos podem contornar formulário; banco deve proteger invariantes persistidos. O banco tipado pode perder evidência de sintaxe original e restrições locais não asseguram agregado. Definir responsabilidades complementares.

## 8. Síntese e continuidade

Tipo, domínio e formato não são sinônimos. A coerção pode transformar uma entrada inválida em valor aparentemente admissível; restrições verificam o estado que recebem. Regras locais e globais exigem mecanismos distintos. F integrará os contratos em uma lista de compras verificável sem exigir SQL, interface gráfica ou persistência.

## Registro editorial

Reconsultados capítulos de 603,608,307 e planejamento; apostilas originais não reabertas. Consultada documentação oficial [PostgreSQL 18: Numeric Types](https://www.postgresql.org/docs/18/datatype-numeric.html) e [Constraints](https://www.postgresql.org/docs/18/ddl-constraints.html). Exemplos e exercícios autorais. Conferência matemática em JavaScript/BigInt: 200011 entradas exatas em milésimos entre -100,005 e 100,005, arredondamento a centavos por duas fórmulas equivalentes, 10009 resultados no intervalo 0–10 e 190002 fora. Essa classificação é apenas modelo matemático de coerção e intervalo; não execução PostgreSQL, nem teste de NULL ou NaN. SQL ilustrativo revisado contra documentação, não executado. CI pendente; manifestos, runtime e banco transversal preservados.
