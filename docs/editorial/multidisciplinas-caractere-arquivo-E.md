# Do caractere ao arquivo — E. Arquivos, codificação e diagnóstico textual

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas402 (arquivos, extensões e operações), 501 (formatos, salvamento e compatibilidade), unidades B e C. D não é pré-requisito.
**Áreas:** Sistemas Operacionais, Tecnologia da Informação e representação digital. Atividades escritas; nenhuma alteração real obrigatória.

## Problema condutor

Um arquivo de treino deveria mostrar Olá!, mas um leitor apresenta OlÃ¡!. Outro leitor mostra uma caixa no lugar de um símbolo. Um terceiro rejeita uma sequência incompleta. Como distinguir interpretação incorreta, apresentação insuficiente e bytes inválidos, sem destruir a informação que se pretende recuperar?

## Objetivos

- Distinguir nome, extensão, formato, codificação, conteúdo e apresentação.
- Interpretar LF, CRLF e assinatura UTF-8 opcional.
- Conferir contagens e sequências de bytes sob contrato explícito.
- Investigar mojibake, entrada inválida e ausência de glifo por evidências diferentes.
- Planejar conversão para novo destino, preservando original e verificando resultado.
- Reconhecer limites de detecção automática e recuperação.

## 1. Arquivo, formato e interpretação

A aula402 diferencia renomear, copiar, mover e excluir. A aula501 distingue TXT, DOC, DOCX, ODT e PDF, e ensina que trocar extensão não converte formato. Recuperar a diferença entre Salvar e Salvar como: no padrão acadêmico provisório Word 2016 PT-BR, Ctrl+B salva e F12 abre Salvar como; Ctrl+S aplica sublinhado. O infográfico Windows de 402 indica Ctrl+S para salvar em aplicativos compatíveis. Fernando também indica Ctrl+S no material de Word; a configuração exata não foi confirmada. Não transformar convenções de um aplicativo em comandos universais.

| Dimensão | Exemplo |
|---|---|
| Nome | saudacao.txt |
| Extensão | .txt |
| Formato | Texto simples |
| Codificação | UTF-8 ou ISO-8859-1, conforme contrato |
| Conteúdo interpretado | Olá! |
| Apresentação | Fonte, tamanho e layout no leitor |

TXT não garante UTF-8; a extensão é uma indicação, não validação do conteúdo. DOCX é documento estruturado baseado em Office Open XML, normalmente um pacote de partes; não interpretar todos os bytes do pacote como uma única sequência de texto UTF-8. Um documento pode conter partes textuais e outros recursos. Exportar como TXT pode perder formatação e objetos. Não tratar TXT como substituto integral do original editável.

Abrir um arquivo para leitura e salvar uma edição são operações distintas. Alguns ambientes têm salvamento automático; não usar o único original como laboratório. Prática por escrito com bytes fornecidos é suficiente.

## 2. Quebras de linha e contagens

LF corresponde a U+000A, byte 0A em UTF-8. CR corresponde a U+000D, byte 0D. CRLF é a sequência 0D 0A. São controles, não os desenhos das letras L, F, C ou R. Convenções de fim de linha diferem por ambiente e protocolo. LF é comum em Unix/Linux; CRLF é convencional em muitos arquivos Windows. Não presumir que todo arquivo de uma plataforma obedece à convenção, nem exigir converter todos para o mesmo padrão.

Contrato didático L01: duas linhas, Olá! e A; sem BOM e sem terminador depois da segunda linha. Cada linha é uma sequência textual; a quebra indicada separa as linhas.

| Convenção | Bytes completos | Total |
|---|---|---:|
| LF | 4F 6C C3 A1 21 0A 41 | 7 |
| CRLF | 4F 6C C3 A1 21 0D 0A 41 | 8 |

A primeira linha possui cinco bytes, a segunda um. Um separador LF acrescenta um byte; CRLF acrescenta dois. Com terminador final da mesma convenção, os totais seriam 8 e 10 bytes, respectivamente. Não confundir quebra automática de linha visual (layout) com controles armazenados. A aula501 registra que Mostrar/Ocultar revela marcas de formatação; isso não insere os símbolos de exibição no texto. Marcas de parágrafo do Word pertencem ao modelo do documento, não são necessariamente bytes LF no DOCX.

