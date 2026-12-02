# Biblioteca de empréstimos — A. Requisitos, fatos e regras do domínio

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas204,205,608,612. Etapa 7. Entrega escrita suficiente.

## Objetivos

- Distinguir requisitos, restrições, fatos e hipóteses.
- Preservar regras R1–R11 e políticas adicionais B01.
- Especificar operações, invariantes e estados derivados.
- Elaborar rastros e critérios de aceitação sem alterar estado em rejeição.

## 1. Do problema à operação

A aula 612 propõe uma biblioteca comunitária com obras, edições, exemplares, leitores e empréstimos. B01 retoma esse cenário, não cria um modelo concorrente. A aula 204 usa condições para selecionar caminhos; a 205 distingue seleção por opções discretas de condições combinadas; a 608 descreve integridade de domínio, entidade, referência e regras adicionais. A integração aqui é a transformação de um requisito em decisão e efeito verificáveis.

Um requisito funcional descreve uma capacidade, por exemplo registrar retirada ou devolução. Uma restrição delimita estados/operações admissíveis, por exemplo impedir dois empréstimos ativos do mesmo exemplar. Um dado representa um fato, como a data de retirada de E1. Uma hipótese delimita o recorte, como um agente sequencial por sessão. Não confundir desejo de interface com regra de negócio: botão desabilitado não é garantia suficiente de integridade. Não exigir tela, banco, arquivos ou código nesta unidade.

O núcleo B01 controla retiradas e devoluções sobre cadastro inicial fictício fixo, consulta disponibilidade e histórico. Não controla compras, multas, reservas, login, dados pessoais, empréstimo digital ou limite de quantidade por leitor. Nenhuma regra universal de biblioteca é presumida. Java 8 permanece referência curricular para C/D, mas aqui a resolução escrita basta.

## 2. Identidade, fatos e regras recuperadas

Uma obra é o objeto intelectual cadastrado; uma edição registra uma versão/publicação; um exemplar é a unidade física individual; leitor é a pessoa fictícia identificada; empréstimo é um evento identificado que liga leitor e exemplar e guarda datas. Dois títulos iguais não provam identidade de obra. Duas edições da mesma obra não são o mesmo exemplar. O nome exibido não identifica leitor de forma única.

As regras abaixo recuperam a prática autoral da aula 612 (não regras universais ou exigência docente adicional). Seus IDs serão mantidos na rastreabilidade da trilha.

| Regra | Condição preservada | Exemplo de verificação |
|---|---|---|
| R1 | obra tem identidade; título pode repetir | O1/O2 Atlas são distintos |
| R2 | edição pertence a uma obra; obra 0..N edições | D1/D2 referenciam O1 |
| R3 | exemplar pertence a uma edição; edição 0..N exemplares | X1/X2 referenciam D1 |
| R4 | leitor pode existir sem empréstimo | L3 inicialmente sem histórico |
| R5 | empréstimo referencia exatamente um leitor e um exemplar | E1 liga L1/X2 |
| R6 | leitor e exemplar admitem vários empréstimos históricos | reempréstimo recebe ID novo |
| R7 | retirada e prevista obrigatórias; devolução opcional; prevista/devolução não anteriores à retirada | igualdade de datas permitida |
| R8 | exemplar tem no máximo um empréstimo ativo | recusar nova retirada de X2 enquanto E1 ativo |
| R9 | leitor inativo não inicia empréstimo; histórico permanece | L2 não retira, E2 conservado |
| R10 | exemplar baixado não inicia empréstimo | X3 rejeitado |
| R11 | patrimônio obrigatório e único | P001 não pode identificar dois exemplares |

R8 restringe subconjunto ativo, não histórico inteiro. R9 e R10 restringem início de novo empréstimo; não autorizam apagar histórico. Em B, essas condições orientarão o esquema, e em C/D as operações e validações.

## 3. Políticas adicionais e fronteiras

O [planejamento B01](multidisciplinas-biblioteca.md) complementa 612 com condições autorais para tornar o laboratório determinístico. Não alterar as onze regras anteriores nem atribuir as seguintes à professora.

