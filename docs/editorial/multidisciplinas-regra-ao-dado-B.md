# Da regra de negócio ao dado válido — B. Domínio, ausência e decisões

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aula202 (tipos e entrada), aula204 (seleção e operadores), aula205 (alternativas discretas), aula603 (domínio e obrigatoriedade), aula608 (NULL e integridade); unidade A.
**Áreas:** Lógica de Programação e Modelagem de Dados. SQL ilustrativo, sem exigir SGBD, Java ou execução.

## Problema condutor

Uma coordenadora informa a capacidade de uma oficina. A entrada pode estar vazia, conter "dez", conter 0 ou conter 3 quando já existem quatro inscrições confirmadas. Todos esses casos precisam de tratamento, mas por motivos diferentes. Como construir decisões que não confundam ausência, formato, domínio e contexto? E por que uma restrição SQL que parece equivalente a uma condição em Portugol pode aceitar NULL?

## Objetivos

- Separar presença, interpretação, domínio e contexto.
- Construir tabela de decisão ordenada, identificando condições não avaliadas.
- Distinguir ausência, zero, texto vazio e estados explícitos.
- Avaliar AND, OR e NOT na lógica SQL de três valores.
- Explicar a diferença entre CHECK, NOT NULL e filtragem WHERE.
- Projetar testes que revelem validações insuficientes.

## 1. Quatro perguntas diferentes

As aulas202,603 e608 já distinguem tipo, domínio e ausência. Recuperamos essas distinções para construir um procedimento verificável.

| Etapa | Pergunta | Exemplo de falha |
|---|---|---|
| Presença | A informação exigida foi fornecida? | Campo obrigatório vazio |
| Interpretação | A entrada pode ser entendida no tipo esperado? | "dez" para capacidade inteira |
| Domínio | O valor pertence ao conjunto permitido? | Capacidade 0 |
| Contexto | A operação respeita o estado e as demais regras? | Reduzir capacidade a 3 com quatro confirmadas |

O formato textual não é o tipo armazenado. Nesta unidade, para capacidades, a política de entrada ilustrativa aceita texto com dígitos decimais ASCII, sinal opcional e espaços externos removidos. A conversão deve produzir um inteiro representável pela implementação. Uma entrada composta apenas por espaços externos é considerada ausente nesta política. Não se exige uma API específica. Rejeitar frações em vez de truncar. Após a conversão, a regra R2 exige inteiro positivo. Uma capacidade positiva pode ainda violar R9.

Não escolher limite máximo arbitrário como regra institucional. Limites técnicos do tipo precisam ser documentados separadamente.

## 2. Ausência não é um valor substituto

| Informação | Significado no exemplo |
|---|---|
| 0 | Quantidade conhecida igual a zero |
| "" | Cadeia com comprimento zero |
| "NULL" | Texto de quatro caracteres |
| NULL | Marcador SQL de ausência |
| CANCELADA | Situação explicitamente conhecida de inscrição |

O total de inscrições confirmadas pode ser zero. Capacidade zero é proibida pelo contrato. Uma inscrição CANCELADA não é uma inscrição inexistente, pois R4 conserva o vínculo.

Em um cenário complementar fictício, uma avaliação opcional de oficina pode admitir inteiros de 0 a 10 ou ausência quando ainda não foi informada. Zero representa avaliação efetivamente atribuída, não falta de avaliação. Caso seja necessário distinguir "ainda não avaliada" de "não se aplica", introduzir um estado explícito conforme requisito confirmado. Não adicionar esse atributo ao contrato R1–R11: serve apenas para estudar campos opcionais.

Um campo vazio na interface pode ser convertido em ausência se essa política estiver definida. Não é automaticamente NULL em armazenamento. Em SQL, texto vazio e NULL normalmente são distintos, embora existam diferenças entre SGBDs. Os exemplos numéricos desta unidade evitam depender desse comportamento específico.

## 3. Tabela de decisão com prioridade

