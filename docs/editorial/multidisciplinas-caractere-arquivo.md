# Do caractere ao arquivo — plano curricular

Registro: 01/12/2026. Estado: seis unidades produzidas e aprovadas editorialmente; integração técnica pendente. Sexta Multidisciplina da carteira principal. CI da auditoria da quinta trilha aprovada (46572783162). Complemento autoral, fora do manifesto distribuído.

## Fundamentação e limites

Reconsultados objetivos, capítulos e trechos pertinentes de 107,108,202,307,402,501,502. 107/108: valor posicional, bits, bytes, hexadecimal, largura fixa e diferença entre escrita de número e codificação de dados. 202: caracter/cadeia, literais, distinção entre tipo da linguagem e codificação externa; a própria aula menciona A e á em UTF-8. 307: char primitivo, String como referência, concatenação, comparação e conversões. 402: arquivo, extensão e painel de emojis. 501: TXT e formatos de documentos, conversão e compatibilidade; 502: propriedades de caracteres, fontes, capitalização, espaçamento e efeitos. Não reabertas apostilas originais. A base imediata são os módulos da Library; recuperar capítulos integrais pertinentes antes de escrever cada unidade.

ASCII, Unicode, UTF-8, UTF-16, marcas combinantes, diagnóstico de codificação e APIs Java específicas são aprofundamentos autorais, não alegar que todos foram apresentados pela professora. Conferir referências normativas e documentação Java 8 na produção das unidades quando necessárias (Unicode Standard e RFC 3629 para codificação; documentação oficial Java SE 8 para APIs). Não fixar uma versão atual de Unicode sem necessidade. Não prometer segmentação completa de grafemas ou suporte de fontes com base em uma simples contagem de pontos de código.

Java 8/NetBeans 8.2 permanecem referência acadêmica. Código de console é complemento opcional, não substitui Swing; exemplos devem ser completos quando destinados à execução. Preferir literais por escapes Unicode em testes de fonte Java quando isso remover ambiguidade de codificação; explicar que os escapes pertencem à linguagem e não são bytes UTF-8. Se houver execução, registrar ambiente efetivo e compatibilidade de compilação, não confundir --release 8 com execução em JVM 8. Não exigir compilador, Python, instalação, Windows ou Writer. Portugol: preservar distinção cadeia/caracter sem afirmar representação interna não verificada. Não aprofundar persistência, recuperação ou formatos de documento além da fronteira necessária; trilha própria de persistência já planejada.

## Contrato de exemplos

Representações hexadecimais são escritas com dois dígitos por byte, separados por espaços, não texto literal do arquivo. U+ é notação de ponto de código. Separar ponto de código Unicode, valor escalar (exclui substitutos U+D800–U+DFFF), unidade de código UTF-16, byte UTF-8 e caractere percebido (aproximação por agrupamento gráfico, sem prometer contagem visual universal).

Conjunto de referência, sem terminador de linha nem BOM salvo indicação explícita:

| Texto ou sequência | Pontos de código | Bytes UTF-8 hex | Unidades UTF-16 |
|---|---|---|---:|
| A | U+0041 | 41 | 1 |
| á precomposto | U+00E1 | C3 A1 | 1 |
| a + acento agudo combinante | U+0061 U+0301 | 61 CC 81 | 2 |
| € | U+20AC | E2 82 AC | 1 |
| 😀 | U+1F600 | F0 9F 98 80 | 2 |
| Olá! | U+004F U+006C U+00E1 U+0021 | 4F 6C C3 A1 21 | 4 |

As duas escritas de á são canonicamente equivalentes, mas sequências diferentes. Não confundir equivalência canônica com igualdade binária ou String.equals. Não normalizar identificadores, dados, arquivos ou senhas automaticamente; a normalização depende do contrato. Emoji pode exigir múltiplos pontos de código, fonte, seletor de variação ou sequência combinada; 😀 isolado neste exemplo é um ponto de código suplementar, não regra para todos os emojis.

Caso T01: bytes 4F 6C C3 A1 21 interpretados como UTF-8 produzem Olá!; interpretados como ISO-8859-1 produzem OlÃ¡!. ISO-8859-1 explicitamente escolhido, não confundir com Windows-1252, embora neste exemplo específico coincidam. Não ensinar substituição cega de caracteres nem supor que todo mojibake é reversível. Distinguir bytes válidos decodificados incorretamente, sequência inválida para codificação escolhida e glifo ausente.

## Unidades e dependências