| ID | Política adicional B01 |
|---|---|
| B01-P01 | cadastro fixo previamente validado; IDs positivos, imutáveis e únicos por entidade; novo empréstimo recebe ID positivo não utilizado |
| B01-P02 | textos obrigatórios não vazios; patrimônio comparado exatamente; título/nome repetíveis; ano de edição opcional, se presente 1..9999; descrição obrigatória |
| B01-P03 | entrada textual de ID na interface: decimal ASCII canônico de 1 a 2147483647, sem sinal/espaço/zero inicial |
| B01-P04 | data ISO YYYY-MM-DD com ano 0001..9999 e data existente; referência explícita igual/posterior a todos os eventos do estado |
| B01-P05 | eventos em ordem não decrescente de data, considerando retirada/devolução como data do evento; empate permitido e sequência de operações define ordem |
| B01-P06 | retirada cria evento novo somente após validação integral; devolução preenche data de evento ativo, preservando demais fatos; rejeição preserva estado |
| B01-P07 | histórico não é excluído; inativação/baixa não são operações obrigatórias da sessão; futura baixa exige ausência de ativo, como política proposta |
| B01-P08 | sessão única, agente sequencial, memória; sem persistência, JDBC ou garantia de concorrência |

Separar formato, domínio e contexto: "01" pode representar numericamente 1, mas não satisfaz P03; "2026-02-30" tem aparência de data ISO, mas data inexistente; ID 3 válido não garante entidade existente; L2 existe, mas está inativo. Não normalizar entrada silenciosamente. IDs em diferentes entidades podem repetir número sem colisão. Textos fictícios ASCII não impõem ASCII a nomes reais. Ano ausente não é zero.

Data de referência serve para consulta de estado, não é relógio do sistema nem necessariamente a data prevista. Datas futuras de previsão são admissíveis; a referência precisa cobrir eventos registrados, não todas as previsões. Não produzir relatório retroativo de estado atual como se houvesse histórico completo de alterações cadastrais.

## 4. Estado válido e operações de domínio

Invariante é condição que deve permanecer verdadeira em cada estado aceito: identidade/referências válidas, domínios coerentes e no máximo um ativo por exemplar. Pré-condição é o que deve valer antes de uma operação; pós-condição descreve o resultado. A decisão condicional recupera 204; a seleção de operação (retirar, devolver, consultar) recupera 205. Escolher opção não significa que a operação é autorizada.

Retirar(id novo, id leitor, id exemplar, retirada, prevista): requer IDs/datas válidos, empréstimo inexistente com esse ID, leitor existente e ativo, exemplar existente em_acervo, sem ativo, prevista >= retirada, retirada >= último evento. Sucesso acrescenta exatamente um empréstimo com devolução ausente, preserva demais entidades e histórico. Rejeição mantém estado anterior integralmente. Devolver(id empréstimo,data): exige existente e ativo, data válida >= retirada e >= último evento. Sucesso modifica apenas devolução daquele empréstimo (e os valores derivados passam a refletir a mudança). Não exige leitor ativo ou exemplar em_acervo para encerrar empréstimo ativo de um conjunto inicial admissível segundo 612. Segunda devolução rejeitada. Consulta não modifica estado.

Pseudocódigo conceitual (não programa completo, sem prioridade de mensagens ainda):
```text
selecionar operação
  RETIRAR:
    se todas as pré-condições de retirada forem verdadeiras
      acrescentar um novo empréstimo ativo
    senão rejeitar sem alterar estado
  DEVOLVER:
    se todas as pré-condições de devolução forem verdadeiras
      preencher devolução do evento existente
    senão rejeitar sem alterar estado
  CONSULTAR:
    calcular informações derivadas sem modificar estado
  outra opção:
    rejeitar sem alterar estado
```

Se várias condições falharem, A exige rejeição sem efeito, não mensagem única. C definirá ordem de validação determinística antes de implementar. Não acessar dados de referência inexistente: conferir existência antes de estado. Sem agente concorrente, a validação integral precede a alteração; isso não garante transação de banco ou durabilidade. Exceções inesperadas e falhas de infraestrutura não são o foco do contrato sequencial.

## 5. Informações derivadas e tempo

Ativo(e) = devolucao ausente. Disponivel(x) = situacao em_acervo E não existe empréstimo ativo de x. Atrasado(e,referencia) = ativo(e) E prevista anterior à referencia. Não armazenar disponibilidade, atraso e ativo como fatos independentes. Empréstimo encerrado não aparece como ativo ou atrasado na consulta atual, ainda que tenha sido devolvido depois da previsão; eventual análise de atraso histórico seria requisito distinto.

