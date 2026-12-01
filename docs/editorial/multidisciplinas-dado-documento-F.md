# Do dado ao documento — F. Projeto integrador: correspondências verificáveis

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** unidades A–E; nenhuma aula-base adicional.
**Áreas:** Lógica de Programação, Modelagem de Dados e Tecnologia da Informação. Projeto opcional, realizável por escrito. Word 2016 desktop PT-BR é a referência de prática, não requisito. Nenhuma entrega ou impressão real.

## Problema condutor

Uma instituição fictícia precisa elaborar avisos para um encontro de estudos das turmas A e B. A equipe deve entregar uma especificação verificável, não apenas documentos visualmente agradáveis. O desafio é aplicar o que foi aprendido em L01 a outro conjunto de dados, com critério diferente e novo documento principal.

## 1. Novo contrato e origem

O cadastro S1 utiliza os mesmos seis atributos e domínios de A. ID textual D seguido de três algarismos ASCII, obrigatório e único; nome obrigatório, não vazio nem só espaços; turma A ou B; situacao ATIVO ou INATIVO; autorizacao SIM ou NAO; tratamento opcional. Célula vazia em tratamento representa ausência; texto apenas de espaços é inválido; literal NULL exige esclarecimento. Cabeçalhos exatos e únicos, uma posição por atributo e associação por nome. Validar toda a origem antes de selecionar.

Regra L02: selecionar ATIVO E SIM, independentemente da turma. Um documento lógico por ID elegível. Ordenar por ID para conferência, não por nome. Derivar saudacao de tratamento + espaço + nome, ou Olá, + espaço + nome quando ausente. A exclamação pertence ao modelo, não à fonte preparada. Autorizacao é regra fictícia de elaboração, não consentimento para envio real.

Estado S1-v1 (dados inteiramente fictícios, em ordem propositalmente não crescente):

| id_destinatario | nome | turma | situacao | autorizacao | tratamento |
| --- | --- | --- | --- | --- | --- |
| D017 | Alex Costa | B | ATIVO | SIM |  |
| D011 | Alex Costa | A | ATIVO | SIM | Prezado |
| D019 | Bia Lima | B | INATIVO | SIM |  |
| D012 | Noa Reis | A | ATIVO | NAO |  |
| D014 | Iara Melo | B | ATIVO | SIM | Prezada |
| D013 | Alex Costa | A | ATIVO | SIM |  |
| D016 | Rui Alves | A | INATIVO | SIM | Prezado |
| D018 | Lia Nunes | B | ATIVO | NAO |  |

O novo evento será em 15/12/2026 às 10h, na Biblioteca de treino (instituição fictícia). Data, horário e local são fixos. Não acrescentar endereço, CPF, e-mail, situação ou autorização aos avisos. O ID aparece para reconciliação pedagógica. Nenhum evento real está sendo anunciado.

## 2. Entrega 1 — dicionário e validação

Elaborar um dicionário para os seis atributos, explicitando tipo, significado, domínio, obrigatoriedade e unicidade. Conferir S1 integralmente e justificar por que três ocorrências chamadas Alex Costa podem coexistir.

Investigar separadamente quatro alterações hipotéticas em cópias de S1: D017 passa a D011; nome de D019 fica vazio; tratamento de D013 passa a NULL literal; turma de D018 passa a C. Registrar a decisão de preparação em cada caso, sem corrigir por suposição nem excluir silenciosamente registros. Retornar ao S1 original válido para as próximas entregas.

## 3. Entrega 2 — seleção e fonte preparada

Traduzir L02 em condição lógica, produzir tabela de decisão por ID e justificar cada exclusão. Comparar com a regra L01 e com uma implementação que usa OU em vez de E. Não confundir registros válidos com registros elegíveis.

Derivar as saudações, preservar IDs, escolher exatamente id_destinatario, nome, turma e saudacao e ordenar por ID. Demonstrar que o original não foi alterado. Explicar o efeito de projetar apenas nome como conjunto relacional, e por que isso não é fonte adequada. Identificar um teste que distingue a regra nova de reutilização indevida do filtro turma A.

## 4. Entrega 3 — modelo e resultados previstos