A RFC 5198 descreve um contrato específico de intercâmbio de rede que usa UTF-8 e CRLF; não é regra universal de todos os arquivos TXT. O projeto F definirá sua própria convenção.

## 3. BOM e contrato de leitura

BOM é a denominação de byte order mark. Em UTF-8, EF BB BF codifica U+FEFF; no início de um fluxo pode ser usada como assinatura de codificação. UTF-8 usa unidades de oito bits, portanto não precisa dessa assinatura para indicar ordem de bytes. A assinatura é opcional no formato geral, mas uma aplicação ou protocolo pode exigir, permitir ou proibir sua presença.

| Arquivo de treino | Bytes | Total |
|---|---|---:|
| S1 | 4F 6C C3 A1 21 | 5 |
| S2 | EF BB BF 4F 6C C3 A1 21 | 8 |
| S3 | EF BB BF 4F 6C C3 A1 21 0A 41 | 10 |

Se o contrato reconhece EF BB BF inicial como assinatura (e não como conteúdo inicial), o leitor deve tratá-la de acordo com essa política; não necessariamente como parte do texto de aplicação. Um decodificador UTF-8 genérico pode retornar U+FEFF, sem removê-lo. Não prometer invisibilidade ou descarte automático em todos os leitores. Fora do início, a mesma sequência não é automaticamente uma assinatura de arquivo. Não remover todas as ocorrências de U+FEFF por substituição cega.

Exemplo: contrato exige UTF-8 sem BOM. S1 atende a esse requisito; S2 não, embora seus bytes sejam UTF-8 estruturalmente válido. Um contrato que permite assinatura inicial pode aceitar S2 e recuperar o texto Olá! após tratar a assinatura. Validade de codificação e conformidade ao contrato são verificações diferentes.

UTF-16 envolve unidades de 16 bits e pode exigir informação de ordem de bytes conforme a codificação/contrato. Não aplicar essa discussão de ordem de bytes ao UTF-8; não aprofundar serialização UTF-16 nesta unidade.

## 4. T01: mesmos bytes, leituras diferentes

Origem fictícia documentada: S1 contém UTF-8 sem BOM, sem terminador adicional. O leitor está configurado para ISO-8859-1. A evidência são os bytes originais 4F 6C C3 A1 21, preservados.

| Bytes | Interpretação UTF-8 | Interpretação ISO-8859-1 |
|---|---|---|
| 4F | O | O |
| 6C | l | l |
| C3 A1 | á (U+00E1) | U+00C3 seguido de U+00A1 |
| 21 | ! | ! |

A leitura correta resulta em Olá!; a leitura ISO-8859-1 resulta em OlÃ¡!. O símbolo ¡ é U+00A1, não a letra i. Em ISO-8859-1, os bytes C3 e A1 são interpretados separadamente; em UTF-8, formam um valor escalar. Windows-1252 coincide neste exemplo específico, mas não é sinônimo de ISO-8859-1. Por exemplo, 80 corresponde a U+0080 em ISO-8859-1 e a U+20AC em Windows-1252.

O texto aparentemente corrompido é chamado mojibake quando decorre de interpretação incorreta de codificação. Neste caso, os bytes ainda são íntegros e basta interpretá-los corretamente. Não regravar o resultado errado.

Se alguém salvar OlÃ¡! como UTF-8, os novos bytes serão 4F 6C C3 83 C2 A1 21, sete bytes. Agora a sequência textual incorreta está codificada validamente em UTF-8. Reabrir como UTF-8 apenas reproduz OlÃ¡!, não corrige o histórico. Se a transformação anterior foi exatamente a leitura ISO-8859-1 seguida de escrita UTF-8, sem perda ou outras edições, existe caminho inverso neste caso: recuperar a sequência errada em UTF-8, representar seus pontos em ISO-8859-1 e obter os bytes iniciais para leitura correta. Não executar essa transformação sem evidência do histórico e novo destino; não generalizar a textos que apenas parecem estranhos.

## 5. Diagnóstico diferencial

