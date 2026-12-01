# Do dado ao documento — D. Da fonte à mala direta

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas505 (cartas, mala direta e formatos), 606 (seleção/projeção), 607 (identidade), 608 (integridade); unidades B e C.
**Áreas:** Tecnologia da Informação, Modelagem de Dados e Lógica. Word 2016 desktop PT-BR como referência acadêmica provisória; prática opcional.

## Problema condutor

Temos uma fonte de trabalho validada, L01, e um documento principal especificado, M01. Como conectá-los, conferir as associações e obter três convites individualizados sem copiar manualmente valores entre registros?

## Objetivos

- Reconhecer a sequência de operações da guia Correspondências.
- Configurar a fonte e inserir campos de mesclagem sem confundi-los com texto literal.
- Conferir destinatários e associações antes de concluir.
- Distinguir visualização, documento principal e resultado da mesclagem.
- Interpretar o número de documentos lógicos independentemente de páginas e arquivos.
- Reproduzir a transformação por escrito e localizar falhas controladas.

## 1. Recuperação acadêmica

A aula505 registra que a mala direta foi realizada presencialmente no Word 2016. O roteiro da Library é autoral, orientado também pelo sumário de Fernando; não foram informados os passos exatos da professora ou a fonte usada na demonstração. A mala direta combina documento principal e fonte de dados, repetindo o modelo para cada registro selecionado. Cartas, envelopes e etiquetas possuem finalidades distintas. Escolhemos Cartas para este convite.

O manual Bradesco, recuperado na aula505, apresenta um modelo de carta com corpo justificado, recuo de primeira linha de 1 cm, local/data à direita, referência em negrito e dados do remetente centralizados em negrito. Isso é o modelo acadêmico específico, não regra universal para convites. M01 preserva sua estrutura própria definida em C. Atalhos de alinhamento do manual 2016 PT-BR: Ctrl+J justificar, Ctrl+G direita, Ctrl+E centralizar; Ctrl+N negrito. Não transportar esses atalhos automaticamente para interfaces de outro idioma ou Writer.

A prática abaixo não substitui a demonstração docente. Não foi executada no Word. Os nomes de comandos podem variar conforme edição, idioma e configuração; reconhecer a função de cada comando é parte da aprendizagem.

## 2. Preparar os dois insumos

Fonte de trabalho L01, já validada e selecionada em B:

| id_destinatario | nome | turma | saudacao |
|---|---|---|---|
| D001 | Marina Lopes | A | Olá, Marina Lopes |
| D002 | Marina Lopes | A | Prezada Marina Lopes |
| D006 | Joana Luz | A | Prezada Joana Luz |

Esperamos exatamente D001,D002,D006. Não usar diretamente o cadastro S0 de seis linhas. A fonte preparada não contém situacao, autorizacao ou tratamento; essas informações já cumpriram sua função na preparação. Saudacao não contém a exclamação final.

Documento principal M01 (especificação textual):