Para uma oficina existente com capacidade atual 6 e quatro inscrições confirmadas, considere a operação Reduzir capacidade. O valor novo deve ser positivo, inferior ao atual e não inferior ao total confirmado. Se a intenção for alterar capacidade em qualquer direção, trata-se de outra operação, com contrato próprio.

| Caso | Presente? | Inteiro representável? | Positivo? | Menor que 6? | Pelo menos 4? | Decisão |
|---|---|---|---|---|---|---|
| D1 | Não | — | — | — | — | Rejeitar: ausência |
| D2 | Sim | Não | — | — | — | Rejeitar: interpretação |
| D3 | Sim | Sim | Não | — | — | Rejeitar: domínio |
| D4 | Sim | Sim | Sim | Não | — | Rejeitar: não é redução |
| D5 | Sim | Sim | Sim | Sim | Não | Rejeitar: ocupação |
| D6 | Sim | Sim | Sim | Sim | Sim | Aceitar |

O travessão significa que a etapa não precisa ser avaliada naquele caminho, não que o resultado seja falso. Cada linha define a primeira falha de acordo com a prioridade escolhida. Essa prioridade é uma decisão de apresentação; todas as regras aplicáveis continuam obrigatórias.

Exemplos independentes com o mesmo estado inicial: "" → D1; "dez" → D2; "0" → D3; "6" → D4; "3" → D5; "4" e "5" → D6. Se as operações forem sucessivas, recalcular com o estado atualizado.

Fragmento em Portugol, após presença e interpretação já verificadas, com variáveis inteiras declaradas:

```portugol
se (novaCapacidade <= 0)
{
    escreva("Capacidade deve ser positiva")
}
senao se (novaCapacidade >= capacidadeAtual)
{
    escreva("Valor nao caracteriza reducao")
}
senao se (novaCapacidade < confirmadas)
{
    escreva("Capacidade inferior a ocupacao")
}
senao
{
    escreva("Reducao permitida")
}
```

A mensagem não altera capacidade por si só. O fragmento apenas decide; a atualização será estudada em D. A cadeia senao se evita apresentar várias classificações concorrentes. Para situação de oficina, ABERTA e FECHADA são alternativas discretas; escolha/caso pode ser útil para despachar ações, mas caso contrario não substitui a verificação de domínio e contexto. R2 exige situação válida e obrigatória; o menu e o valor armazenado são informações diferentes.

## 4. Quando verdadeiro e falso não bastam

A aula608 introduz NULL, comparações desconhecidas e WHERE. Vamos aprofundar a lógica de três valores do SQL com V (verdadeiro), F (falso) e U (desconhecido, UNKNOWN).

Comparações comuns como capacidade > 0 produzem U se capacidade for NULL. Não significa que o valor seja zero nem que a comparação tenha sido demonstrada falsa. IS NULL testa ausência diretamente; IS NOT NULL testa presença.

| P | NOT P |
|---|---|
| V | F |
| F | V |
| U | U |

| P | Q | P AND Q | P OR Q |
|---|---|---|---|
| V | V | V | V |
| V | F | F | V |
| V | U | U | V |
| F | V | F | V |
| F | F | F | F |
| F | U | F | U |
| U | V | U | V |
| U | F | F | U |
| U | U | U | U |

Raciocínio: se uma parte de AND é falsa, o resultado é falso independentemente da outra; se uma parte de OR é verdadeira, o resultado é verdadeiro. Nos demais casos, a informação desconhecida pode impedir conclusão.

A lógica booleana estudada em Portugol utiliza verdadeiro e falso. Não tentar atribuir UNKNOWN a uma variável logico como se fosse um terceiro literal da linguagem. Para representar ausência em um algoritmo introdutório, usar informação separada sobre presença e só avaliar o valor quando disponível. A tabela descreve resultados lógicos, não promete ordem de avaliação das expressões pelo SGBD.

## 5. A mesma expressão, duas consequências

Considere a avaliação opcional do capítulo 2. A condição SQL ilustrativa nota BETWEEN 0 AND 10 equivale, neste exemplo numérico, a nota >= 0 AND nota <= 10. BETWEEN inclui extremos.