| Caso fictício | Evidência fornecida | Interpretação sustentada |
|---|---|---|
| T01 | Bytes S1, origem UTF-8, leitura ISO-8859-1 | Codificação de leitura incorreta |
| T02 | Entrada completa 41 C3, contrato UTF-8 | Sequência truncada; rejeitar leitura estrita |
| T03 | Bytes E2 82 AC interpretados em U+20AC, caixa na tela | Investigar apresentação, fonte e composição |
| T04 | Bytes EF BF BD, contrato UTF-8, leitura U+FFFD | Caractere de substituição presente no conteúdo |
| T05 | Bytes 41 42, codificação não declarada | Compatível com múltiplas codificações; origem indeterminada |

T02 não prova como os bytes foram perdidos, nem permite inventar a continuação. T03 retoma G04 de C: se outra apresentação mostra €, a hipótese de limitação visual ganha apoio, sem garantir que uma fonte específica seja a causa. T04 pode decorrer de substituição anterior ou inserção intencional; não basta para comprovar perda. Se informações distintas foram substituídas pelo mesmo caractere, a transformação pode ser irreversível sem fonte adicional. A aparência de uma caixa não é sinônimo de U+FFFD.

T05 demonstra um limite da detecção automática: os bytes 41 42 produzem AB em ASCII, UTF-8 e ISO-8859-1. Validade estrutural e texto plausível não provam qual codificação foi usada originalmente. Preferir contrato, metadados confiáveis e origem conhecida. Detecção heurística é hipótese; não substituir original pela interpretação mais provável.

## 6. Procedimento de conversão verificável

Recuperar 402 e 501: copiar preserva a origem quando a operação é bem-sucedida, enquanto mover ou excluir pode alterar sua disponibilidade. Não usar exclusão, formatação, reparo, macros ou mudança ampla de permissões como teste. Em caso de dispositivo com sinais de falha ou dados ameaçados, não insistir em leituras ou cópias; buscar avaliação apropriada.

Para arquivo saudável de treino, procedimento proposto:
1. Identificar caminho e contrato de origem, formato esperado, risco e autorização.
2. Preservar original; escolher cópia ou visualização sem edição, considerando salvamento automático.
3. Observar bytes disponíveis por ferramenta de leitura já autorizada, ou usar evidência fornecida.
4. Interpretar com codificação explícita, quando o leitor oferece essa função; verificar validade e conteúdo esperado.
5. Se houver necessidade de conversão, codificar a sequência correta segundo contrato de destino, incluindo política de BOM, quebras de linha e normalização.
6. Gravar somente em novo destino autorizado, sem sobrescrever original; reabrir e conferir bytes, sequência e requisitos.
7. Registrar mudanças, evidências e limites; se a interpretação não puder ser confirmada, não declarar recuperação concluída.

Nenhuma ferramenta ou caminho de menu específico adicional é exigido. Em Word, Salvar como é recuperado conforme 501, mas opções de texto e codificação variam por edição e formato. Não presumir que toda ferramenta possa inspecionar bytes ou selecionar codificação. Não exigir Writer, editor hexadecimal ou Java.

Exemplo fictício V01: origem conhecida ISO-8859-1, bytes 4F 6C E1 21, texto Olá!. Destino exige UTF-8 sem BOM e sem terminador. Decodificar origem para U+004F U+006C U+00E1 U+0021, então codificar destino 4F 6C C3 A1 21. Reteste fornecido: leitura UTF-8 estrita recupera a sequência esperada, cinco bytes; origem de quatro bytes preservada. Isso é conversão de codificação, não renomeação. Não normalizar ou mudar fim de linha sem requisito.

## 7. Atividades de aplicação

Dez atividades opcionais, todas com evidências fornecidas, sem execução obrigatória.

### E1. Extensão e conteúdo
Renomear arquivo DOCX para TXT converte seu conteúdo?
Pista: recuperar 402/501.
Solução: não. Nome muda, formato não é convertido pela renomeação; usar exportação adequada e preservar original.

