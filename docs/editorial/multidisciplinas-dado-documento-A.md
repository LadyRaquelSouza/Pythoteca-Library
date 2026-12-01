# Do dado ao documento — A. Do cadastro ao contrato de campos

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas202 (nome, tipo, valor e cadastro), 603 (entidades, atributos, domínio, identificação e dicionário), 501 (documentos e formatos).
**Áreas:** Lógica de Programação, Modelagem de Dados e Tecnologia da Informação. Nenhuma Multidisciplina anterior é necessária. Atividades resolvíveis por escrito.

## Problema condutor

Uma instituição fictícia deseja preparar convites personalizados. Antes de escolher destinatários ou abrir o Word, precisamos saber o que cada coluna do cadastro significa e quais valores podem ser usados. Um documento bem formatado não corrige um destinatário identificado incorretamente.

## Objetivos

- Distinguir entidade, ocorrência, atributo, valor, cabeçalho e marcador de documento.
- Definir um dicionário de dados adequado à finalidade de uma correspondência.
- Preservar identificadores textuais, inclusive zeros iniciais.
- Separar tipo, domínio, formato de apresentação, obrigatoriedade e unicidade.
- Interpretar ausência opcional sem inventar informações.
- Validar registros e o lote completo antes de gerar documentos.

## 1. O significado antes da aparência

A aula202 distingue nome, tipo e valor de uma variável e propõe um cadastro. A aula603 distingue entidade de ocorrência e atributo de valor; o dicionário de dados documenta significado e regras. A aula501 diferencia documentos editáveis de formatos de distribuição. Vamos integrar esses fundamentos para planejar uma fonte de correspondências.

| Elemento | Exemplo | Significado |
|---|---|---|
| Entidade conceitual | Destinatario | Tipo de elemento sobre o qual mantemos dados |
| Ocorrência | Destinatário D001 | Pessoa fictícia específica neste cadastro |
| Atributo | nome | Propriedade relevante |
| Valor | Marina Lopes | Informação de uma ocorrência |
| Cabeçalho da fonte | nome | Nome da coluna que organiza valores |
| Marcador no modelo | «nome» | Representação de um campo a preencher futuramente |
| Conteúdo apresentado | Marina Lopes | Texto resultante no documento |

Uma entidade não é necessariamente uma tabela; aqui escolhemos uma representação tabular para o exercício. Chamaremos cada linha de dados de registro. O cabeçalho descreve as colunas e não é um registro de destinatário. O campo do documento aponta para uma informação a inserir; escrever os caracteres «nome» em um texto não cria automaticamente um campo funcional de Word. A unidade D ensinará essa distinção na prática.

Em Portugol, escreva("nome") exibe um literal, enquanto escreva(nome) usa o valor da variável. A comparação é conceitual: um marcador de mala direta não é uma variável Portugol, mas também distingue descrição e valor.

## 2. Cadastro de referência S0

Todos os dados são fictícios. Cada linha representa exatamente um destinatário. Os espaços vazios na última coluna representam ausência de tratamento, segundo a convenção explícita desta fonte.

| id_destinatario | nome | turma | situacao | autorizacao | tratamento |
|---|---|---|---|---|---|
| D001 | Marina Lopes | A | ATIVO | SIM | |
| D002 | Marina Lopes | A | ATIVO | SIM | Prezada |
| D003 | Caio Melo | B | ATIVO | SIM | |
| D004 | Lia Reis | A | INATIVO | SIM | |
| D005 | Rui Dias | A | ATIVO | NAO | |
| D006 | Joana Luz | A | ATIVO | SIM | Prezada |

Há seis registros e seis atributos; os cabeçalhos aparecem uma vez. D001 e D002 representam ocorrências distintas apesar do nome igual. O identificador distingue as ocorrências, não o aspecto visual do nome.