```text
CONVITE — SESSÃO DE ORIENTAÇÃO
Destinatário: «nome»
Identificador: «id_destinatario»
«saudacao»!
Convidamos você para a sessão de orientação da turma «turma».
Data: 10/12/2026 | Horário: 14h
Local: Sala de estudos (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

Os marcadores acima são notação de estudo. Se digitados literalmente no Word, não se tornam campos funcionais. Na prática, criar o texto fixo e inserir os campos nos locais indicados. Salvar o documento principal em DOCX, com nome distinto da fonte e da saída; por exemplo, M01-principal.docx. A fonte pode ser uma lista criada pelo próprio Word ou uma lista existente compatível. Não exigimos Excel, formato de banco específico ou conversão de extensão.

## 3. Configurar a mala direta

Roteiro autoral baseado no capítulo 2 da aula505, para Word 2016 desktop:

| Etapa | Comando ou ação | Resultado esperado |
|---|---|---|
| 1 | Abrir/preparar documento principal | Texto comum e posições previstas |
| 2 | Correspondências > Iniciar Mala Direta > Cartas | Tipo de mesclagem definido |
| 3 | Selecionar Destinatários > Digitar Nova Lista ou Usar Lista Existente | Fonte de trabalho associada |
| 4 | Conferir cabeçalhos, dados e destinatários | Quatro campos e três IDs corretos |
| 5 | Inserir campos de mesclagem | Quatro associações funcionais |
| 6 | Visualizar Resultados e percorrer registros | Previsões individuais conferidas |
| 7 | Concluir e Mesclar > Editar Documentos Individuais, quando disponível | Resultado separado para revisão |

Se usar Digitar Nova Lista, criar/ajustar as colunas disponíveis para representar os quatro cabeçalhos previstos, digitar os três registros fictícios e salvar a lista conforme solicitado pelo aplicativo. Não preencher colunas extras com dados inventados. Se a interface não permitir uma associação inequívoca, interromper a prática e usar a alternativa manual. Se usar lista existente, selecionar a fonte correta e, quando o aplicativo pedir, a tabela ou intervalo apropriado; conferir a primeira linha de cabeçalhos e os valores importados. Não presumir que todos os formatos são reconhecidos por todas as instalações.

Na lista de destinatários, conferir que os três registros estão incluídos. Não reintroduzir critérios sobre colunas que já não existem. Se houver filtros ou seleção manual adicionais, verificar que não retiram nem acrescentam IDs. A ordem de conferência é D001,D002,D006; caso a interface mostre outra ordem, localizar cada ID e, se possível, ordenar pelo identificador. Ordem visual diferente não implica por si só perda de registros.

Salvar a fonte e o principal separadamente. Em reaberturas, conferir se a fonte correta continua associada; não assumir que todo arquivo carrega consigo uma cópia autônoma dos dados.

## 4. Inserir campos e visualizar

No documento principal, posicionar o cursor depois de Destinatário: e usar o comando de inserir campo de mesclagem na guia Correspondências para escolher nome. Repetir a operação para id_destinatario, saudacao e turma nas posições previstas. O nome exibido pelo aplicativo pode ser adaptado na importação; verificar o campo efetivamente vinculado ao atributo pretendido, não somente a aparência.

| Posição | Campo funcional esperado | Texto fixo adjacente |
|---|---|---|
| Destinatário | nome | Destinatário: + espaço |
| Identificador | id_destinatario | Identificador: + espaço |
| Saudação | saudacao | Exclamação após o campo |
| Mensagem | turma | Frase comum antes e ponto final depois |

Não inserir a coluna tratamento no lugar de saudacao; não duplicar a palavra Olá ou a exclamação no principal. Um campo de mesclagem é diferente de digitar «nome», usar o nome de um destinatário como texto fixo ou inserir uma data automática. M01 mantém a data do evento como texto fixo.

Ativar Visualizar Resultados e usar os controles de navegação disponíveis para percorrer todos os registros. Conferir ID, nome, saudação, turma e texto comum. D001 e D002 têm mesmo nome, mas saudações distintas; D006 permite testar a variação de nome. Todos têm turma A, portanto não comprovam sozinhos que o campo turma está realmente parametrizado. O teste separado de turma B de C permanece válido, fora do lote L01.

A visualização não é a conclusão da mesclagem. Conferir um registro na tela não comprova que os demais foram incluídos na saída. Não alterar texto fixo para corrigir apenas uma pessoa sem verificar efeito nos demais.

## 5. Concluir sem enviar

Após conferir os três registros e confirmar a seleção integral, usar Concluir e Mesclar e, quando disponível, Editar Documentos Individuais. Escolher a opção que englobe todos os registros selecionados, não apenas o registro atual ou intervalo parcial. Não escolher impressão nem envio por e-mail. Conferir o resultado e salvar separadamente, por exemplo L01-resultado.docx, sem sobrescrever M01-principal.docx.

Um documento lógico é aqui uma correspondência individual por destinatário. O aplicativo pode reunir várias cartas em um único arquivo de resultado, separadas por páginas/seções. Três destinatários não implicam necessariamente três arquivos nem exatamente três páginas. O número de páginas depende também de layout e conteúdo. Não usar a contagem física como prova única de correção. Exportação e divisão em arquivos, se necessárias em outro contexto, exigem nova conferência.

O documento principal conserva sua função de modelo; editar uma carta já gerada não atualiza automaticamente a fonte nem todas as cartas. Se houver erro de associação, corrigir a causa na fonte ou no principal, conforme a evidência, e gerar novamente um resultado separado. A unidade E aprofundará versões e reconciliação.

Se o lote aprovado tiver zero registros, não gerar convite. Se a origem for inválida, interromper antes da configuração. Nenhum dado real, endereço ou e-mail é necessário neste exercício.

## 6. Alternativa manual e diagnóstico

Sem Word, aplicar a substituição conceitual de C uma vez por registro de L01 e conservar as quatro informações do mesmo ID. Previsões completas:

### D001

```text
CONVITE — SESSÃO DE ORIENTAÇÃO
Destinatário: Marina Lopes
Identificador: D001
Olá, Marina Lopes!
Convidamos você para a sessão de orientação da turma A.
Data: 10/12/2026 | Horário: 14h
Local: Sala de estudos (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

### D002

```text
CONVITE — SESSÃO DE ORIENTAÇÃO
Destinatário: Marina Lopes
Identificador: D002
Prezada Marina Lopes!
Convidamos você para a sessão de orientação da turma A.
Data: 10/12/2026 | Horário: 14h
Local: Sala de estudos (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

### D006

```text
CONVITE — SESSÃO DE ORIENTAÇÃO
Destinatário: Joana Luz
Identificador: D006
Prezada Joana Luz!
Convidamos você para a sessão de orientação da turma A.
Data: 10/12/2026 | Horário: 14h
Local: Sala de estudos (instituição fictícia).
Coordenação acadêmica — exercício fictício.
```

Esses textos são resultados esperados, não arquivos produzidos por Word. O modelo independente não verifica layout, vínculo, campos internos do aplicativo ou paginação. Em uma prática real, registrar versão, fonte, opções e resultado observado. Se não executou, escrever “não executado”.

| Sintoma hipotético | Verificação inicial |
|---|---|
| Aparece texto literal «nome» | Conferir se foi inserido campo funcional |
| Aparece D001 depois de Destinatário | Conferir associação de nome e ID |
| D001 aparece duas vezes e D006 não aparece | Conferir fonte e multiplicidade por ID |
| Somente uma carta gerada | Conferir seleção de destinatários e intervalo de conclusão |
| Saudação de D001 vazia | Conferir coluna derivada e campo associado |
| Data do evento muda | Conferir uso indevido de campo automático |

Não inventar mensagens específicas do Word. A mesma aparência pode ter causas diferentes; verificar uma hipótese de cada vez. Um documento preenchido corretamente para D001 não garante que o lote inteiro esteja correto.

## 7. Atividades de aplicação

Nove atividades autorais opcionais, resolvíveis por escrito. Cada cenário é independente.

### D1. Tipo e insumos
Qual tipo de mala direta escolher para M01? Quais insumos associar?
Pista: o produto é convite individual, não etiqueta.
Solução: Cartas; documento principal M01 e fonte preparada L01 de quatro colunas e três registros. Não usar S0 diretamente.

### D2. Colunas da lista
Um colega cria a lista usando nome, turma, situacao e autorizacao. O que falta ou sobra?
Pista: conferir contrato de campos de C.
Solução: faltam id_destinatario e saudacao; situacao e autorizacao não pertencem à fonte final. Preparar exatamente os quatro campos requeridos, sem inventar dados.

### D3. Campo digitado
O estudante digita «nome» com o teclado e considera a associação concluída. Qual a falha?
Pista: marcador de estudo não é objeto funcional.
Solução: o texto digitado não cria um campo de mesclagem. Inserir campo pelo recurso apropriado da guia Correspondências e conferir a visualização.

### D4. Prévia e geração
Na visualização de D001, tudo parece correto. Qual passo falta antes de concluir?
Pista: um registro não representa todos.
Solução: percorrer D002 e D006, conferir dados e texto comum, seleção e opção de conclusão. Só então gerar todos os selecionados para revisão separada.

### D5. Arquivo, página e documento
A mesclagem produz um DOCX com três cartas, uma delas ocupa duas páginas. O arquivo tem quatro páginas. Isso viola necessariamente o contrato?
Pista: contar correspondências por ID, não páginas.
Solução: não. Um arquivo pode conter três documentos lógicos e quatro páginas. Conferir os três IDs, conteúdo e layout de cada carta.

### D6. Pontuação e ausência
No resultado D001 aparece Olá, Olá, Marina Lopes!!. Identifique duas verificações.
Pista: saudacao já inclui a forma de tratamento e o modelo acrescenta uma exclamação.
Solução: conferir se a fonte contém exatamente Olá, Marina Lopes e se o modelo usa somente o campo saudacao seguido de uma exclamação. Não preencher tratamento original artificialmente.

### D7. Intervalo parcial
A fonte contém os três IDs esperados, mas a conclusão foi solicitada apenas para o registro atual D002. Qual saída esperada?
Pista: configuração de conclusão pode restringir a seleção.
Solução: apenas a carta D002, supondo funcionamento conforme a opção escolhida. Não aprovar L01; concluir novamente para todos os selecionados e conferir D001,D002,D006.

### D8. Correção no lugar certo
Um nome foi corrigido legitimamente na origem depois da geração. Alterar apenas a carta existente garante consistência das demais versões?
Pista: distinguir origem, fonte preparada, principal e resultado.
Solução: não. Atualizar a origem com evidência, validar e preparar nova fonte, conferir vínculo e gerar nova saída; registrar versões. Não presumir atualização automática de resultado anterior.

### D9. Transferência sem Word
Uma lista fictícia válida contém dois IDs distintos, ambos elegíveis, com nomes iguais e saudações diferentes. Como demonstrar aprendizagem sem instalar Word?
Pista: simular uma substituição por registro.
Solução: identificar os dois IDs, preparar os quatro campos, preencher duas previsões de M01 preservando associação, comparar conteúdo fixo e variável e registrar que nenhuma mesclagem real foi executada. Não deduplicar por nome.

## 8. Síntese e continuidade

Mala direta conecta fonte preparada e documento principal para produzir versões individualizadas. A configuração deve preservar a identidade e o significado de cada campo; a visualização é inspeção intermediária, não prova de geração integral. O resultado precisa ser conferido separadamente do principal.

Na unidade E, construiremos a matriz de reconciliação, distinguiremos versões de origem, fonte, modelo e saída e examinaremos privacidade e formatos de entrega sem realizar distribuição real.

## Registro editorial

Reconsultados o capítulo integral de mala direta da aula505, seus capítulos pertinentes de cartas e formatos, capítulos de 606,607,608, planejamento e especificações B/C. O roteiro recupera a referência Word 2016 desktop PT-BR registrada na Library, não os passos exatos da docente. Complemento autoral: configuração de L01/M01, associação, conferência de todos os registros, distinção de arquivos/páginas/documentos e nove atividades. Modelo independente JavaScript verificou substituições textuais, seleção parcial, multiplicidade, campo trocado e literal indevido. Não executado Word ou Writer; não testados nomes exatos de menus, formatos de lista, vínculo, paginação ou geração real. Não reabertas apostilas originais. Sem envio, impressão, IDs de runtime ou alteração de manifesto/banco transversal.
