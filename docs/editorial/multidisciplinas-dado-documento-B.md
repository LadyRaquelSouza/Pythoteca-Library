# Do dado ao documento — B. Selecionar destinatários sem perder identidade

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas204 (condições e operadores), 606 (seleção, projeção e combinação), 607 (identidade e chaves), 608 (integridade); unidade A.
**Áreas:** Lógica de Programação, Modelagem de Dados e Tecnologia da Informação. Não exige SQL, Excel, Word ou outra Multidisciplina.

## Problema condutor

O cadastro S0 contém seis destinatários válidos. Apenas alguns devem receber o convite fictício L01. Como preparar uma fonte de mesclagem que contenha exatamente os destinatários elegíveis, sem apagar pessoas de mesmo nome, duplicar correspondências ou revelar atributos desnecessários?

## Objetivos

- Traduzir critérios de elegibilidade em condições lógicas verificáveis.
- Distinguir seleção, projeção, derivação e ordenação.
- Preservar identidade e quantidade de registros por destinatário.
- Construir saudações a partir de dados válidos, respeitando ausência opcional.
- Investigar multiplicação ou perda de registros em combinações de fontes.
- Conferir a fonte de trabalho antes de utilizá-la em documentos.

## 1. Validar antes de selecionar

Recupere o contrato da unidade A: seis atributos, cabeçalhos únicos, ID textual obrigatório e único, domínios declarados, tratamento opcional. Nome e tratamento presente não podem ser compostos somente de espaços; o literal NULL na coluna tratamento exige esclarecimento. A origem inteira precisa passar pela validação antes da preparação.

As aulas204 e608 distinguem condições e integridade. Um dado que não satisfaz o filtro pode ser perfeitamente válido. Um dado inválido, ainda que fosse excluído pelo filtro, interrompe a preparação segundo nossa política autoral. A validação formal não comprova que as informações correspondem ao mundo real.

S0, reproduzido da unidade A (todos os dados fictícios):

| id_destinatario | nome | turma | situacao | autorizacao | tratamento |
|---|---|---|---|---|---|
| D001 | Marina Lopes | A | ATIVO | SIM | |
| D002 | Marina Lopes | A | ATIVO | SIM | Prezada |
| D003 | Caio Melo | B | ATIVO | SIM | |
| D004 | Lia Reis | A | INATIVO | SIM | |
| D005 | Rui Dias | A | ATIVO | NAO | |
| D006 | Joana Luz | A | ATIVO | SIM | Prezada |

L01: somente turma A, ATIVO e SIM. Autorizacao representa elegibilidade fictícia de elaboração, não autorização real de envio. Não alterar o cadastro para obter mais resultados.

## 2. Três condições, uma decisão

Para cada registro validado, defina T = (turma é A), S = (situacao é ATIVO), U = (autorizacao é SIM). A decisão de inclusão é T E S E U. Todas precisam ser verdadeiras, conforme o operador e recuperado da aula204.

Fragmento Portugol, pressupõe variáveis cadeia já preenchidas e origem validada:

```portugol
logico incluir = (turma == "A") e
                 (situacao == "ATIVO") e
                 (autorizacao == "SIM")
```

O fragmento representa somente a decisão sobre um registro; não é programa completo, não lê tabela, não valida a origem e não executa mala direta.

| T | S | U | Incluir |
|---|---|---|---|
| V | V | V | V |
| V | V | F | F |
| V | F | V | F |
| V | F | F | F |
| F | V | V | F |
| F | V | F | F |
| F | F | V | F |
| F | F | F | F |

Aplicação a S0:

| ID | T | S | U | Decisão e motivo |
|---|---|---|---|---|
| D001 | V | V | V | Incluído |
| D002 | V | V | V | Incluído |
| D003 | F | V | V | Excluído: turma |
| D004 | V | F | V | Excluído: situação |
| D005 | V | V | F | Excluído: autorização |
| D006 | V | V | V | Incluído |

