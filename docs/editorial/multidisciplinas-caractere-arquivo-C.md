# Do caractere ao arquivo — C. Texto, glifos e aparência

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas202 (tipos textuais), 501 (formatos), 502 (propriedades de caracteres e tipografia); unidade A. B não é pré-requisito.
**Áreas:** Lógica de Programação, Tecnologia da Informação e representação digital recuperada de A. Atividades escritas; Word 2016 PT-BR como referência acadêmica.

## Problema condutor

Duas etiquetas apresentam aparentemente a mesma letra acentuada. Uma comparação exata, entretanto, informa que os textos são diferentes. Em outro documento aparece uma caixa no lugar de um símbolo. Será que o primeiro caso é erro de comparação e o segundo é necessariamente arquivo corrompido?

## Objetivos

- Separar conteúdo textual, sequência Unicode, glifo e formatação.
- Reconhecer agrupamentos de pontos de código sem confundi-los com glifos.
- Comparar igualdade exata e equivalência canônica.
- Interpretar NFC e NFD em exemplos delimitados.
- Distinguir alteração de conteúdo, mudança visual e conversão de formato.
- Investigar representação visual sem substituir ou normalizar dados indiscriminadamente.

## 1. Conteúdo e apresentação

A aula202 distingue caracter e cadeia; A distingue ponto de código de valor escalar. A aula502 classifica fonte, tamanho, cor e efeitos como propriedades de caracteres, diferentes de propriedades de parágrafo e página. A aula501 distingue texto simples de documentos estruturados.

Um caractere abstrato é um elemento de informação textual; um glifo é uma forma gráfica usada para representá-lo na apresentação. Uma fonte oferece recursos para produzir glifos; o sistema de composição textual escolhe e posiciona formas segundo texto, fonte, contexto e regras de escrita. Não há correspondência universal de um glifo por ponto de código.

| Dimensão | Exemplo | Pergunta |
|---|---|---|
| Conteúdo | Palavra cafe | Qual sequência foi armazenada? |
| Codificação | UTF-8 | Como a sequência foi representada em bytes? |
| Fonte | Família tipográfica selecionada | Que formas gráficas estão disponíveis? |
| Formatação | Negrito, 14 pontos, cor azul | Como apresentar o conteúdo? |
| Layout | Largura de linha e posição | Onde as formas são exibidas? |

Uma mudança exclusivamente de fonte pode manter o texto e alterar a aparência. Em documento estruturado, essa mudança pode modificar os bytes do arquivo por alterar propriedades de formatação; não afirmar que o arquivo inteiro permanece binariamente idêntico. Uma mudança na sequência textual, por outro lado, altera o conteúdo mesmo que a apresentação seja semelhante.

## 2. Pontos de código, glifos e agrupamentos

Caso G01: A em uma fonte sem serifa e A em uma fonte com serifa. Em ambos, a sequência é U+0041; a diferença visual não cria outro ponto de código.

Caso G02: a letra f seguida da letra i, U+0066 U+0069. Uma fonte e mecanismo de composição podem produzir uma ligatura gráfica para a sequência, sem substituí-la pelo caractere U+FB01. A aparência de uma ligatura não prova que esse ponto de código esteja armazenado. O glifo selecionado e a sequência subjacente são informações distintas; a eventual extração de texto de um formato de apresentação também depende de seu mapeamento.

Caso G03: U+0061 U+0301, letra a seguida de marca combinante de acento agudo. Pode ser apresentada como uma única letra percebida, embora tenha dois pontos de código. A forma exata depende dos recursos de apresentação.

O Unicode Standard Annex #29 descreve agrupamentos de grafemas como uma aproximação programática de unidades percebidas pelo usuário. Não são equivalentes a glifos: uma ligatura pode reunir visualmente duas unidades; uma unidade percebida pode exigir várias formas gráficas. Usar exemplos definidos, sem prometer algoritmo universal de contagem ou comportamento idêntico de cursor e Backspace em todos os aplicativos.