| Nota | Resultado da condição | WHERE seleciona? | CHECK isolado rejeita? |
|---|---|---|---|
| 0 | V | Sim | Não |
| 7 | V | Sim | Não |
| 10 | V | Sim | Não |
| -1 | F | Não | Sim |
| 11 | F | Não | Sim |
| NULL | U | Não | Não |

WHERE seleciona apenas linhas cuja condição é verdadeira. CHECK rejeita a linha quando a condição é falsa; resultado desconhecido normalmente não viola a restrição. Por isso a mesma expressão não produz a mesma política nesses dois contextos.

NOT (nota >= 0 AND nota <= 10) permanece U para NULL; uma busca por avaliações fora da faixa usando apenas essa negação não encontra as ausentes. Para incluir ausência em um diagnóstico, escrever nota IS NULL OR NOT (nota BETWEEN 0 AND 10).

Não escrever nota = NULL para testar ausência: a comparação ordinária não fornece verdadeiro nesse caso.

## 6. Da política à restrição

Fragmentos SQL ilustrativos de definição de coluna, não comandos completos para execução. Usaremos INTEGER e CHECK segundo o modelo relacional de estudo e sem escolher um SGBD específico.

Capacidade obrigatória de oficina, R2:

```sql
capacidade INTEGER NOT NULL CHECK (capacidade > 0)
```

Avaliação opcional de 0 a 10, cenário separado:

```sql
nota INTEGER CHECK (nota BETWEEN 0 AND 10)
```

Se a avaliação for obrigatória em outro cenário, acrescentar NOT NULL. Para R2 e R5, as situações permitidas podem ser descritas por NOT NULL e CHECK de pertencimento a conjunto, usando IN:

```sql
situacao VARCHAR(12) NOT NULL
    CHECK (situacao IN ('CONFIRMADA', 'CANCELADA'))
```

Esse fragmento representa a situação da inscrição (R5), não da oficina, que usa ABERTA/FECHADA. A largura 12 é suficiente para os valores escolhidos, não a regra de negócio por si só. A comparação textual e o comportamento de tipos dependem de configuração e SGBD; verificar a implementação real antes de afirmar garantia de formato exato.

O tipo, a obrigatoriedade e CHECK cuidam de aspectos distintos. Essas restrições não garantem R6, pois capacidade e número de confirmadas dependem de conjunto de registros. A condição contextual da tabela de decisão também não é substituída por CHECK(capacidade > 0). A unidade C tratará das regras coletivas e E dos mecanismos necessários.

## 7. Atividades de aplicação

Nove atividades autorais opcionais, resolvíveis por escrito.

### B1. Diagnóstico em quatro camadas

Uma oficina tem capacidade 8 e cinco confirmadas. Classifique "", "cinco", "-2", "4" e "5" como tentativa de redução de capacidade. Todas as tentativas são independentes.

Pista: separar interpretação de domínio e contexto.
Solução: ausência, interpretação, domínio, contexto (ocupação), aceita. A capacidade permanece 8 nos quatro primeiros casos; a última redução permite capacidade 5. Não interpretar "cinco" automaticamente.

### B2. Tabela de decisão incompleta

Um algoritmo rejeita capacidade não positiva e valores menores que o total confirmado, mas não verifica se a nova capacidade é menor que a atual. Com capacidade 6 e quatro confirmadas, proponha dois valores que revelem o defeito e um caso válido.

Pista: reduzir não é manter nem aumentar.
Solução: 6 e 7 são aceitos indevidamente como redução; 4 ou 5 é válido. Acrescentar condição novaCapacidade < capacidadeAtual. Aumento poderia ser permitido por outra operação.

### B3. A ausência foi inventada

No cenário de avaliação opcional, três pessoas informaram notas 0, 8 e nenhuma nota. Um sistema substitui ausência por zero. Explique a perda de significado e proponha uma representação.

Pista: nota zero é uma resposta real.
Solução: perde a distinção entre avaliação atribuída e ainda ausente. Preservar 0, 8 e NULL no modelo SQL; em algoritmo, usar indicador de presença separado. Não incluir zero fictício como fato observado.

### B4. Operações com desconhecido