| Unidade | Aulas-base diretas | Dependências internas | Etapa de elegibilidade | Conexão nova |
|---|---|---|---:|---|
| A. Do símbolo ao ponto de código | 107, 108, 202 | Nenhuma | 4 | Valor, numeral, byte, ASCII, repertório Unicode, ponto de código e representação textual. |
| B. Dos pontos de código aos bytes | 107, 108, 202 | A | 4 | UTF-8, largura variável, fronteiras, sequência válida, contagem de bytes, decodificação. |
| C. Texto, glifos e aparência | 202, 501, 502 | A | 4 | Caractere percebido, combinação de marcas, equivalência canônica introdutória, fontes e formatação. |
| D. Strings e unidades UTF-16 em Java | 307 | A, B, C | 5 | char, String, length, codePointCount, bytes explícitos, comparação e limites de indexação. |
| E. Arquivos, codificação e diagnóstico textual | 402, 501 | B, C | 4 | TXT versus formato estruturado, leitura e escrita, BOM, quebra de linha, mojibake, preservação. |
| F. Projeto integrador: intercâmbio de texto verificável | Bases anteriores | A, B, C, D, E | 5 | Contrato textual, previsões, testes Java opcionais, diagnóstico e entrega sem perda de informação. |

Ordem recomendada A→B→C→D→E→F. B e C são independentes após A; D e E são independentes entre si após suas bases internas, permitindo estudar arquivo antes de Java se desejado. Nenhuma outra Multidisciplina é pré-requisito. Elegibilidade pedagógica não é bloqueio técnico.

## Direção de produção

### A. Do símbolo ao ponto de código

Reconsultar 107,108,202. Retomar agrupamento de quatro bits por dígito hexadecimal, valor versus escrita, byte de oito bits e 256 padrões. ASCII é repertório/código de sete bits com 128 valores (incluindo controles), não todo conjunto de 256 bytes; letras acentuadas não pertencem ao ASCII original. Mostrar A, espaço, dígitos e LF com valores, sem exigir decorar tabela. Unicode atribui pontos de código; distinguir repertório e codificação, valores escalares, faixa U+0000–U+10FFFF e substitutos reservados. Não afirmar que todo ponto de código é caractere atribuído. Recuperar literais caracter/cadeia em Portugol sem inferir armazenamento. Exercícios de interpretação numérica, códigos e tipos; preparar UTF-8 sem antecipar todo algoritmo.

### B. Dos pontos de código aos bytes

Reconsultar 107,108,202 e A. Introduzir UTF-8 de um a quatro bytes por valor escalar, prefixos 0xxxxxxx, 110xxxxx, 1110xxxx, 11110xxx e 10xxxxxx, uso de bits úteis e separação de fronteiras. Trabalhar á, €, 😀 com decomposição, codificação e recuperação explícitas. Faixas válidas 0000–007F,0080–07FF,0800–FFFF excluindo substitutos,10000–10FFFF. Não aceitar sequências sobrelongas, substitutos codificados em UTF-8, valores acima do limite ou continuadores ausentes. Exemplos negativos C0 AF, ED A0 80, F4 90 80 80 e C3 isolado; verificar com decodificador estrito independente. Diferenciar comprimento de sequência textual de contagem de bytes. Não exigir implementação de parser completo; não inventar comportamento de substituição universal em entrada inválida. Validar cálculos em modelo independente.

### C. Texto, glifos e aparência

Reconsultar 202,501,502 e A. Retomar fonte, tamanho, cor e efeitos como propriedades de apresentação. Distinguir ponto de código, sequência, glifo e agrupamento percebido; mostrar á precomposto e a + U+0301, equivalência canônica, NFC/NFD em nível introdutório e contraste com igualdade exata. Não confundir acento removido com normalização canônica, nem caixa alta com mera formatação em toda ferramenta. Fonte sem glifo pode apresentar substituição visual, fonte alternativa ou caixa; isso não implica bytes errados. Formatação em Word 2016 PT-BR conforme módulos, sem exigir Writer ou alterações em documentos reais. Não usar uma aparência idêntica como prova de igualdade textual. Reservar acessibilidade avançada a Interfaces que comunicam.

### D. Strings e unidades UTF-16 em Java

Reconsultar 307 e A–C. Java char é unidade de código UTF-16 de 16 bits, não necessariamente caractere inteiro; String.length conta unidades, codePointCount conta pontos de código segundo regras de Java (incluindo substitutos isolados se presentes); para exemplos válidos, contar valores escalares. charAt e substring indexam unidades UTF-16; não dividir inadvertidamente par substituto. String.equals compara sequência, não aparência ou equivalência canônica; Normalizer NFC opcional explícito com contrato. Usar StandardCharsets.UTF_8 e getBytes, new String para dados válidos; explicar byte Java com sinal e b & 0xFF para leitura hexadecimal, sem reensinar toda aritmética de sinal (trilha seguinte). CharsetDecoder com CodingErrorAction.REPORT quando for necessário demonstrar rejeição estrita; distinguir APIs que substituem entradas inválidas. Exemplo completo Java 8 com A, á, combinação, euro e emoji; escrever emoji com par de escapes quando conveniente. Se testar, registrar ambiente, saída e versão alvo. Não exigir execução nem IDE.