| Sequência | Pontos de código | Agrupamentos estendidos nos exemplos, pelas regras padrão |
|---|---:|---:|
| A | 1 | 1 |
| fi (U+0066 U+0069) | 2 | 2 |
| á precomposto | 1 | 1 |
| a + U+0301 | 2 | 1 |
| 😀 (U+1F600) | 1 | 1 |
| Bandeira do Brasil (U+1F1E7 U+1F1F7) | 2 | 1 |

A bandeira pode aparecer como dois indicadores regionais ou outra representação se a apresentação não oferecer suporte adequado. A segmentação padrão não certifica como será exibida. Não inferir representação do tipo caracter do Portugol a partir dessas contagens.

## 3. Equivalência canônica não é igualdade exata

Unicode estabelece equivalências canônicas entre determinadas sequências. No exemplo de referência, U+00E1 e U+0061 U+0301 são canonicamente equivalentes. Não possuem a mesma lista de pontos de código. Igualdade exata, para esta unidade, significa mesma sequência, na mesma ordem.

| Identificador | Representação | Pontos de código |
|---|---|---|
| T1 | á precomposto | U+00E1 |
| T2 | a seguido de marca aguda | U+0061 U+0301 |
| T3 | a sem acento | U+0061 |
| T4 | Á precomposto | U+00C1 |

T1 e T2: igualdade exata não; equivalência canônica sim. T1 e T3: ambas não. T1 e T4: ambas não. Comparação que ignora maiúsculas ou acentos é outra política, não consequência da equivalência canônica. Igualdade visual também não basta: A latino (U+0041) e Α grego (U+0391) são pontos diferentes, não canonicamente equivalentes, ainda que algumas fontes os mostrem de maneira muito semelhante.

As representações UTF-8 já fornecidas em A e no plano são C3 A1 e 61 CC 81 para T1 e T2. Podem ser usadas como dados fornecidos sem aprender o algoritmo de B. Não exigir que o estudante já saiba codificar a marca. Ambas são válidas; não há obrigação de escolher uma como a única escrita legítima do texto.

## 4. Normalização NFC e NFD

O Unicode Standard Annex #15 especifica formas de normalização. NFD aplica decomposição canônica e ordenação canônica de marcas; NFC aplica decomposição canônica, ordenação e composição canônica onde permitida. Não reduzir a definição a juntar ou separar acentos: existem regras e casos em que composição não ocorre. A unidade trabalha somente exemplos conhecidos.

| Entrada | NFC (pontos de código) | NFD (pontos de código) |
|---|---|---|
| T1 U+00E1 | U+00E1 | U+0061 U+0301 |
| T2 U+0061 U+0301 | U+00E1 | U+0061 U+0301 |
| T3 U+0061 | U+0061 | U+0061 |
| T4 U+00C1 | U+00C1 | U+0041 U+0301 |

Aplicar novamente a mesma forma ao resultado não muda sua sequência: propriedade de idempotência. Comparar T1 e T2 após converter ambos à mesma forma canônica permite reconhecer equivalência. Isso não é remover acentos, traduzir, corrigir ortografia, alterar caixa, ou converter automaticamente um arquivo para UTF-8.

Exemplo adicional de ordenação: U+0061 U+0301 U+0327 e U+0061 U+0327 U+0301. O acento agudo tem classe combinante canônica 230, e a cedilha 202. NFD das duas sequências é U+0061 U+0327 U+0301, pois a cedilha antecede o agudo na ordem canônica. Não ordenar marcas por valor hexadecimal nem supor que qualquer permutação é equivalente. Marcas de mesma classe e outros contextos exigem regras próprias.

NFKC e NFKD existem e aplicam também decomposições de compatibilidade; não fazem parte do contrato deste exercício. Por exemplo, a ligatura textual U+FB01 não se torna U+0066 U+0069 por NFC ou NFD. Não usar transformações de compatibilidade como se fossem preservação exata.

## 5. Contrato de comparação e preservação

Oficina fictícia de etiquetas: a finalidade é identificar conteúdo textual equivalente para apresentação, mas conservar a sequência original recebida para conferência. Campos de treino têm dois usos explicitamente separados.

| Campo/uso | Política de exercício |
|---|---|
| Texto original | Preservar exatamente a sequência recebida |
| Chave derivada de comparação | Aplicar NFC ao texto válido e comparar sequências |
| Código de identificação | Comparar exatamente; não normalizar sem novo requisito |
| Apresentação | Usar recursos de fonte e formatação, sem inferir igualdade de dados |

