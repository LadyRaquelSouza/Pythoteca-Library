# Do dado ao documento — C. Construir um documento parametrizado

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas501 (Word e formatos), 503 (estilos, modelos e campos), 504 (estrutura, revisão e acessibilidade), 603 (atributos e dicionário); unidade A. B é recomendada, não obrigatória.
**Áreas:** Tecnologia da Informação, Modelagem de Dados e Lógica de Programação. Atividades resolvíveis por escrito, sem instalação ou execução obrigatória.

## Problema condutor

A instituição fictícia precisa de um convite cujo conteúdo comum seja mantido para todos os destinatários, mas cujos nomes, identificadores, turmas e saudações sejam individualizados. Como construir uma especificação que permita preencher e revisar cada documento sem confundir texto, campo, dado e aparência?

## Objetivos

- Distinguir documento principal, fonte de trabalho e documento preenchido.
- Definir correspondência explícita entre campos e atributos.
- Separar conteúdo fixo, variável e derivado, inclusive datas e pontuação.
- Aplicar a distinção entre estilo, tema, modelo e formatação direta.
- Prever documentos individualizados e detectar associações incorretas.
- Planejar revisão estrutural, textual e de acessibilidade antes da mesclagem.

## 1. Um documento, várias instâncias

A aula501 distingue formatos de documento e modelo. A aula503 apresenta estilos reutilizáveis, temas, campos e partes rápidas. A aula504 distingue estrutura, revisão e acessibilidade. A aula603 estabelece que atributo não é valor.

Parametrizar, neste contexto, significa preparar um conteúdo comum com posições destinadas a receber valores de uma fonte de dados. O termo não exige programação, macro ou linguagem nova. O documento principal descreve a estrutura e o conteúdo comum; a fonte fornece valores; cada resultado individualizado representa um destinatário.

| Elemento | Exemplo | Função |
|---|---|---|
| Documento principal | Convite de orientação | Reúne texto comum e campos |
| Atributo da fonte | nome | Define informação disponível |
| Valor | Marina Lopes | Informação de um registro |
| Marcador conceitual | «nome» | Indica posição de preenchimento |
| Documento preenchido | Convite de D001 | Resultado previsto para um registro |

Nesta unidade, guillemets « » indicam marcadores na especificação escrita, não códigos reais de campo Word. Digitar esses símbolos não cria uma mala direta funcional. A inserção de campos reais será estudada em D. Não afirmar que o documento está vinculado ou que foi gerado automaticamente quando apenas fizemos a previsão manual.

## 2. Contrato dos campos

Para quem estudou A mas ainda não estudou B, recuperamos a especificação da fonte preparada: lote fictício L01, turma A, situação ATIVO, autorização SIM, um registro por ID elegível. A origem foi validada antes da seleção. A saudação deriva de tratamento fornecido + espaço + nome, ou Olá, + espaço + nome se tratamento ausente. O literal NULL exige esclarecimento antes de preparar a origem. Não inferir tratamento pelo nome.

Fonte de referência L01:

| id_destinatario | nome | turma | saudacao |
|---|---|---|---|
| D001 | Marina Lopes | A | Olá, Marina Lopes |
| D002 | Marina Lopes | A | Prezada Marina Lopes |
| D006 | Joana Luz | A | Prezada Joana Luz |

| Campo no modelo | Atributo da fonte | Regra de apresentação | Exemplo |
|---|---|---|---|
| «nome» | nome | Texto do destinatário do registro atual | Marina Lopes |
| «id_destinatario» | id_destinatario | Preservar prefixo e três algarismos | D001 |
| «turma» | turma | Código da turma do registro atual | A |
| «saudacao» | saudacao | Valor derivado, sem acrescentar exclamação na fonte | Olá, Marina Lopes |

Todos os quatro valores da fonte preparada são obrigatórios. Embora tratamento fosse opcional na origem, saudacao é obrigatória no resultado da derivação. Uma ausência de tratamento não autoriza deixar a saudação vazia.