### E2. Quebras de linha
Calcule a representação e contagem de duas linhas A e á precomposto, sem terminador final, com LF e CRLF.
Pista: A=41, á=C3 A1.
Solução: 41 0A C3 A1, quatro bytes; 41 0D 0A C3 A1, cinco bytes.

### E3. Terminador adicional
Em E2, acrescentar terminador final da mesma convenção. Quais totais?
Pista: somar um ou dois bytes.
Solução: cinco bytes para LF, sete para CRLF. Não confundir quebra visual com controle armazenado.

### E4. Assinatura UTF-8
S2 tem oito bytes e começa EF BB BF. É estruturalmente UTF-8 válido? Atende a contrato sem BOM?
Pista: distinguir validade de conformidade.
Solução: válido; não atende à exigência sem BOM. Não afirmar que todo decodificador elimina U+FEFF.

### E5. Diagnosticar T01
Por que C3 A1 resulta em á com uma leitura e Ã¡ com outra?
Pista: um valor escalar versus dois códigos de oito bits.
Solução: UTF-8 reúne os dois bytes em U+00E1; ISO-8859-1 interpreta U+00C3 e U+00A1 separadamente. Preservar bytes e escolher leitura correta conforme origem conhecida.

### E6. Regravação incorreta
Quais bytes surgem ao codificar OlÃ¡! em UTF-8? A validade UTF-8 prova recuperação?
Pista: consultar seção 4.
Solução: 4F 6C C3 83 C2 A1 21, sete bytes. São válidos, mas representam a sequência incorreta em T01; validade não certifica conteúdo.

### E7. Sequência truncada
Entrada completa 41 C3, contrato UTF-8. O que concluir?
Pista: B exige continuação.
Solução: inválida por truncamento; A está representado no primeiro byte, mas não inventar o restante. Preservar original e registrar rejeição.

### E8. Fonte ou conteúdo
Uma caixa aparece no lugar de €, porém a sequência contém U+20AC. O que investigar? E se contiver U+FFFD?
Pista: distinguir G04 e T04.
Solução: no primeiro, apresentação; no segundo, conteúdo contém U+FFFD, cuja origem deve ser investigada. Trocar fonte não recupera dados substituídos.

### E9. Codificação ambígua
Os bytes 41 42 são UTF-8 válidos e resultam em AB. Isso prova origem UTF-8?
Pista: ASCII e ISO-8859-1 compartilham esses valores.
Solução: não. Origem indeterminada sem evidência adicional. Não converter por adivinhação.

### E10. Conversão e preservação
Em V01, indique sequência recuperada, bytes de destino e critérios de aceitação.
Pista: decodificar antes de codificar.
Solução: U+004F U+006C U+00E1 U+0021; 4F 6C C3 A1 21; cinco bytes, sem BOM ou terminador, leitura estrita e sequência esperada, origem preservada. Não afirmar que renomear bastaria.

## 8. Síntese e continuidade

Um arquivo textual exige contrato de formato, codificação, conteúdo e convenções adicionais. UTF-8 bem formado não certifica que o texto seja o pretendido; aparência não garante sequência; detecção não demonstra origem. Converter com segurança significa interpretar corretamente, preservar original, escrever novo destino e conferir resultado.

F reunirá as unidades A–E em um projeto de intercâmbio textual verificável, com política explícita de comparação, rejeição e contagem. Aprofundamento de persistência e recuperação de dados pertence à trilha própria.

## Registro editorial

Reconsultadas integralmente 402 e 501, seções pertinentes de B e C e planejamento. Recuperação acadêmica: arquivos, extensões, formatos, salvamento e diferenças de atalhos. Complemento autoral: convenções LF/CRLF, BOM, casos T01–T05, V01 e exercícios. Referências consultadas: [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629), [FAQ Unicode UTF e BOM](https://www.unicode.org/faq/utf_bom.html), [RFC 5198](https://www.rfc-editor.org/rfc/rfc5198) como exemplo de contrato de rede específico. Verificações em JavaScript de sequências, contagens, interpretação ISO-8859-1, regravação e rejeição estrita. Dados sintéticos em memória, não testes de arquivos reais, Word, Writer, Garuda ou Windows. Não reabertas apostilas originais. Sem alteração de manifesto, banco transversal ou runtime.
