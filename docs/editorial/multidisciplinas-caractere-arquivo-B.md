# Do caractere ao arquivo — B. Dos pontos de código aos bytes

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas107,108,202 e unidade A.
**Áreas:** Arquitetura de Computadores e Lógica de Programação. Atividades escritas; nenhuma execução obrigatória.

## Problema condutor

O texto Olá! possui quatro pontos de código, mas sua representação UTF-8 possui cinco bytes. Como obter esses bytes, recuperar os valores originais e reconhecer sequências que não pertencem ao UTF-8?

## Objetivos

- Escolher a largura UTF-8 a partir de um valor escalar.
- Distribuir bits úteis e prefixos em bytes.
- Recuperar valores por agrupamento e pesos posicionais.
- Delimitar sequências consecutivas e reconhecer formas inválidas.
- Distinguir contagem de bytes, pontos de código e tipos de linguagem.

## 1. Recuperação e contrato

107 e 108 ensinam valor posicional, agrupamento hexadecimal e largura fixa; 202 distingue caracter de cadeia. A unidade A separa ponto de código de valor escalar. Agora aplicamos essas bases a uma codificação externa, sem presumir a representação interna do Portugol.

UTF-8 representa cada valor escalar com um a quatro bytes. Os exemplos usam a ordem de transmissão/armazenamento da esquerda para a direita, dois dígitos hexadecimais por byte, sem BOM ou terminador adicional. U+ indica valor de ponto de código; espaços entre os bytes na anotação não são bytes extras. Texto vazio corresponde à sequência vazia sob esse contrato.

## 2. Largura e distribuição dos bits

A tabela didática resume as regras da RFC 3629, seções 3–4, e Unicode 16.0, seção 3.9.3. Os x são posições úteis; os demais bits são fixos.

| Faixa escalar (hex) | Bytes | Molde | Bits úteis |
|---|---:|---|---:|
| 0000–007F | 1 | 0xxxxxxx | 7 |
| 0080–07FF | 2 | 110xxxxx 10xxxxxx | 11 |
| 0800–FFFF, exceto D800–DFFF | 3 | 1110xxxx 10xxxxxx 10xxxxxx | 16 |
| 10000–10FFFF | 4 | 11110xxx 10xxxxxx 10xxxxxx 10xxxxxx | 21 |

Escolher primeiro a faixa, depois escrever o valor em binário com a largura útil indicada, completando zeros à esquerda. Distribuir os bits da esquerda para a direita nos x. Converter cada grupo de oito bits em hexadecimal. Não escolher uma largura maior para um valor que cabe na forma menor.

Para A, U+0041 = 65 = 1000001 em sete bits. Inserir no molde de um byte: 01000001 = 41. A compatibilidade com ASCII vale para os valores 00–7F. Não estender essa regra a todo byte.

## 3. Codificação trabalhada

### Dois bytes: á precomposto

U+00E1 = 225 = 128+64+32+1. Em onze bits, 00011100001. Separar em 5+6: 00011 / 100001.

| Parte | Prefixo | Bits úteis | Byte |
|---|---|---|---|
| Primeiro | 110 | 00011 | 11000011 = C3 |
| Segundo | 10 | 100001 | 10100001 = A1 |

Resultado C3 A1. O prefixo 110 anuncia dois bytes; 10 identifica continuação, não outro ponto de código.

### Três bytes: €

U+20AC = 8364. Em dezesseis bits: 0010000010101100. Separar 4+6+6: 0010 / 000010 / 101100.

| Parte | Prefixo | Bits úteis | Byte |
|---|---|---|---|
| Primeiro | 1110 | 0010 | 11100010 = E2 |
| Segundo | 10 | 000010 | 10000010 = 82 |
| Terceiro | 10 | 101100 | 10101100 = AC |

Resultado E2 82 AC.

### Quatro bytes: 😀

U+1F600 = 128512. Em 21 bits: 000011111011000000000. Separar 3+6+6+6: 000 / 011111 / 011000 / 000000.

| Parte | Prefixo | Bits úteis | Byte |
|---|---|---|---|
| Primeiro | 11110 | 000 | 11110000 = F0 |
| Segundo | 10 | 011111 | 10011111 = 9F |
| Terceiro | 10 | 011000 | 10011000 = 98 |
| Quarto | 10 | 000000 | 10000000 = 80 |

Resultado F0 9F 98 80. Não confundir quatro bytes UTF-8 com quatro unidades UTF-16 ou quatro caracteres percebidos.