O nome de coluna é uma referência à informação; um rótulo como Destinatário: não precisa ser igual ao cabeçalho. A correspondência por nome aqui é exata. Ferramentas podem adaptar nomes na importação, por isso a unidade D exigirá conferir a associação efetiva, sem presumir comportamento universal. Não associar campos somente pela posição das colunas.

## 3. Conteúdo fixo, variável e derivado

Modelo textual de referência M01, reproduzido do planejamento:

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

Título, rótulos, frase comum, data, horário, local e assinatura institucional são conteúdo fixo deste exercício. Os quatro marcadores recebem dados do registro atual. A saudação já foi derivada antes da mesclagem; o ponto de exclamação faz parte do modelo e fica fora do campo. O ID aparece para facilitar reconciliação pedagógica; em situações reais, sua exposição depende da finalidade.

A aula503 distingue texto literal de campo que pode atualizar, como data ou número de página. A data de orientação neste convite é fixa; não usar um campo que substitua a data pelo dia da abertura ou impressão. Um número de página pertence à estrutura de paginação e não identifica o destinatário. Um campo de mesclagem recupera dado de uma fonte; não é equivalente a campo automático de data nem ao texto digitado com guillemets.

Se uma informação varia entre destinatários, revisar o contrato da fonte antes de incluí-la. Não incluir situação ou autorização no documento; são critérios de seleção. Não incluir tratamento como coluna adicional se a saudação derivada já atende à necessidade. Não inserir CPF, endereço ou e-mail ausentes. O evento, instituição e destinatários são fictícios; nenhuma correspondência será enviada.

## 4. Estrutura e aparência no Word

Recuperação acadêmica da aula503 (Bradesco, pp. 59–61): estilos de parágrafo e caractere permitem reutilizar propriedades; estilos Título 1, Título 2 e Título 3 expressam hierarquia; formatação direta atua localmente. O grupo Estilos fica na Página Inicial. Alterar a definição de um estilo pode atualizar parágrafos associados, respeitando substituições diretas. Tema coordena escolhas visuais; modelo fornece base reutilizável; estilo reúne propriedades. Não são sinônimos.

Proposta autoral de estrutura M01:

| Parte | Função | Tratamento sugerido |
|---|---|---|
| Título do convite | Identificar assunto | Título 1 para o título único, sem criar subseções artificiais |
| Destinatário e identificador | Identificar registro | Parágrafos de corpo, rótulos claros |
| Saudação | Iniciar comunicação | Parágrafo de corpo |
| Mensagem | Comunicar finalidade | Parágrafo de corpo |
| Data, horário e local | Informar logística | Parágrafos legíveis, rótulos em destaque se necessário |
| Coordenação e indicação fictícia | Identificar origem e natureza do exercício | Parágrafo final de corpo |

A linha data/horário do modelo pode ser apresentada em dois parágrafos se o projeto visual exigir, desde que os valores, rótulos e ordem de leitura sejam preservados; as previsões textuais desta unidade conservam a linha original.

Não usar espaços repetidos, sucessivas linhas vazias ou caixas de texto como solução automática de alinhamento. Preferir propriedades de parágrafo e espaçamento. Não transformar a aparência do título em evidência de hierarquia: aplicar estilo estrutural adequado. Um convite curto não precisa de sumário ou índice remissivo; a aula504 ajuda a compreender por que títulos estruturais têm função além da aparência.

Sugestão de exercício opcional em Word 2016 PT-BR: preparar um DOCX, usar Página Inicial > Estilos para estabelecer título e corpo, conferir a guia Design se necessário e salvar a cópia de trabalho. Os nomes de menus seguem os módulos estudados; não reproduzimos um roteiro docente de mesclagem nesta unidade. A palavra modelo aqui expressa função, não exige DOTX. Não confundir extensão DOCX, DOTX ou PDF nem renomear extensão para converter. Writer pode aplicar estrutura semelhante, mas comandos e compatibilidade não são presumidos; nenhuma prática duplicada obrigatória.