Exemplos com referência 2026-06-10: retirada em 2026-06-01, prevista 2026-06-09, sem devolução: ativo e atrasado. Prevista 2026-06-10: ativo, não atrasado. Prevista 2026-06-11: ativo, não atrasado. Devolução em 2026-06-10 para o primeiro: encerrado, não atrasado atualmente. Exemplar baixado sem ativo: indisponível; exemplar em_acervo sem ativo: disponível. Não inferir disponível apenas da ausência de ativo. Datas válidas do intervalo ISO podem ser ordenadas cronologicamente; C ensinará LocalDate e validação de calendário, sem comparar texto arbitrário.

Condições de fronteira: prevista = retirada é permitida; devolução = retirada é permitida se respeitar cronologia global; dois eventos no mesmo dia são admitidos em sequência. Uma tentativa rejeitada não avança o último evento nem consome ID novo. No estado vazio de empréstimos, não existe último evento; não inventar uma data sentinela que impeça retirada válida. B01 não exige cadastro vazio como fixture de referência, mas essa regra torna a pré-condição coerente.

## 6. Laboratório escrito: fixture e rastreabilidade

Dados fictícios do planejamento; apelidos O/D/X/L/E distinguem tipos na exposição, IDs efetivos são inteiros.

| Obra | Título |
|---|---|
| O1 | Atlas |
| O2 | Atlas |

| Edição | Obra | Ano | Descrição |
|---|---|---|---|
| D1 | O1 | 2020 | Primeira |
| D2 | O1 | ausente | Revisada |
| D3 | O2 | 2021 | Unica |

| Exemplar | Edição | Patrimônio | Situação |
|---|---|---|---|
| X1 | D1 | P001 | em_acervo |
| X2 | D1 | P002 | em_acervo |
| X3 | D2 | P003 | baixado |
| X4 | D3 | P004 | em_acervo |

| Leitor | Nome | Ativo |
|---|---|---|
| L1 | Leitor A | sim |
| L2 | Leitor B | não |
| L3 | Leitor A | sim |

| Empréstimo | Leitor | Exemplar | Retirada | Prevista | Devolução |
|---|---|---|---|---|---|
| E1 | L1 | X2 | 2026-06-01 | 2026-06-09 | ausente |
| E2 | L2 | X1 | 2026-05-01 | 2026-05-05 | 2026-05-04 |

Referência inicial e da sequência 2026-06-10; último evento inicial 2026-06-01. Todas as operações da sequência em 2026-06-10, previsões indicadas. Conferir referências, IDs/patrimônios únicos, datas, no máximo um ativo. L2 inativo conserva E2. Não confundir ausência de devolução com texto vazio armazenado.

| Passo | Operação | Disponíveis | Ativos | Atrasados | Encerrados |
|---|---|---|---|---|---|
| S0 | inicial | X1,X4 | E1 | E1 | E2 |
| S1 | retirar E3 L3/X1, prevista 17/06 | X4 | E1,E3 | E1 | E2 |
| S2 | tentar E4 L1/X1, prevista 17/06; rejeitar R8 | X4 | E1,E3 | E1 | E2 |
| S3 | devolver E1 | X2,X4 | E3 | nenhum | E1,E2 |
| S4 | retirar E4 L1/X2, prevista 10/06 | X4 | E3,E4 | nenhum | E1,E2 |
| S5 | devolver E4 | X2,X4 | E3 | nenhum | E1,E2,E4 |
| S6 | retirar E5 L1/X2, prevista 17/06 | X4 | E3,E5 | nenhum | E1,E2,E4 |

Todas as datas abreviadas da tabela pertencem a junho de 2026. E4 foi reutilizado após rejeição porque não havia sido criado. E1/E4/E5 repetem par L1/X2 sem violar R6. Total inicial 2 empréstimos, final 5; ativos+encerrados = total; atrasados é subconjunto de ativos, não somar como categoria disjunta. Disponíveis inicial 2, final 1; X3 sempre baixado. A tabela foi conferida por simulação editorial independente das contagens, não por implementação Java completa ou teste de SGBD.

Casos independentes previstos, restaurando S0 antes de cada tentativa: A-T01 retirada E3 L3/X1 válida; A-T02 leitor inexistente; A-T03 L2 inativo; A-T04 X2 ocupado; A-T05 X3 baixado; A-T06 prevista anterior; A-T07 data inexistente; A-T08 ID de evento já utilizado; A-T09 retirada anterior ao último evento; A-T10 devolver E1 validamente; A-T11 devolver E2 novamente; A-T12 devolver E1 antes da retirada. Nos inválidos, todo estado permanece S0; nos válidos, indicar novo evento ou devolução e valores derivados. Usar datas 2026-06-10/17 quando não se testa data; IDs e referências válidos quando não são foco. A-T09 pode usar retirada 2026-05-31 e prevista 2026-06-17; A-T12 devolução 2026-05-31. Esses 12 cenários são previstos, não executados como testes completos.