Cada exclusão isola uma condição. Trocar todos os conectivos por OU incluiria os seis registros neste estado. Eliminar somente o teste de turma acrescentaria D003; eliminar situação, D004; eliminar autorização, D005. São testes discriminantes, não sugestões de alteração da regra. A negação da inclusão é NÃO T OU NÃO S OU NÃO U: basta um critério falhar para excluir um registro válido.

## 3. Selecionar não é escolher colunas

A aula606 introduz seleção e projeção. A seleção restringe tuplas segundo uma condição; a projeção escolhe atributos. Na álgebra relacional, a projeção elimina tuplas repetidas por tratar relações como conjuntos. Em tabelas de trabalho, escolher colunas pode conservar todas as linhas, inclusive iguais. Não confundir as duas semânticas.

No cenário L01, a seleção conserva três registros completos. Em seguida precisamos de id_destinatario, nome, turma e tratamento para preparar o resultado. Projetar apenas nome em sentido relacional produz o conjunto {Marina Lopes, Joana Luz}, com dois elementos, porque os nomes de D001 e D002 são iguais. Copiar uma coluna nome em uma tabela pode produzir três linhas, duas com Marina Lopes, mas perde a identificação explícita. Nenhuma dessas versões isoladas é a fonte de mesclagem exigida.

Conservar ID em todas as etapas de trabalho. A aula607 distingue identidade de aparência: nomes repetidos não autorizam remover ocorrências. A aula608 explica que unicidade de identificador é uma restrição, não apenas aparência de dados sem repetição.

A saída requerida tem granularidade de um registro por destinatário elegível. Granularidade significa aqui o que uma linha representa, não a quantidade de colunas. Uma linha por contato ou por turma seria outra granularidade.

## 4. Derivar valores sem modificar o cadastro

Para cada registro selecionado, derivar saudacao:

- Se tratamento está ausente (célula vazia conforme A), usar "Olá, " + nome.
- Se tratamento está presente e válido, usar tratamento + " " + nome.

O sinal + acima indica concatenação de textos em pseudonotação, não operação aritmética. Preservar os valores de origem; não inferir tratamento, trocar códigos ou remover espaços internos do nome. A regra não acrescenta exclamação: o documento principal acrescentará esse sinal. Não converter automaticamente NULL em ausência; A exige esclarecer esse caso antes de qualquer derivação.

Exemplos: D001 produz Olá, Marina Lopes; D002 produz Prezada Marina Lopes. Mesmo nome, identidades distintas e saudações diferentes. A coluna derivada não passa a substituir tratamento no cadastro original.

Fonte de trabalho L01, após derivação e escolha final de colunas, em ordem ascendente de ID:

| id_destinatario | nome | turma | saudacao |
|---|---|---|---|
| D001 | Marina Lopes | A | Olá, Marina Lopes |
| D002 | Marina Lopes | A | Prezada Marina Lopes |
| D006 | Joana Luz | A | Prezada Joana Luz |

A sequência é: validar origem; selecionar; conservar atributos necessários à derivação; derivar; escolher colunas finais; ordenar para conferência. Não projetar fora tratamento antes de calcular saudacao. Situacao e autorizacao orientam a decisão, mas não integram a saída. A ordenação é uma convenção de apresentação, não propriedade intrínseca das relações. O cadastro original continua com seis registros e seis atributos.

## 5. Quando combinar fontes multiplica registros

A aula606 apresenta junção como combinação de tuplas compatíveis. A aula607 explica que uma referência pode aparecer várias vezes. Para explorar o efeito sobre documentos, considere uma fonte auxiliar hipotética, independente da preparação real de L01:

| id_contato | id_destinatario | canal |
|---|---|---|
| C01 | D001 | INTERNO |
| C02 | D001 | ALTERNATIVO |
| C03 | D002 | INTERNO |

Cada contato possui ID próprio e referencia um destinatário existente. D006 não possui contato nessa fonte auxiliar. Não são endereços ou meios reais de comunicação; a lista não faz parte do contrato L01.