Entradas independentes: E01 T1; E02 T2; E03 T3; E04 T4. A comparação exata produz quatro valores distintos. A comparação pela chave NFC produz três valores distintos: E01 e E02 agrupados, E03 e E04 separados. Os quatro registros continuam existindo; agrupar chaves não autoriza apagar ou fundir registros. Se a finalidade mudar, definir novo contrato antes de processar.

Guardar original e chave derivada são decisões deste cenário, não regras universais para todo dado. Não normalizar automaticamente senhas, assinaturas, identificadores ou arquivos que precisam ser preservados exatamente. Normalização pode alterar bytes e contagens, ainda que preserve equivalência canônica. Comparação linguística e ordenação dependem de outras regras; não aprofundadas aqui.

## 6. Word, fontes e investigação visual

Recuperação acadêmica de 502 (manual Bradesco Word 2016 PT-BR): Ctrl+N negrito, Ctrl+I itálico, Ctrl+S sublinhado, Ctrl+D diálogo Fonte, Ctrl+Espaço remove formatação direta de caracteres e retorna ao estilo. O material distingue Shift+F3 para alternar capitalização e Ctrl+Shift+A para efeito de maiúsculas. Para o exercício, diferenciar alterar letras do texto de aplicar efeito de apresentação. A apostila clássica de Elias documentada em 502 indica Ctrl+F para Fonte; manter a referência da versão em questões acadêmicas, sem supor causa da divergência. Não transplantar atalhos para LibreOffice ou versões distintas sem verificação.

| Operação pretendida | Classificação |
|---|---|
| Aplicar negrito, cor ou tamanho | Apresentação |
| Aplicar efeito visual de maiúsculas | Apresentação, quando efetivamente é efeito de fonte |
| Substituir a por A no conteúdo | Alteração de sequência textual |
| Aplicar NFC a T2 | Alteração de sequência com equivalência canônica preservada |
| Salvar documento como TXT | Conversão de formato; não promete preservar formatação |

A aula501 trata TXT como texto simples, DOCX como formato estruturado e alerta que extensão não converte conteúdo. A aula502 distingue copiar formatação de copiar conteúdo, inclusive Ctrl+Shift+C/Ctrl+Shift+V na referência 2016. Não exigir prática equivalente no Writer. Não usar fontes de símbolos ou texto oculto como proteção de informação.

Caso G04, fictício: um documento de treino apresenta caixa onde se esperava €. Evidência fornecida: sequência textual contém U+20AC; em uma visualização alternativa autorizada, com suporte ao símbolo, o euro aparece. Isso apoia uma limitação de apresentação na primeira visualização, sem demonstrar defeito em uma fonte específica. Pode envolver fonte, fallback ou composição. Não substituir o euro por uma caixa nem modificar arquivo original. Se a sequência contivesse U+FFFD, haveria efetivamente um caractere de substituição no conteúdo examinado; não seria suficiente trocar fonte para recuperar dados anteriores. U+FFFD também pode ter sido inserido intencionalmente, portanto sua presença isolada não prova perda anterior.

Diagnóstico: preservar original; distinguir sequência fornecida de aparência; verificar se o texto correto foi interpretado; comparar apresentação com recurso já disponível, quando seguro; registrar limite. Não instalar fontes ou alterar configuração para resolver esta atividade. E aprofundará leitura dos bytes e codificação incorreta.

## 7. Atividades de aplicação

Dez atividades opcionais, com evidências fornecidas. Não exigem execução de software, Java ou unidade B.

### C1. Camadas
Uma letra A muda de fonte e tamanho sem edição textual. O ponto de código mudou? Os bytes do DOCX necessariamente são iguais?
Pista: separar conteúdo e formato.
Solução: U+0041 permanece; o arquivo estruturado pode mudar para registrar a formatação.

### C2. Ligatura
Uma fonte apresenta fi com uma única forma gráfica. Qual sequência foi informada em G02? Quantos agrupamentos padrão?
Pista: não contar glifos como pontos.
Solução: U+0066 U+0069, dois pontos e dois agrupamentos. Não inferir U+FB01.