## 5. Prever o resultado de cada registro

A substituição manual usa um único registro por vez. Manter todos os valores associados ao mesmo ID. Abaixo estão os três documentos lógicos previstos; não foram produzidos por Word. Em um arquivo real, paginação e formatação ainda precisariam ser verificadas.

### Previsão D001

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

### Previsão D002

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

### Previsão D006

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

D001 e D002 têm o mesmo nome, mas ID e saudação diferentes. D006 distingue também o nome. Uma comparação somente pelo nome ou pela contagem não basta. A turma A é igual para todos os registros deste lote; portanto, esse lote sozinho não distingue campo turma correto de literal A. Para testar a capacidade de parametrização, usar uma cópia de teste com um registro hipotético de turma B, sem incluí-lo no lote L01 nem alterar a regra de seleção. Se o modelo é realmente variável, a previsão desse registro deve mostrar B.

## 6. Revisão antes da mesclagem

A aula504 orienta revisar ortografia, idioma, comentários, alterações e acessibilidade. Uma palavra marcada pode ser nome próprio válido; uma frase sem marcação pode conter erro de significado. Não aceitar automaticamente sugestão que modifica nome ou código. Um verificador automático de acessibilidade não comprova acessibilidade completa.

Conferência do modelo: cada campo requerido aparece na posição e com significado corretos; não há marcador desconhecido; o conteúdo fixo permanece correto; a pontuação é adicionada uma vez conforme contrato; as quatro informações de um documento correspondem ao mesmo registro. A revisão de estrutura deve observar estilos, ordem de leitura, contraste e legibilidade. Não depender apenas de cor para identificar dados variáveis. Em documentos finais, testar nomes longos e quebras de linha, sem presumir que um convite ocupa sempre uma página.

| Defeito hipotético | Teste discriminante | Efeito esperado |
|---|---|---|
| Campo «Nome» não corresponde ao cabeçalho nome no contrato exato | Conferir nomes de campos e fonte | Incompatibilidade a resolver antes da mesclagem; não prever mensagem específica do Word |
| Campo nome trocado pelo ID e vice-versa | D001 | Rótulos exibem valores com significado trocado |
| Nome fixado como Marina Lopes | D006 | Nome do destinatário incorreto |
| Turma fixada como A | Registro B de teste, fora de L01 | A literal não acompanha o valor variável |
| Saudação vazia | Cópia de teste sem saudacao | Contrato da fonte preparada violado; interromper |
| Data automática em vez de fixa | Simular abertura em outra data | Pode apresentar data diferente do evento |

Não confundir marcador conceitual de nossa previsão com marcador não substituído em uma saída real. A saída desejada não contém marcadores. O diagnóstico efetivo de um aplicativo depende de como ele importa dados e processa campos.

## 7. Atividades de aplicação

Nove atividades autorais opcionais, sem necessidade de executar Word.

### C1. Três objetos
Classifique a fonte preparada de quatro colunas, o documento com «nome» e o convite preenchido para D001. Qual deles recebe edição de conteúdo comum?
Pista: separar fonte, modelo e resultado.
Solução: fonte preparada, especificação do documento principal, resultado previsto. O texto comum é editado no documento principal; editar um resultado não altera automaticamente a fonte nem os outros documentos.

### C2. Correspondência semântica
O modelo contém Destinatário: «id_destinatario» e Identificador: «nome». Os campos existem na fonte. Isso basta?
Pista: existência de campo não garante significado correto.
Solução: não. Para D001 resultariam Destinatário: D001 e Identificador: Marina Lopes. Corrigir para «nome» e «id_destinatario» respectivamente.