## 4. Recuperar valores e delimitar sequências

Depois de validar a sequência, remover os prefixos fixos e reunir os bits úteis na ordem original. Cada grupo posterior de seis bits equivale a uma posição em base 64: multiplicar o acumulado por 64 e somar o grupo seguinte. É a mesma ideia de peso posicional estudada em 107.

| Bytes | Grupos úteis em decimal | Recuperação |
|---|---|---|
| C3 A1 | 3,33 | 3×64+33=225 = U+00E1 |
| E2 82 AC | 2,2,44 | (2×64+2)×64+44=8364 = U+20AC |
| F0 9F 98 80 | 0,31,24,0 | ((0×64+31)×64+24)×64=128512 = U+1F600 |

Ao ler 41 C3 A1 E2 82 AC F0 9F 98 80, começar em 41, consumir um byte, depois dois, três e quatro. Resultado Aá€😀: quatro pontos de código, dez bytes. Um byte 10xxxxxx não inicia uma sequência válida. Não basta retirar prefixos: o valor recuperado e a largura também precisam obedecer às regras.

## 5. Validade e fronteiras

Os limites abaixo são para UTF-8 bem formado, não para a adequação de conteúdo a uma aplicação. Um escalar pode ser não atribuído ou não caractere. Não confundir validade estrutural com autorização de texto.

| Valor escalar | UTF-8 |
|---|---|
| U+007F | 7F |
| U+0080 | C2 80 |
| U+07FF | DF BF |
| U+0800 | E0 A0 80 |
| U+D7FF | ED 9F BF |
| U+E000 | EE 80 80 |
| U+FFFF | EF BF BF |
| U+10000 | F0 90 80 80 |
| U+10FFFF | F4 8F BF BF |

U+FFFF e U+10FFFF são não caracteres, mas suas sequências são estruturalmente bem formadas. Substitutos D800–DFFF não podem ser codificados em UTF-8. A validação exige a menor forma possível, o número correto de continuações e valor escalar permitido.

| Primeiro byte | Segundo byte permitido | Demais continuações |
|---|---|---|
| 00–7F | Não se aplica | Nenhuma |
| C2–DF | 80–BF | Nenhuma |
| E0 | A0–BF | Uma em 80–BF |
| E1–EC, EE–EF | 80–BF | Uma em 80–BF |
| ED | 80–9F | Uma em 80–BF |
| F0 | 90–BF | Duas em 80–BF |
| F1–F3 | 80–BF | Duas em 80–BF |
| F4 | 80–8F | Duas em 80–BF |

Todos os valores de primeiro byte não incluídos na tabela são inválidos como início de sequência. Nas linhas de múltiplos bytes, a entrada completa precisa conter exatamente as continuações exigidas para aquele valor antes de iniciar o próximo. Essa tabela permite validar sem implementar um parser. Um prefixo reconhecível não basta.

| Sequência completa fornecida | Motivo de rejeição |
|---|---|
| C0 AF | Forma sobrelonga para U+002F |
| E0 80 AF | Forma sobrelonga |
| ED A0 80 | Recuperaria substituto U+D800 |
| F4 90 80 80 | Recuperaria valor acima de U+10FFFF |
| C3 | Falta continuação ao final |
| C3 41 | Segundo byte não é continuação |
| 80 | Continuação sem início |

Em processamento incremental, C3 ao final de um fragmento pode aguardar o próximo fragmento; ao final da entrada completa, é truncamento. Um decodificador estrito rejeita a entrada inválida. Outros leitores podem substituir partes inválidas por U+FFFD ou sinalizar erro de outra maneira; não existe uma promessa de que toda ferramenta produza a mesma quantidade de substituições. Não eliminar bytes arbitrariamente nem interpretar uma forma inválida como se fosse válida.

## 6. Contagens e interpretação

| Texto | Pontos de código | UTF-8 | Bytes |
|---|---:|---|---:|
| A | 1 | 41 | 1 |
| á precomposto | 1 | C3 A1 | 2 |
| a + U+0301 | 2 | 61 CC 81 | 3 |
| € | 1 | E2 82 AC | 3 |
| 😀 | 1 | F0 9F 98 80 | 4 |
| Olá! | 4 | 4F 6C C3 A1 21 | 5 |

Os bytes de U+0301 resultam de 769 = 12×64+1: prefixos produzem CC 81. As duas sequências de á podem ter aparência equivalente, mas não são a mesma sequência de bytes. C explicará a equivalência canônica.