### C3. Acento combinante
Compare T1 e T2 quanto a pontos de código e agrupamentos padrão.
Pista: a marca combina com a base.
Solução: T1 um ponto, T2 dois pontos; ambos um agrupamento no exemplo. Aparência semelhante não estabelece igualdade exata.

### C4. Igualdade e equivalência
Compare T1/T2, T1/T3 e T1/T4 pelos dois critérios da seção 3.
Pista: equivalência canônica não remove acento nem ignora caixa.
Solução: respectivamente (não, sim), (não, não), (não, não) para igualdade exata e equivalência canônica.

### C5. Normalizar
Preveja NFC de T2 e NFD de T1. O que ocorre ao repetir cada operação na mesma forma?
Pista: usar a tabela.
Solução: U+00E1 e U+0061 U+0301; repetir a forma não altera o resultado.

### C6. Ordenação canônica
Compare U+0061 U+0301 U+0327 e U+0061 U+0327 U+0301 conforme as classes fornecidas.
Pista: classe 202 antes de 230 no contexto indicado.
Solução: NFD de ambas U+0061 U+0327 U+0301. Não generalizar para toda permutação.

### C7. Agrupar sem perder identidade
Quantos registros e quantas chaves NFC existem no cenário E01–E04?
Pista: agrupar valores não elimina ocorrências.
Solução: quatro registros, três chaves distintas; conservar originais e IDs.

### C8. Símbolos semelhantes
A latino U+0041 e Α grego U+0391 parecem iguais numa fonte. NFC torna os dois iguais?
Pista: aparência não é equivalência canônica.
Solução: não. Permanecem pontos distintos. Não corrigir automaticamente um pelo outro.

### C9. Conteúdo ou formatação
No Word 2016 PT-BR de referência, classifique efeito de maiúsculas, alternância de capitalização e remoção de formatação direta. Indique os atalhos acadêmicos.
Pista: recuperar 502.
Solução: Ctrl+Shift+A efeito de fonte; Shift+F3 alterna capitalização do texto; Ctrl+Espaço remove formatação direta de caracteres. Não confundir com normalização nem generalizar a outras versões.

### C10. Diagnóstico visual
Em G04, o texto contém U+20AC mas aparece uma caixa na primeira visualização. Qual hipótese ganha apoio após visualização alternativa mostrar €?
Pista: observar conteúdo e apresentação separadamente.
Solução: limitação de apresentação na primeira visualização; não há prova de corrupção do texto nem causa específica de fonte. Preservar original, registrar evidência e não substituir conteúdo por tentativa.

## 8. Síntese e continuidade

Conteúdo, codificação, glifos, formatação e agrupamentos são dimensões relacionadas, mas distintas. Equivalência canônica não é igualdade exata; normalização depende de finalidade. O contrato determina quando preservar a sequência e quando comparar uma forma derivada. D retomará esses exemplos em String e UTF-16; E examinará arquivos e diagnóstico. C permanece independente de B, ainda que ambas preparem D e E.

## Registro editorial

Reconsultados capítulos pertinentes de 202,501,502, unidade A e planejamento. Recuperação acadêmica: caracter/cadeia, formatos e propriedades tipográficas, atalhos e divergência documentada entre referências Word. Complemento autoral: glifos, agrupamentos, equivalência, NFC/NFD, ordenação, contrato e dez atividades. Referências técnicas consultadas em 01/12/2026: [UAX #15 — Unicode Normalization Forms](https://www.unicode.org/reports/tr15/), [FAQ de normalização](https://www.unicode.org/faq/normalization.html), [UAX #29 — Unicode Text Segmentation](https://www.unicode.org/reports/tr29/). Explicações e exemplos próprios. Verificação JavaScript de sequências, normalização, idempotência, igualdade e contagens de pontos de código; agrupamentos examinados pelas regras padrão nos exemplos, não por teste de renderização. Nenhuma execução Word, Writer, Java ou Portugol, nem teste de fontes, cursor ou layout. Não reabertas apostilas originais. Sem alteração de manifesto, banco transversal ou runtime.