### C3. Ausência que não desaparece
D001 não possui tratamento cadastrado. Qual deve ser a saudação da fonte e a do convite? É aceitável deixar saudacao vazia?
Pista: distinguir atributo opcional original e derivado obrigatório.
Solução: Olá, Marina Lopes na fonte; Olá, Marina Lopes! no convite. Saudacao vazia viola o contrato preparado.

### C4. Data do evento
O evento ocorrerá em 10/12/2026. O documento é aberto em 08/12/2026. Qual data deve aparecer e por quê?
Pista: data do evento é conteúdo comum, não data de abertura.
Solução: 10/12/2026. Manter texto fixo nesta versão do modelo, não campo que atualiza para a data corrente.

### C5. Aparência e estrutura
Dois títulos parecem iguais. Um usa Título 1; outro usa apenas negrito e fonte grande no estilo Normal. São estruturalmente equivalentes?
Pista: aula503 distingue hierarquia de aparência.
Solução: não necessariamente. O primeiro usa estilo de título estrutural; o segundo pode continuar parágrafo comum. Conferir estilo e estrutura, não apenas aparência.

### C6. Nome repetido
Compare as previsões D001 e D002. Quais partes variam, mesmo quando o nome apresentado é igual?
Pista: consultar ID e saudação.
Solução: identificador D001/D002 e saudação Olá,/Prezada Marina Lopes. Nome, turma e conteúdo fixo são iguais. Não eliminar nenhum resultado.

### C7. Campo ou literal
Um modelo usa A como texto fixo no lugar de «turma». Todos os convites L01 parecem corretos. Proponha teste que distinga o defeito sem alterar o lote.
Pista: usar uma fonte de teste separada.
Solução: simular registro válido de turma B em fonte de teste separada, com ID no formato D seguido de três algarismos; o modelo variável apresenta B, o literal continua A. Não incluir essa pessoa no lote real do exercício.

### C8. Revisão e formato
Uma pessoa exporta um convite para PDF e afirma que isso prova que campos, estilo e acessibilidade estão corretos. Avalie.
Pista: formato não substitui conferência.
Solução: exportar não prova essas propriedades; verificar conteúdo, valores, paginação, estrutura e leitura. Conservar original editável e examinar resultado. Não presumir proteção ou acessibilidade automática.

### C9. Transferência: nova informação
Uma segunda instituição fictícia deseja que cada convite informe uma sala diferente conforme o destinatário. O que mudar antes da mesclagem?
Pista: começar pelo contrato, não pelo botão de inserir campo.
Solução: documentar origem, significado, domínio e obrigatoriedade de sala; definir associação inequívoca por destinatário; validar e preparar nova coluna sala; substituir texto fixo de local por marcador correspondente; testar dois valores distintos e um ausente conforme regra definida. Não inventar salas reais nem mudar M01 sem versão identificada.

## 8. Síntese e continuidade

Um documento parametrizado precisa de contrato de correspondência, conteúdo fixo bem definido, estrutura legível e previsões verificáveis. O fato de um campo existir não comprova que foi colocado na posição correta; o fato de um documento parecer correto não comprova que é realmente variável. Escolher estilo e formato é parte da comunicação, não substituto para a integridade dos dados.

Na unidade D, juntaremos a fonte preparada de B ao documento principal de C, recuperando o roteiro de mala direta do Word 2016. A prática será opcional, com previsão manual suficiente para a aprendizagem.

## Registro editorial

Reconsultados capítulos pertinentes de 501,503,504,603, contrato da unidade A e planejamento. Recuperação: formatos, estilos, temas, modelos, campos, revisão, estrutura e dicionário. Complemento autoral: M01, mapa de campos, três previsões completas, testes de parametrização e revisão. Nove exercícios próprios. Modelo JavaScript independente verificou as três previsões textuais, os quatro marcadores e casos controlados de campo inexistente, valor obrigatório vazio, associação trocada e literal indevido. Não é mecanismo de mala direta Word, nem teste de layout, estilos ou acessibilidade. Não executado Word/Writer; não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