Um campo textual limitado a cinco bytes em UTF-8 aceita Olá! exatamente, mas não aceita necessariamente cinco pontos de código arbitrários. Por exemplo, cinco ocorrências de á precomposto exigem dez bytes. Não cortar uma sequência de bytes no meio de um valor escalar para cumprir limite. Em E e F retomaremos contratos de arquivo; em D, as contagens de Java. O tipo cadeia não determina por si só quantos bytes serão usados na exportação.

## 7. Atividades de aplicação

Dez atividades opcionais, resolvíveis manualmente com as tabelas.

### B1. Escolher largura
Determine a largura UTF-8 de U+007F, U+0080, U+0800 e U+10000.
Pista: consultar as fronteiras, não contar dígitos hexadecimais.
Solução: 1,2,3,4 bytes respectivamente.

### B2. Codificar ç
Codifique U+00E7.
Pista: 231 = 3×64+39; use 5+6 bits.
Solução: 00011 / 100111; 11000011 10100111 = C3 A7.

### B3. Codificar marca combinante
Obtenha UTF-8 de U+0301.
Pista: 769 = 12×64+1.
Solução: 01100 / 000001; 11001100 10000001 = CC 81.

### B4. Recuperar ponto de código
Decodifique E2 82 AC.
Pista: retirar 1110,10,10 após validar.
Solução: 2,2,44; (2×64+2)×64+44=8364 = U+20AC.

### B5. Delimitar uma sequência
Separe 41 C3 A7 F0 9F 98 80 em valores escalares.
Pista: o primeiro byte indica a largura e as continuações devem ser válidas.
Solução: 41 / C3 A7 / F0 9F 98 80; U+0041, U+00E7, U+1F600. Três pontos, sete bytes.

### B6. Forma mínima
Compare 2F e C0 AF para representar U+002F.
Pista: a faixa ASCII exige um byte.
Solução: 2F é válido; C0 AF é sobrelongo e inválido.

### B7. Substituto e limite superior
Classifique ED A0 80 e F4 90 80 80.
Pista: consulte restrições de ED e F4.
Solução: ambas inválidas: a primeira recuperaria D800, substituto; a segunda 110000 hexadecimal, fora do espaço Unicode.

### B8. Fronteira de leitura
Uma entrada completa termina em C3. Outra termina em C3 41. Qual falha ocorre?
Pista: C3 exige continuação 80–BF.
Solução: primeira truncada; segunda apresenta byte seguinte incompatível. Não adivinhar texto faltante ou quantidade de substituições de um leitor específico.

### B9. Limite de bytes
Um campo admite até seis bytes UTF-8, sem terminador. Compare Aá€, Olá! e 😀😀.
Pista: somar larguras individuais.
Solução: 1+2+3=6, 5 e 8 bytes. Primeiros dois cabem; terceiro não. Não cortar no interior de um valor escalar.

### B10. Contrato e aparência
Compare as representações C3 A1 e 61 CC 81. São válidas? São iguais em bytes?
Pista: interpretar separadamente cada sequência.
Solução: ambas válidas, respectivamente U+00E1 e U+0061 U+0301. Dois e três bytes, diferentes; não inferir igualdade pela aparência. C discutirá equivalência canônica.

## 8. Síntese e continuidade

UTF-8 é uma codificação de largura variável com prefixos, bits úteis e restrições de validade. Os pesos posicionais permitem codificar e recuperar valores, mas não dispensam a validação. Bytes, pontos de código, tipos de dados e aparência são medidas distintas. C aprofundará aparência e normalização; D e E aplicarão os conceitos a Java e arquivos.

## Registro editorial

Reconsultados capítulos pertinentes de 107,108,202, unidade A e planejamento. Recuperação acadêmica: pesos, bases, largura e tipos. Complemento autoral: distribuição de bits, exemplos e exercícios. Referências técnicas consultadas: [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629), seções 3–4; [Unicode 16.0, capítulo 3](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3/), seção 3.9.3. Verificação independente em JavaScript por comparação de um modelo de codificação com encodeURIComponent e decodificação estrita com decodeURIComponent, incluindo casos de fronteira, exemplos inválidos e todos os 1.112.064 valores escalares Unicode (comparação individual de ida e volta). Não executados Portugol ou Java, nem testados arquivos ou ferramentas de edição; não reabertas apostilas originais. Sem alteração de manifesto, banco transversal ou runtime.