Construir um documento parametrizado M02 contendo título AVISO — ENCONTRO DE ESTUDOS, rótulos de destinatário e identificador, saudação com exclamação, frase de convite com turma variável, data/horário/local fixos e encerramento Coordenação acadêmica — exercício fictício. Usar os quatro campos previstos. Apresentar o mapa de correspondência, a estrutura de título e parágrafos e as previsões completas para cada ID elegível.

Descrever o roteiro Word 2016 da unidade D: Correspondências > Iniciar Mala Direta > Cartas; Selecionar Destinatários; conferir a lista preparada; inserir campos funcionais; visualizar todos; Concluir e Mesclar > Editar Documentos Individuais, quando disponível, para todos os selecionados. Não exigir Excel, SQL, macros, instalação ou envio. Se executar, registrar ambiente e resultados; se não executar, declarar não executado. Marcadores escritos entre guillemets são notação conceitual, não campos funcionais.

## 5. Entrega 4 — reconciliação e diagnóstico

Preparar matriz de identidade, multiplicidade e conteúdo para o lote esperado. Examinar cenários independentes:

1. A saída apresenta IDs D011,D011,D014,D017, com textos corretos para cada ID apresentado.
2. Todos os IDs esperados aparecem uma vez, mas D013 recebe a saudação de D011.
3. A saída apresenta D011,D013,D014,D018; textos compatíveis com os respectivos registros originais, inclusive o indevido.
4. O modelo usa A literalmente no lugar do campo turma.
5. O modelo usa Alex Costa literalmente no lugar do campo nome.
6. A origem é legitimamente corrigida: D014 passa a Iara de Melo, sem mudar ID ou tratamento. Um resultado antigo é apresentado como atual.
7. Um único DOCX agrega todas as correspondências e o estudante pretende compartilhar uma cópia integral com cada pessoa.
8. A fonte válida passa a ter todos os destinatários INATIVO; um resultado antigo ainda contém avisos.

Para cada caso indicar propriedade violada, evidência, hipótese e correção proposta. Não inventar falhas observadas no Word. Identificar versões de origem, regra, fonte, principal e saída; registrar pendências de layout, acessibilidade, comentários, alterações, metadados e formato. O exercício termina na conferência, não na distribuição.

## 6. Solução de referência

### Entrega 1

| Atributo | Significado | Tipo e domínio | Obrigatoriedade/identidade |
|---|---|---|---|
| id_destinatario | Código da ocorrência | Texto D + três algarismos ASCII | Obrigatório e único |
| nome | Nome cadastrado | Texto não vazio nem só espaços | Obrigatório, pode repetir |
| turma | Turma registrada | Texto A ou B | Obrigatório |
| situacao | Estado cadastral | Texto ATIVO ou INATIVO | Obrigatório |
| autorizacao | Elegibilidade fictícia de elaboração | Texto SIM ou NAO | Obrigatório |
| tratamento | Forma de tratamento fornecida | Texto válido ou ausência; NULL literal a esclarecer | Opcional |

Cada registro contém uma posição por atributo. S1 válido tem oito registros e seis atributos. D011,D013,D017 têm mesmo nome e IDs distintos. As quatro alterações hipotéticas interrompem a preparação: ID duplicado, nome obrigatório ausente, tratamento ambíguo, turma fora do domínio. Mesmo D019 e D018, inelegíveis, devem ser validados. Nenhuma alteração hipotética é incorporada a S1.

### Entrega 2

Condição para registros válidos: (situacao == "ATIVO") e (autorizacao == "SIM"). Tabela em ordem de ID:

| ID | ATIVO | SIM | Decisão |
|---|---|---|---|
| D011 | V | V | Incluir |
| D012 | V | F | Excluir: autorização |
| D013 | V | V | Incluir |
| D014 | V | V | Incluir |
| D016 | F | V | Excluir: situação |
| D017 | V | V | Incluir |
| D018 | V | F | Excluir: autorização |
| D019 | F | V | Excluir: situação |