Uma combinação interna da fonte L01 com Contato pelo id_destinatario gera:

| id_destinatario | id_contato | canal |
|---|---|---|
| D001 | C01 | INTERNO |
| D001 | C02 | ALTERNATIVO |
| D002 | C03 | INTERNO |

Três linhas, mas apenas dois destinatários distintos: D001 aparece duas vezes, D006 não aparece. Contar linhas não detecta necessariamente a perda de identidade. Se gerar uma carta por linha, haverá duas para D001 e nenhuma para D006. A ausência de contato não torna D006 inelegível no contrato original.

Uma combinação que preserve também destinatários sem contato recuperaria D006, mas ainda repetiria D001: quatro linhas. Não é suficiente preservar os não correspondentes; é preciso controlar a multiplicidade. Uma restrição de referência válida não garante no máximo um contato por destinatário.

Se o documento não precisa de contato, não combinar essa fonte. Se passar a precisar de um contato, definir regra explícita de escolha e comportamento quando ausente ou quando houver empate, antes de transformar. Se o objetivo mudar para um documento por contato, declarar novo contrato. Eliminar duplicatas do resultado (por exemplo, DISTINCT em SQL) não resolve universalmente: linhas com contatos diferentes não são iguais e eliminar por nome pode apagar pessoas distintas. Não exigir execução de SQL nesta unidade.

## 6. Conferir identidade, conteúdo e quantidade

Propriedades esperadas para a fonte preparada:

| Propriedade | Evidência em L01 |
|---|---|
| Origem válida | S0 conferido integralmente |
| IDs esperados | D001, D002, D006 |
| Multiplicidade | Cada ID esperado aparece exatamente uma vez |
| Ausência de IDs indevidos | D003, D004, D005 não aparecem |
| Campos | Exatamente id_destinatario, nome, turma, saudacao |
| Valores | Nome/turma correspondem ao mesmo ID; saudacao segue a regra |
| Origem preservada | S0 não foi alterado |
| Ordem de conferência | ID ascendente |

Uma lista de saída [D001,D001,D002] tem a quantidade correta de linhas, mas viola multiplicidade e omite D006. Uma lista [D001,D002,D006] com a saudacao de D001 trocada pela de D002 preserva identidade e contagem, mas viola conteúdo. Precisamos verificar as três propriedades separadamente.

Caso um lote válido não possua nenhum elegível, a fonte de trabalho tem cabeçalhos e zero registros; nenhum convite deve ser produzido. Isso é diferente de origem inválida, em que a preparação é interrompida sem aprovar lote. Não gerar documento vazio como se correspondesse a destinatário.

A reconciliação completa de documentos será aprofundada em E. Por ora conferimos a fonte antes de iniciar a mesclagem. O exemplo pode ser resolvido com papel e lápis; não pressupõe ferramenta que imponha restrições automaticamente.

## 7. Atividades de aplicação

Nove atividades autorais opcionais. Salvo indicação, cada caso parte de S0 sem alterar os demais.

### B1. Conjunção e negação
Escreva a condição de inclusão e sua negação usando T,S,U. Quantas combinações da tabela de decisão incluem o destinatário?
Pista: todos os três critérios precisam ser verdadeiros.
Solução: T e S e U; nao T ou nao S ou nao U. Somente uma das oito combinações inclui. A negação considera registros já válidos.

### B2. O teste que faltou
Uma implementação verifica turma A e situação ATIVO, mas omite autorização. Informe os IDs obtidos e o caso que distingue essa implementação da correta.
Pista: procure a exclusão cujo único motivo é autorização.
Solução: D001,D002,D005,D006. D005 revela o defeito, pois está em A e ATIVO, mas autorização NAO.

### B3. Projeção sem identidade
Compare a projeção relacional apenas de nome com uma cópia tabular dessa coluna para L01. Quantos elementos ou linhas podem existir e por que não usar como fonte final?
Pista: relações são conjuntos; tabelas podem conservar linhas repetidas.
Solução: dois elementos distintos na projeção relacional, três linhas na cópia que conserva multiplicidade. Ambas perdem a identificação explícita por ID; conservar id_destinatario.