O lote de convites será destinado a turma A, situação ATIVO e autorização SIM. Aqui autorização é uma regra fictícia de elegibilidade, não consentimento jurídico nem autorização real para envio. Nesta unidade, validar a origem significa conferir todos os registros, inclusive os que serão excluídos do lote. Um registro INATIVO ou com autorização NAO pode ser válido no cadastro. A seleção virá na unidade B.

## 3. Dicionário de dados

| Atributo | Significado e origem | Tipo conceitual | Domínio e multiplicidade | Identificação |
|---|---|---|---|---|
| id_destinatario | Código atribuído pelo cadastro | Texto | D seguido de exatamente três algarismos ASCII de 0 a 9; obrigatório, um valor | Único no cadastro |
| nome | Nome fornecido pelo destinatário fictício | Texto | Não vazio nem só espaços; obrigatório, um valor | Pode repetir |
| turma | Turma registrada | Texto | A ou B; obrigatório, um valor | Pode repetir |
| situacao | Estado cadastral informado | Texto | ATIVO ou INATIVO; obrigatório, um valor | Pode repetir |
| autorizacao | Elegibilidade autorizada para a elaboração do convite | Texto | SIM ou NAO; obrigatório, um valor | Pode repetir |
| tratamento | Forma de tratamento fornecida, quando houver | Texto opcional | Ausente ou um texto não vazio nem só espaços; literal NULL exige esclarecimento | Pode repetir |

O identificador é textual, não inteiro; zeros fazem parte de seu formato. D007 não é D7 nem 7. D000 atende à regra de formato; não acrescentamos uma proibição sem requisito. O tipo texto admite muitas cadeias, mas o domínio de cada atributo restringe quais são válidas. SIM e NAO são códigos textuais desta fonte, não literais logico do Portugol. Uma implementação poderia usar um tipo lógico e mapear explicitamente os dois códigos, mas não é a representação escolhida aqui.

Os nomes de entidade e atributos seguem a convenção recuperada em 603: entidade no singular, atributos claros em snake_case. A grafia Destinatario sem acento é convenção técnica adotada para os exemplos, não regra ortográfica para o texto dos convites.

A finalidade não requer CPF, endereço, data de nascimento ou e-mail; não acrescentá-los. O identificador será apresentado nos documentos apenas para a reconciliação pedagógica posterior.

## 4. Ausência, formato e apresentação

O tratamento é opcional. Uma célula realmente vazia nesta fonte significa que não foi fornecido tratamento. A convenção não equivale a dizer que toda cadeia vazia em qualquer sistema representa ausência. Espaços sem outros caracteres são dados inválidos nesta política, não uma ausência silenciosamente corrigida. A cadeia literal NULL não é marcador de ausência: contém quatro letras. Não interpretar automaticamente essa cadeia como tratamento confirmado; sinalizar seu significado ambíguo para esclarecimento antes de preparar o lote.

Para tornar a política verificável, reservamos o texto exato NULL na coluna tratamento como entrada ambígua que interrompe a preparação até confirmação ou correção na origem. Essa ressalva autoral não define uma lista universal de tratamentos válidos; outros textos não vazios podem ser aceitos conforme o contrato. Não inferir tratamento a partir do nome ou de características presumidas da pessoa.

No documento, a saudação sem tratamento será Olá, seguida do nome; com tratamento, será o tratamento fornecido seguido do nome. A pontuação final será acrescentada pelo modelo. Essa transformação será produzida em B. Neste momento, não gravar Olá, como se fosse o tratamento cadastrado.

Uma data fixa do evento pode aparecer como 10/12/2026 no convite, mas não faz parte dos seis atributos de S0. Não criar uma coluna repetida somente porque o documento contém essa informação. Se a data passar a variar entre registros, revisar o contrato antes de mudar a fonte.

## 5. Validação em dois níveis

Primeiro conferir a estrutura: cabeçalhos esperados, uma ocorrência de cada cabeçalho, nenhuma coluna inesperada nesta versão do esquema e seis posições por registro (incluindo tratamento vazio). A ordem das colunas pode variar se a correspondência por nome for preservada; não identificar campo apenas pela posição visual.