L01 aplicado a S1 incluiria somente D011,D013; D014 ou D017 distingue o filtro indevido de turma A. ATIVO OU SIM incluiria os oito registros neste estado. A negação da condição correta, no domínio validado, é INATIVO OU NAO; validar a turma continua obrigatório. A fonte correta tem quatro linhas e quatro colunas; o cadastro permanece com oito linhas e seis colunas.

| id_destinatario | nome | turma | saudacao |
| --- | --- | --- | --- |
| D011 | Alex Costa | A | Prezado Alex Costa |
| D013 | Alex Costa | A | Olá, Alex Costa |
| D014 | Iara Melo | B | Prezada Iara Melo |
| D017 | Alex Costa | B | Olá, Alex Costa |

Projeção relacional apenas de nome produz dois valores distintos (Alex Costa, Iara Melo); a cópia tabular pode manter quatro linhas mas perde identificação explícita. Nenhuma é fonte suficiente. D013 e D017 têm mesmo nome e mesma saudação, porém turmas diferentes; D011 tem tratamento fornecido. ID preserva a distinção.

### Entrega 3

Modelo M02, especificação textual:

```text
AVISO — ENCONTRO DE ESTUDOS
Destinatário: «nome»
Identificador: «id_destinatario»
«saudacao»!
Convidamos você para o encontro de estudos da turma «turma».
Data: 15/12/2026 | Horário: 10h
Local: Biblioteca de treino (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

Mapeamento: nome → rótulo Destinatário; id_destinatario → rótulo Identificador; saudacao → parágrafo seguido de exclamação; turma → frase comum. Título estrutural adequado, parágrafos de corpo, rótulos legíveis e ordem lógica. Preservar conteúdo fixo e revisar legibilidade. DOCX para principal editável; modelo funcional não exige DOTX.

#### Previsão D011

```text
AVISO — ENCONTRO DE ESTUDOS
Destinatário: Alex Costa
Identificador: D011
Prezado Alex Costa!
Convidamos você para o encontro de estudos da turma A.
Data: 15/12/2026 | Horário: 10h
Local: Biblioteca de treino (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

#### Previsão D013

```text
AVISO — ENCONTRO DE ESTUDOS
Destinatário: Alex Costa
Identificador: D013
Olá, Alex Costa!
Convidamos você para o encontro de estudos da turma A.
Data: 15/12/2026 | Horário: 10h
Local: Biblioteca de treino (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

#### Previsão D014

```text
AVISO — ENCONTRO DE ESTUDOS
Destinatário: Iara Melo
Identificador: D014
Prezada Iara Melo!
Convidamos você para o encontro de estudos da turma B.
Data: 15/12/2026 | Horário: 10h
Local: Biblioteca de treino (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

#### Previsão D017

```text
AVISO — ENCONTRO DE ESTUDOS
Destinatário: Alex Costa
Identificador: D017
Olá, Alex Costa!
Convidamos você para o encontro de estudos da turma B.
Data: 15/12/2026 | Horário: 10h
Local: Biblioteca de treino (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

Na prática opcional, seguir o roteiro de D com fonte L02 preparada e M02, conferir os quatro IDs selecionados, inserir os quatro campos pelo recurso do aplicativo e visualizar todos antes de concluir para edição de documentos individuais. Salvar saída separada. As quatro correspondências lógicas podem ocupar um ou mais arquivos e número de páginas dependente do layout. Nenhuma previsão acima foi gerada pelo Word.

### Entrega 4

Matriz da previsão correta, não observação de arquivo:

| ID esperado | Correspondências | Nome | Turma | Saudação |
|---|---:|---|---|---|
| D011 | 1 | Alex Costa | A | Prezado Alex Costa! |
| D013 | 1 | Alex Costa | A | Olá, Alex Costa! |
| D014 | 1 | Iara Melo | B | Prezada Iara Melo! |
| D017 | 1 | Alex Costa | B | Olá, Alex Costa! |

Conferir também todas as partes fixas do M02. A previsão textual passa por identidade, multiplicidade e conteúdo, mas não certifica layout ou privacidade de arquivo.

| Cenário | Evidência e propriedade | Investigação e correção |
|---|---|---|
| 1 | D011=2, D013=0, D014=1, D017=1; total quatro não comprova bijeção | Conferir fonte/seleção/escopo; corrigir causa, regerar |
| 2 | Bijeção correta, saudação de D013 deveria ser Olá, Alex Costa! | Conferir derivação e associação; corrigir e reconferir |
| 3 | D017 ausente, D018 indevido apesar de ID válido | Conferir critério de autorização e seleção; preservar L02 |
| 4 | D014 e D017 deveriam mostrar B | Verificar campo turma, substituir literal por campo funcional |
| 5 | D014 deveria mostrar Iara Melo | Verificar associação de nome, não fixar valor |
| 6 | D014 ainda mostra Iara Melo e saudação antiga | Conferir versões e regerar com fonte atualizada |
| 7 | Conteúdo de outros destinatários no arquivo agregado | Preparar cópias individuais e conferir limites, conteúdo e informações ocultas; não enviar |
| 8 | Zero elegíveis, qualquer aviso é inesperado | Registrar lote vazio válido e não reutilizar resultado antigo |

Rastreabilidade inicial: S1-v1, L02-c1, L02-f1, M02-v1, L02-r1 (resultado previsto). No cenário 6, S1-v2 e L02-f2 mudam; L02-c1 e M02-v1 permanecem; L02-r2 referencia f2/v1 e apresenta Iara de Melo, Prezada Iara de Melo!. Não alterar os outros registros. R1 antigo pode estar conforme f1, não f2. No cenário 8, independente do cenário 6, registrar S1-v2 com todos INATIVO, L02-c1 inalterado, L02-f2 sem registros e M02-v1 inalterado; registrar zero documentos esperados e nenhuma geração real. Não reaproveitar L02-r1 como saída atual.

Ficha de conferência: identificar lote, versões, ambiente, opção de conclusão, IDs esperados/encontrados e conteúdo; distinguir previsto/observado. Para solução escrita: execução Word não realizada; conformidade textual prevista; paginação, estilos efetivos, acessibilidade, metadados, comentários e proteção não verificados em arquivo. Se houver execução opcional, revisar nomes, IDs, valores, texto comum, paginação, comentários/alterações e propriedades, e conferir arquivo individual antes de qualquer decisão de entrega. PDF não garante privacidade. Nenhuma distribuição real.

## 7. Rubrica de autoavaliação

| Competência | Evidência mínima | Retomar |
|---|---|---|
| Contrato e integridade | Dicionário e quatro alterações diagnosticadas | A |
| Seleção | Critério novo, oito decisões e filtros discriminados | B |
| Identidade e transformação | Quatro IDs e saudações corretas, origem preservada | B |
| Modelo e mesclagem | Quatro campos, texto fixo, previsões e roteiro coerentes | C,D |
| Reconciliação e versões | Matriz e oito cenários com justificativas | E |
| Revisão e limites | Distinguir previsão/observação, privacidade e pendências | C,E |

Marcar demonstrado, revisar ou ainda não realizado. Outras soluções são aceitas quando preservam o contrato e explicam as decisões. Não atribuir nota automática nem exigir prática externa. Retomar competências específicas, não repetir todo o percurso por um erro.

## 8. Síntese e continuidade

O projeto integra validação, seleção, transformação, parametrização, mesclagem e reconciliação. O novo critério admite duas turmas e expõe o defeito de literal A que L01 sozinho não revelava; nomes e saudações repetidos reforçam identidade independente de aparência. A entrega verificável depende de conteúdo e versão, além da quantidade. Próxima etapa editorial: auditoria integral de A–F.

## Registro editorial

Reconsultados planejamento e trechos pertinentes das cinco unidades anteriores. Projeto autoral em quatro entregas, oito capítulos, oito cenários de diagnóstico e seis critérios de autoavaliação. Modelo independente JavaScript conferiu seleção, saudações, quatro previsões, alterações inválidas, filtros defeituosos e reconciliação. Não executado Word/Writer, SQL ou Portugol; não testados campos funcionais, paginação, acessibilidade, proteção ou exportação reais. Não reabertas apostilas originais. Sem envio, impressão, IDs de runtime ou alteração de manifesto/banco transversal.