Entregar tabela de requisitos/regras, pré/pós-condições, rastros de S0–S6, matriz de 12 casos, relação de cada caso com R/P e distinção entre previsto e observado. Oito critérios: identidade correta; R1–R11 preservadas; políticas adicionais separadas; pré/pós-condições explícitas; rejeição sem alteração; estados derivados e referência; contagens coerentes; escopo e evidências delimitados.

## 7. Atividades de aplicação

### A1. Identidade
O1 e O2 têm título Atlas. Devem ser fundidas?
Pista: R1.
Solução: Não; IDs distinguem obras.

### A2. Edição
D1 e D2 pertencem a O1. Isso viola regra?
Pista: R2.
Solução: Não; uma obra admite várias edições.

### A3. Exemplar
X1 e X2 da mesma edição podem compartilhar patrimônio?
Pista: R11.
Solução: Não; patrimônio obrigatório e único.

### A4. Leitor
L1 e L3 têm mesmo nome. São o mesmo leitor?
Pista: Identidade.
Solução: Não; IDs distintos.

### A5. Histórico
L3 sem empréstimo em S0 viola integridade?
Pista: R4.
Solução: Não.

### A6. Ativo
Qual empréstimo ativo inicial?
Pista: Devolução ausente.
Solução: E1.

### A7. Atraso
E1 atrasado já está encerrado?
Pista: Ativo e atraso.
Solução: Não; continua ativo.

### A8. Referência
Prevista igual a 10/06 e referência 10/06: atraso?
Pista: Anterior estrita.
Solução: Não.

### A9. Disponibilidade
X3 sem ativo está disponível?
Pista: Situação.
Solução: Não; baixado.

### A10. Inatividade
L2 pode retirar X4 em S0?
Pista: R9.
Solução: Não; preservar E2.

### A11. Retirada
E3 L3/X1 com datas de S1 é admissível?
Pista: Pré-condições.
Solução: Sim; cria evento ativo novo.

### A12. Dupla retirada
S2 pode acrescentar E4?
Pista: R8.
Solução: Não; X1 já tem E3 ativo.

### A13. ID
E4 pode ser usado em S4 após rejeição S2?
Pista: Sem efeito parcial.
Solução: Sim; ID não foi consumido.

### A14. Devolução
Devolver E1 remove a linha histórica?
Pista: Pós-condição.
Solução: Não; preencher devolução.

### A15. Cronologia
Data prevista igual à retirada viola R7?
Pista: Igualdade.
Solução: Não.

### A16. Formato
ID textual 01 é aceito pela política B01?
Pista: P03.
Solução: Não; não é canônico.

### A17. Contagem
Quantos ativos, atrasados e encerrados em S6?
Pista: Tabela.
Solução: 2 ativos, 0 atrasados, 3 encerrados.

### A18. Escopo
Validação sequencial em memória garante concorrência de dois atendentes?
Pista: P08.
Solução: Não; requer estratégia adicional fora do núcleo.

## 8. Síntese e continuidade

O significado do domínio deve permanecer estável quando passa de requisitos à decisão e aos dados. A seleção escolhe operação, condições autorizam, pós-condições descrevem mudanças, invariantes protegem estados aceitos. Ativo, disponibilidade e atraso são derivados; histórico não é apagado ao devolver. Identificadores não são aparência.

Em B, traduziremos as cinco entidades e R1–R11 para esquema relacional e restrições, vinculando cada uma às operações e aos testes. Em C, detalharemos ordem de validação, objetos e eventual referência Java 8 headless. Nesta unidade nenhuma implementação obrigatória, instalação, SQL, persistência ou GUI. As expansões e revisão futura Java/Swing permanecem preservadas.

## Registro editorial

Reconsultados capítulos pertinentes de [204](../../modules/aula204.json) (1,6,7), [205](../../modules/aula205.json) (1,5,8), [608](../../modules/aula608.json) (1,2,6,8) e [612](../../modules/aula612.json) (1,2,4,8). Apostilas originais não reabertas. R1–R11 recuperadas da prática autoral de 612; políticas B01-P01–P08, rastros, 12 casos e critérios são complementos editoriais. Contagens S0–S6 conferidas em simulação auxiliar de estado em JavaScript; não equivale a implementação integral, execução Java, validação de todos os inválidos ou banco. Nenhum fonte Java completo ou teste GUI. Java 8 curricular, contrato B01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