Depois, conferir valores e identidade: presença dos atributos obrigatórios, tipo, domínio e unicidade do ID entre todos os registros. Um ID com formato correto pode repetir; a validação individual não basta. A política do exercício é interromper a preparação quando houver qualquer violação ou ambiguidade da origem, registrar a causa e solicitar correção fundamentada. Não excluir silenciosamente o registro, inventar valor obrigatório, substituir NAO por SIM ou alterar zeros.

| Alteração independente em uma cópia de S0 | Resultado da validação |
|---|---|
| D001 passa a D01 | Inválido: formato do ID |
| D002 passa a D001 | Inválido: identidade duplicada |
| Nome de D003 vazio | Inválido: obrigatoriedade |
| Turma de D004 passa a C | Inválido: domínio |
| Situação de D005 passa a PENDENTE | Inválido: domínio |
| Autorização de D006 passa a vazio | Inválido: obrigatoriedade |
| Tratamento de D001 continua vazio | Válido: ausência opcional |
| Tratamento de D001 passa a três espaços | Inválido: texto só de espaços |
| Tratamento de D001 passa ao texto NULL | Ambíguo: esclarecer antes de preparar |
| Nome de D002 permanece Marina Lopes | Válido: nomes podem repetir |

Cada teste parte novamente de S0. Mesmo que D003 não receba convite, a falta de nome viola o contrato da origem. Um registro válido mas inelegível é diferente de um registro inválido. Não confundir as duas decisões.

Uma planilha, lista de Word ou tabela de texto pode armazenar os seis atributos, mas isso não significa que imponha automaticamente as regras de domínio ou unicidade. A validação conceitual precisa existir independentemente do formato escolhido. Não exigimos banco, SQL, Excel ou programa de validação.

## 6. Preparar a transformação sem destruir a origem

Considere três objetos de trabalho, ainda sem realizar a mesclagem: cadastro original, futura fonte de trabalho e documento principal. O original contém os seis atributos; a fonte de trabalho será derivada após validação e seleção; o documento principal combinará texto comum e campos. Não confundir documento principal com arquivo de cadastro nem concluir que editar uma correspondência altera o cadastro.

A aula501 distingue DOCX editável, DOTX como formato de modelo sem macros, e PDF para distribuição. Nesta trilha, podemos manter o documento principal em DOCX; a palavra modelo descreve sua função, não obriga usar a extensão DOTX. O formato da fonte será tratado em D conforme ambiente e recursos disponíveis. Trocar extensão não converte conteúdo; não escolher um formato apenas pelo ícone.

Para preparar o lote, conservar uma cópia da origem, documentar o esquema e registrar o resultado da conferência. Não é preciso enviar, imprimir ou criar arquivos reais. Uma previsão escrita pode demonstrar a correção da preparação.

## 7. Atividades de aplicação

Nove atividades autorais opcionais. Salvo indicação, cada cenário é independente e usa S0.

### A1. Atributo, valor e marcador
Classifique Destinatario, D001 como ocorrência identificada, nome, Marina Lopes, cabeçalho nome e «nome» em um modelo textual. O que diferencia cabeçalho de marcador?
Pista: um organiza a fonte; o outro identifica informação a apresentar.
Solução: entidade, ocorrência identificada pelo valor D001, atributo, valor, nome de coluna, marcador conceitual. Cabeçalho pertence à fonte; marcador pertence ao modelo de documento. Digitar guillemets não cria campo Word.

### A2. Zeros significativos
Uma ferramenta transforma o identificador D007 em 7. A transformação preserva o contrato? Como representar o valor?
Pista: ID não é quantidade.
Solução: não. O valor esperado é o texto D007, com prefixo e três algarismos. Restaurar somente a partir de origem confiável; não deduzir identidade a partir de número sem regra documentada.