### E. Arquivos, codificação e diagnóstico textual

Reconsultar 402,501, B,C. TXT é texto simples e pode usar diferentes codificações; extensão não define necessariamente bytes ou codificação. DOCX é formato estruturado, não texto simples diretamente decodificável como um todo. Separar conteúdo, codificação, formato, fonte, quebra de linha e nome. Mostrar LF 0A e CRLF 0D 0A; UTF-8 BOM EF BB BF como assinatura opcional no início, não obrigatório nem caractere invisível garantidamente removido por todo leitor; não aprofundar UTF-16 endianness além de distinção necessária. Caso T01 com interpretação UTF-8 versus ISO-8859-1; comparar com glifo ausente e sequência inválida. Preservar original, abrir cópia com interpretação explícita se ferramenta permitir, conferir bytes/contrato, só converter para novo destino autorizado após interpretação correta. Não sobrescrever com texto corrompido, não executar macros, não prometer restauração de informação substituída. Prática escrita completa; se acrescentar comandos ou interfaces específicas, verificar documentação aplicável. Separar conversão de codificação e renomeação.

### F. Projeto integrador

Novo conjunto fictício de registros textuais que combine ASCII, acentos, marca combinante, símbolo e ponto suplementar. Definir contrato de UTF-8, política de BOM e linha, comparação exata ou canônica por finalidade, critérios de rejeição e preservação de original. Quatro entregas: contrato e inventário de representações; contagem e previsões de bytes; processamento/verificação Java opcional com solução escrita equivalente; diagnóstico de arquivos e relatório de testes. Incluir ao menos um caso de codificação incorreta, sequência inválida, equivalência canônica e aparência enganosa. Evitar uso de dados pessoais, não impor normalização automática, não exigir arquivo real nem alterar ambiente. Validar independentemente bytes, contagens, casos de rejeição e limites; depois auditoria integral.

## Critérios de aprovação

Cada unidade deve ter objetivos, explicações progressivas, exemplos trabalhados, atividades com pistas e soluções, síntese e registro de fontes/limites. Verificar valores hexadecimais, fronteiras, casos inválidos, unidades de código e contagens por ferramentas independentes. Distinguir resultados previstos de execução efetiva. Não alegar compatibilidade universal de fontes, terminais, Word ou Portugol. Não exigir uso de Java antes de D, nem D antes de E. Sem IDs de runtime, alteração de manifesto ou banco transversal.

Unidade A publicada: [Do símbolo ao ponto de código](multidisciplinas-caractere-arquivo-A.md), oito capítulos e dez atividades. CI do planejamento aprovada (46634682274). ASCII, Unicode, pontos de código e escalares, tipos de Portugol; 37 verificações agrupadas incluindo estrutura editorial. Unidade B publicada: [Dos pontos de código aos bytes](multidisciplinas-caractere-arquivo-B.md), oito capítulos e dez atividades. CI da unidade A aprovada (46635560709). UTF-8, distribuição de bits, fronteiras, rejeição estrita; 27 verificações agrupadas e 1112064 valores escalares conferidos individualmente. Unidade C publicada: [Texto, glifos e aparência](multidisciplinas-caractere-arquivo-C.md), oito capítulos e dez atividades. CI da unidade B aprovada (46636392796). Glifos, agrupamentos, normalização, comparação, propriedades tipográficas e preservação; 27 verificações agrupadas. Unidade D publicada: [Strings e unidades UTF-16 em Java](multidisciplinas-caractere-arquivo-D.md), oito capítulos e dez atividades. CI da unidade C aprovada (46637015115). Programa TextoUnicode compilado com alvo Java 8 (major 52) e executado em OpenJDK 21.0.12.1; 14 verificações adicionais em JavaScript. Unidade E publicada: [Arquivos, codificação e diagnóstico textual](multidisciplinas-caractere-arquivo-E.md), oito capítulos e dez atividades. CI da unidade D aprovada (46638078358). LF/CRLF, BOM, mojibake, casos T01–T05, conversão V01 e preservação; 19 verificações agrupadas. Unidade F publicada: [Projeto integrador: intercâmbio de texto verificável](multidisciplinas-caractere-arquivo-F.md), oito capítulos, quatro entregas, seis registros, sete testes e seis casos de suporte. CI da unidade E aprovada (46638934171). Intercambio compilado com alvo Java 8 e executado em OpenJDK 21.0.12.1; 29 verificações adicionais em JavaScript. Produção inicial concluída: 48 capítulos, 50 exercícios avulsos e um projeto. Auditoria concluída: [relatório editorial](multidisciplinas-caractere-arquivo-auditoria.md). CI da unidade F aprovada (46639504869). Próxima trilha: Quando os números não são exatos.