### B4. Saudação e pontuação
Derive saudacao para D001 e D006. Qual texto aparecerá quando o modelo acrescentar uma exclamação? O que acontece com tratamento no cadastro?
Pista: ausência usa Olá, e o modelo controla a pontuação final.
Solução: Olá, Marina Lopes e Prezada Joana Luz; no documento, “Olá, Marina Lopes!” e “Prezada Joana Luz!”. Tratamento original permanece vazio e Prezada, respectivamente.

### B5. Validar o excluído
O nome de D003 fica vazio. Ele continuaria excluído pelo critério de turma. Podemos aprovar a fonte L01 sem corrigir?
Pista: validação precede seleção e abrange toda a origem.
Solução: não. A origem viola obrigatoriedade; interromper, registrar e esclarecer. Não omitir silenciosamente D003.

### B6. Multiplicação por contato
Use a combinação interna da seção 5. Identifique total de linhas, IDs distintos, multiplicidade de cada ID esperado e a falha para L01.
Pista: conte por ID, inclusive o ausente.
Solução: três linhas, dois IDs distintos; D001=2, D002=1, D006=0. O total coincide por acaso com o esperado, mas há duplicação e omissão. Não combinar contatos sem necessidade.

### B7. Nova finalidade
Um novo requisito pede um documento por contato cadastrado para destinatários elegíveis. A combinação interna da seção 5 seria compatível? E se o requisito continuar um por destinatário?
Pista: explicitar a granularidade.
Solução: para um por contato existente de elegível, sim neste exemplo, com C01,C02,C03 identificados; nenhum para D006 sem contato. É outro contrato, que deve declarar ausência e demais regras. Para um por destinatário, não; é necessário preservar D006 e evitar repetição de D001.

### B8. Contagem não basta
Uma fonte tem três linhas com IDs D001,D002,D006; os nomes estão corretos, mas as saudações de D001 e D002 foram trocadas. Qual verificação passa e qual falha?
Pista: identidade e conteúdo são propriedades distintas.
Solução: contagem e multiplicidade por ID passam; conteúdo falha. D001 precisa de Olá, Marina Lopes; D002 de Prezada Marina Lopes. Corrigir derivação ou associação por ID e conferir novamente.

### B9. Transferência: lote sem destinatários
Em cenário separado, todos os seis destinatários passam legitimamente a INATIVO, sem outros dados inválidos. Qual resultado de L01? Compare com uma origem contendo situacao PENDENTE.
Pista: zero elegíveis não é origem inválida.
Solução: primeiro, origem válida e fonte com quatro cabeçalhos, zero registros, zero convites. Segundo, domínio inválido; interromper a preparação e não aprovar um lote vazio como substituto.

## 8. Síntese e continuidade

Validação protege o contrato de origem; seleção escolhe registros; projeção e derivação preparam atributos; ordenação facilita revisão. Identidade e granularidade determinam quantos documentos devem resultar e para quem. A mesma quantidade não demonstra os mesmos destinatários nem os mesmos valores.

Na unidade C, construiremos o documento parametrizado para os quatro campos previstos. Ela pode ser estudada independentemente de B após A, pois recuperará localmente a especificação da fonte. Em D, reuniremos fonte e modelo em uma mala direta com conferência.

## Registro editorial

Reconsultados capítulos pertinentes de 204,606,607,608, plano e contrato da unidade A. Recuperação: operadores lógicos, seleção/projeção, junção, identidade, unicidade e integridade. Complemento autoral: preparação L01, derivação de saudacao, granularidade, multiplicidade e conferência por ID/conteúdo. Nove exercícios próprios. Modelo independente JavaScript verificou oito combinações lógicas, S0 e fonte preparada, quatro filtros defeituosos, combinação auxiliar, alterações de conteúdo e lote vazio/inválido. Não executado Word, Writer, Portugol, SQL ou mesclagem real. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