### A3. Tipo e domínio
Analise turma="C", situacao="ATIVO", autorizacao="verdadeiro" e id_destinatario="D000" quanto ao domínio individual.
Pista: todas são cadeias, mas o contrato restringe valores.
Solução: C inválida; ATIVO válido; verdadeiro inválido na coluna de códigos SIM/NAO; D000 atende ao formato, mas a unicidade ainda precisa ser conferida no cadastro.

### A4. Ausência opcional
Compare tratamento vazio, tratamento composto de três espaços e tratamento com texto NULL.
Pista: distinguir convenção de ausência e texto literal.
Solução: vazio representa ausência na fonte S0; três espaços são inválidos; NULL literal é ambíguo e precisa de esclarecimento pela política autoral. Não substituir automaticamente por tratamento inferido.

### A5. Dois nomes iguais
Um colega propõe remover D002 porque D001 tem o mesmo nome. Justifique a decisão correta.
Pista: regra de identidade não é aparência.
Solução: conservar ambos; IDs são distintos e os nomes podem repetir. Remover D002 apagaria uma ocorrência válida. A seleção futura deve usar o critério do lote, não deduplicação por nome.

### A6. Identidade global
Altere somente o ID de D006 para D001. Os dois códigos possuem formato válido. O lote pode avançar?
Pista: unicidade exige comparação de registros.
Solução: não. O código repetido viola a regra global. Identificar a origem da duplicação e corrigir com evidência; não atribuir novo número arbitrariamente nem descartar uma linha.

### A7. Válido não significa elegível
D004 está INATIVO; D005 possui autorização NAO. Um colega diz que os dois estão inválidos. Explique.
Pista: domínio cadastral e seleção são regras diferentes.
Solução: ambos atendem ao domínio; apenas não satisfazem a elegibilidade do lote L01. O cadastro pode permanecer válido. Não modificar situações para produzir mais convites.

### A8. Conteúdo fixo e minimização
A data do evento é igual em todos os convites. Alguém sugere adicionar data, CPF e e-mail a cada linha para tornar a fonte “completa”. Avalie.
Pista: necessidade decorre da finalidade.
Solução: data comum pode ficar no documento principal; CPF/e-mail não são necessários neste cenário. Não coletar atributos sem finalidade demonstrada. Se a data variar, revisar o contrato.

### A9. Estrutura antes dos valores
Uma cópia da fonte tem dois cabeçalhos nome, nenhum cabeçalho tratamento e seis linhas. Outra tem os seis cabeçalhos corretos, em ordem diferente, com valores associados corretamente. Qual pode avançar após as demais validações?
Pista: contagem de linhas não verifica estrutura.
Solução: a primeira deve ser interrompida por cabeçalho duplicado e ausente, mesmo sendo tratamento opcional por registro (a coluna é parte do esquema). A segunda pode avançar se valores e identidade também forem válidos. A posição das colunas não é o significado.

## 8. Síntese e continuidade

Um contrato de campos documenta significado, representação, domínio, obrigatoriedade e identidade. Validar um lote não é selecionar seus destinatários. Ausência opcional não é dado falso ou erro automaticamente; identidade não é nome; documento não é cadastro.

Na unidade B, transformaremos S0 validado em uma fonte de trabalho, selecionando registros, preservando IDs e derivando saudações. A unidade C, independente de B após A, construirá o documento parametrizado a partir da especificação planejada dos campos.

## Registro editorial

Reconsultados capítulos pertinentes de 202,603,501 e plano da trilha. Recuperação: tipos, literais, cadastro, entidades, atributos, domínio, identificação, dicionário e formatos de documento. Complemento autoral: S0, contrato de origem, política de interrupção, cabeçalhos, ausência opcional e reserva do literal NULL para esclarecimento. Nove exercícios próprios. Verificação independente em JavaScript de estrutura, valores, unicidade e alterações isoladas. Não é validação em Word, Writer, Portugol ou banco real. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