Calcule U AND F, U OR V, NOT U e U AND V. Justifique um dos resultados.

Pista: falso determina AND; verdadeiro determina OR.
Solução: F, V, U, U. Por exemplo, AND não pode ser verdadeiro se um operando é falso, ainda que o outro seja desconhecido.

### B5. Filtrar e restringir

Uma coluna opcional nota recebe 10, 12 e NULL em três casos independentes. Para nota BETWEEN 0 AND 10, indique o resultado lógico, a seleção em WHERE e se CHECK rejeita.

Pista: UNKNOWN não é selecionado, mas não viola CHECK isolado.
Solução: 10 → V, seleciona, não rejeita; 12 → F, não seleciona, rejeita; NULL → U, não seleciona, não rejeita.

### B6. A restrição que esqueceu ausência

Um projetista declara capacidade INTEGER CHECK(capacidade > 0). Qual valor ausente expõe a falha em relação a R2? Corrija e dê dois outros testes.

Pista: CHECK não substitui obrigatoriedade.
Solução: NULL pode passar pelo CHECK isolado; acrescentar NOT NULL. Testar 0 rejeitado e 1 aceito quanto à regra de domínio, sem afirmar validade de qualquer operação de redução.

### B7. Conjunto discreto

Para situação da inscrição, o programa aceita qualquer cadeia não vazia. Proponha dois casos que demonstrem insuficiência e escreva a condição lógica para texto já recebido e interpretado.

Pista: R5 permite somente dois estados.
Solução: "PENDENTE" e "ABERTA" são não vazios mas proibidos. situacao == "CONFIRMADA" ou situacao == "CANCELADA", além da verificação de presença. Não confundir estado da oficina com estado da inscrição.

### B8. Negação e diagnóstico

Uma consulta pretende encontrar avaliações inválidas ou ausentes usando WHERE NOT (nota BETWEEN 0 AND 10). Em um conjunto com notas -1, 5 e NULL, quais são selecionadas? Corrija a condição.

Pista: NOT U continua U.
Solução: seleciona apenas -1; 5 produz F após negação, NULL produz U. Usar WHERE nota IS NULL OR NOT (nota BETWEEN 0 AND 10), que seleciona -1 e NULL. Ausência é legítima no cenário opcional, mas a consulta solicitada explicitamente deseja listá-la junto às inválidas para revisão.

### B9. Transferência: estoque e reserva

Um sistema fictício admite quantidade de estoque inteira não negativa e obrigatória. Um pedido de reserva exige quantidade inteira positiva, no máximo igual ao estoque disponível. Explique por que estoque 0 pode ser válido e pedido 0 não. Construa uma regra de domínio para cada um e dê um pedido positivo que falhe no contexto.

Pista: atributos distintos podem compartilhar tipo e ter domínios distintos.
Solução: estoque >= 0, pedido > 0, ambos obrigatórios e inteiros. Para estoque 2, pedido 3 viola contexto. CHECK sobre positividade do pedido sozinho não garante disponibilidade. Não substituir ausência por zero.

## 8. Síntese e continuidade

Uma decisão bem construída distingue informação ausente de valor inválido e domínio de contexto. Uma tabela de decisão torna explícita a prioridade de tratamento. SQL acrescenta UNKNOWN às comparações, de modo que a política de seleção e a política de restrição precisam ser interpretadas separadamente.

Na unidade C, passaremos de valores de uma ocorrência para regras de identidade, vínculos e conjuntos de registros. B e C podem ser estudadas em outra ordem após A.

## Registro editorial

Reconsultados capítulos de 202,204,205,603,608 e plano da trilha. Recuperação: tipos, seleção encadeada, alternativas discretas, domínio, obrigatoriedade e NULL. Complemento autoral: tabela de decisão ordenada, tabelas completas de lógica de três valores, comparação WHERE/CHECK e testes por camada. Nove exercícios próprios; sem IDs de runtime. Não reabertas apostilas originais, não executado SQL ou Portugol. Conferência do modelo lógico e cenários finitos em JavaScript, não teste de SGBD.
