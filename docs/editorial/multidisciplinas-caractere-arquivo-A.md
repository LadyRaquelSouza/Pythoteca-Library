# Do caractere ao arquivo — A. Do símbolo ao ponto de código

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas107 (bases e bytes), 108 (conversão e largura fixa), 202 (tipos e literais).
**Áreas:** Arquitetura de Computadores e Lógica de Programação. Nenhuma Multidisciplina anterior necessária. Atividades escritas.

## Problema condutor

Uma pessoa afirma que a letra A é o número 65, que todo caractere ocupa um byte e que o computador só consegue representar 256 caracteres. Quais dessas afirmações confundem valores, códigos e armazenamento? Precisamos de um contrato de representação para interpretar a informação textual.

## Objetivos

- Relacionar valores numéricos, escrita hexadecimal e padrões de oito bits.
- Distinguir algarismo textual de valor numérico.
- Interpretar códigos ASCII e reconhecer seus limites.
- Distinguir caractere abstrato, ponto de código e codificação.
- Reconhecer a faixa Unicode e a exclusão dos substitutos dos valores escalares.
- Distinguir caracter, cadeia e inteiro no contexto estudado em Portugol.

## 1. Recuperação acadêmica: valor, escrita e interpretação

A aula107 distingue número, numeral e algarismo. A aula108 ensina a converter inteiros não negativos, conferir pelos pesos e conservar zeros quando a largura é exigida. O mesmo valor pode ser escrito em bases diferentes.

Exemplo: 65 em decimal = 4×16 + 1 = 41 em hexadecimal = 64+1 = 01000001 em oito bits. A escrita hexadecimal não comprime o dado: é uma maneira mais curta de anotar os mesmos bits.

| Valor decimal | Hexadecimal de dois dígitos | Oito bits |
|---:|---|---|
| 0 | 00 | 00000000 |
| 10 | 0A | 00001010 |
| 48 | 30 | 00110000 |
| 65 | 41 | 01000001 |
| 127 | 7F | 01111111 |
| 128 | 80 | 10000000 |
| 255 | FF | 11111111 |

Cada grupo de quatro bits corresponde a um dígito hexadecimal. Oito bits dão 2⁸=256 padrões; para inteiros sem sinal, os valores vão de 0 a 255. Não é limite universal de tamanho de inteiro, texto ou repertório.

O padrão 01000001 pode representar o número 65, a letra A segundo uma convenção textual, ou a intensidade 65 de um canal de cor. A interpretação não é propriedade exclusiva do padrão de bits. Não é necessário concluir a trilha de imagens para entender este exemplo.

## 2. Um código associa elementos a valores

Imagine um código didático de largura fixa para quatro elementos: A→00, B→01, C→10 e D→11. O repertório é o conjunto de elementos que queremos representar; a regra de codificação associa cada um a um padrão. ABBA seria 00 01 01 00. Sem essa regra, os bits não identificam por si mesmos a mensagem. Se trocarmos a associação de A e B, a mesma sequência de bits terá outra interpretação.

Esse código fictício não é ASCII, Unicode ou um formato real de arquivo. Ele serve para demonstrar que quantidade de padrões limita um código de largura fixa, não toda representação textual possível. Podemos escolher sequências maiores ou de largura variável, desde que o receptor conheça as regras e consiga delimitar os elementos.

## 3. ASCII: um repertório de 128 valores

Aprofundamento técnico apoiado na RFC 20 e no glossário Unicode. ASCII é um código de sete bits, com 128 valores de 0 a 127. Pode ser transportado em bytes com o bit mais significativo zero, como no modelo da RFC 20. Seus códigos incluem letras latinas sem acentos, dígitos, pontuação, espaço e controles. Não há 128 letras visíveis; parte dos valores é destinada a funções de controle.

| Elemento | Decimal | Hexadecimal | Oito bits |
|---|---:|---|---|
| LF (avanço de linha) | 10 | 0A | 00001010 |
| Espaço | 32 | 20 | 00100000 |
| ! | 33 | 21 | 00100001 |
| 0 | 48 | 30 | 00110000 |
| 1 | 49 | 31 | 00110001 |
| 9 | 57 | 39 | 00111001 |
| A | 65 | 41 | 01000001 |
| Z | 90 | 5A | 01011010 |
| a | 97 | 61 | 01100001 |

LF é a denominação de um controle, não as duas letras L e F. Sua utilização como terminador depende do contrato; quebras de linha em arquivos serão retomadas em E.

Não memorizar toda a tabela. Aprender a consultar e interpretar valores. O texto A1! neste modelo ASCII em bytes é 41 31 21, três bytes, sem terminador adicional. O algarismo textual 1 tem código decimal 49; o inteiro 1 tem valor numérico 1. Converter texto em número é outra operação, não simplesmente ler seu código.

O ASCII original não inclui á, ç, €, ou 😀. Expressões como ASCII estendido podem designar várias codificações diferentes de oito bits, não um código único universal. O valor E1 não é um código ASCII válido, mesmo cabendo em um byte. Não adivinhar seu significado sem identificar a codificação.

## 4. Unicode: espaço de códigos, repertório e atribuições

Unicode fornece uma representação comum para textos de diferentes sistemas de escrita e outros elementos textuais. Um ponto de código é uma posição numérica no espaço de códigos Unicode; quando atribuído a um caractere abstrato, identifica esse elemento segundo o padrão. Não é o desenho exibido nem necessariamente a sequência de bytes que o transporta.

A notação U+ seguida de algarismos hexadecimais identifica o valor. Por exemplo, U+0041 vale 65 decimal e corresponde à letra latina maiúscula A. Os primeiros 128 valores Unicode conservam as correspondências do ASCII. O prefixo U+ não faz parte do numeral hexadecimal e não é um byte.

| Elemento ou sequência | Ponto(s) de código | Valor(es) decimal(is) |
|---|---|---|
| A | U+0041 | 65 |
| á precomposto | U+00E1 | 225 |
| a + acento agudo combinante | U+0061 U+0301 | 97, 769 |
| € | U+20AC | 8364 |
| 😀 | U+1F600 | 128512 |

Exemplo de decomposição: 20AC hexadecimal = 2×4096 + 0×256 + 10×16 + 12 = 8364. O zero interno não pode desaparecer. U+00E1 e U+E1 representam o mesmo valor numérico quando interpretados como notação hexadecimal; adotaremos pelo menos quatro dígitos na notação U+, conforme convenção Unicode.

A aparência de á pode ser obtida por um ponto precomposto ou por uma sequência de dois pontos de código. Isso não significa que a sequência seja igual à primeira. A unidade C aprofundará equivalência canônica e apresentação. Não concluir comprimento de texto apenas contando desenhos percebidos.

## 5. Faixa de valores e limites

O espaço de códigos Unicode vai de U+0000 a U+10FFFF, inclusive. O último valor não é o número total de caracteres atribuídos. Existem posições reservadas, de uso privado, não caracteres, controles e substitutos; a existência de um ponto de código não significa que ele tenha um caractere gráfico atribuído.

Um valor escalar Unicode é qualquer ponto de código exceto U+D800 a U+DFFF (substitutos). Essas posições participam do mecanismo de representação UTF-16, mas não representam valores escalares independentes. A unidade D retomará os pares de unidades UTF-16.

| Valor | Ponto de código no espaço Unicode? | Valor escalar? |
|---|---|---|
| U+0000 | Sim | Sim |
| U+D7FF | Sim | Sim |
| U+D800 | Sim | Não |
| U+DFFF | Sim | Não |
| U+E000 | Sim | Sim |
| U+10FFFF | Sim | Sim |
| 110000 hexadecimal (fora da faixa U+) | Não | Não |

Não confundir valor escalar com caractere atribuído, texto adequado à finalidade ou glifo disponível. Por exemplo, U+10FFFF é um não caractere: pertence ao espaço e é valor escalar, mas não representa um caractere abstrato destinado a intercâmbio de texto comum. Validar uma faixa numérica é diferente de validar um requisito textual.

O valor U+1F600 não cabe em oito bits sem sinal. Isso não impede sua representação por uma sequência de bytes. Não dividir o numeral em bytes arbitrariamente e chamar o resultado de UTF-8. A codificação fornece regras próprias.

## 6. Tipos de dados e fronteira com a codificação

A aula202 usa caracter para um elemento textual conforme as regras do Portugol e cadeia para texto. Aspas simples delimitam literal caracter; aspas duplas delimitam literal cadeia. Inteiro é um tipo numérico. A aula também distingue o literal de texto da variável e alerta que uma cadeia de comprimento um não se transforma automaticamente em caracter.

Exemplo autoral, completo para leitura e rastreamento segundo a sintaxe apresentada em 202:

```portugol
programa
{
    funcao inicio()
    {
        caracter inicial = 'A'
        cadeia etiqueta = "A"
        cadeia codigo = "007"
        inteiro quantidade = 7

        escreva(inicial, "\n")
        escreva(etiqueta, "\n")
        escreva(codigo, "\n")
        escreva(quantidade, "\n")
    }
}
```

Saída prevista do programa (sem mensagens do ambiente):

```text
A
A
007
7
```

As duas primeiras linhas parecem iguais, mas os tipos declarados diferem. O código textual preserva zeros significativos; a quantidade representa um valor numérico. Não deduzir tamanho de memória, armazenamento interno ou aceitação de emoji no tipo caracter com base no exemplo. Não houve execução Portugol.

Ponte para B: UTF-8 é uma forma de codificar valores escalares em unidades de oito bits. Para as referências desta trilha, sem BOM nem terminador adicional, A ocupa um byte (41), á precomposto dois (C3 A1), € três (E2 82 AC) e 😀 quatro (F0 9F 98 80). Esses bytes não são a escrita direta dos pontos de código em hexadecimal. O procedimento será explicado em B; não decorar sequências antes de compreender a regra.

## 7. Atividades de aplicação

Dez atividades autorais opcionais, com pistas e soluções. Não exigem programação ou consulta a uma tabela completa.

### A1. Valor e largura
Converta 41 hexadecimal em decimal e em oito bits. O padrão de oito bits representa necessariamente um caractere?
Pista: 4×16+1; use pesos binários.
Solução: 65 decimal e 01000001. O significado textual depende da codificação.

### A2. Padrões disponíveis
Quantos padrões existem em sete e oito bits? Qual maior valor inteiro sem sinal em cada largura?
Pista: 2ⁿ padrões, começando em zero.
Solução: 128 e 256 padrões; máximos 127 e 255.

### A3. Código de treino
Com A=00, B=01, C=10, D=11, codifique CABA e decodifique 11 00 10.
Pista: preserve pares de bits e ordem.
Solução: 10 00 01 00; DAC.

### A4. Ler ASCII
Usando a tabela da seção 3, interprete 41 31 21 e codifique Z seguido de espaço e 9.
Pista: valores em hexadecimal, um byte por código.
Solução: A1!; 5A 20 39.

### A5. Algarismo não é quantidade
Qual diferença entre inteiro 9 e texto "9" na convenção ASCII?
Pista: separar valor numérico e código.
Solução: o inteiro tem valor 9; o algarismo textual possui código 57 decimal (39 hexadecimal). Não pressupor que o inteiro ocupa um byte em toda linguagem.

### A6. Fora do ASCII
Uma pessoa afirma que E1 é ASCII estendido e necessariamente representa á. Avalie.
Pista: ASCII original termina em 7F; há várias codificações de oito bits.
Solução: E1 não pertence ao ASCII original. Seu significado depende da codificação; em ISO-8859-1 corresponde a á, mas não se deve generalizar. Em UTF-8, E1 sozinho não codifica um valor escalar completo.

### A7. Ponto de código
Decomponha U+20AC em decimal. Isso significa que o arquivo contém os bytes 20 AC?
Pista: pesos hexadecimais e regra de codificação são coisas distintas.
Solução: 8192+0+160+12=8364. Não; em UTF-8 o euro é E2 82 AC. O algoritmo será estudado em B.

### A8. Limites Unicode
Classifique U+D7FF, U+D800, U+E000 e o valor hexadecimal 110000 quanto ao espaço e ao conjunto escalar.
Pista: verificar faixa e intervalo de substitutos.
Solução: D7FF e E000 são pontos de código e escalares; D800 é ponto de código, não escalar; 110000 está fora do espaço e não é escalar.

### A9. Aparência e sequência
Compare U+00E1 com U+0061 U+0301. Quantos pontos de código existem em cada sequência? A aparência semelhante prova igualdade?
Pista: conte posições explicitamente fornecidas.
Solução: um e dois, respectivamente. Não são a mesma sequência; equivalência canônica será aprofundada em C.

### A10. Escolha de tipos
Para inicial A, etiqueta textual A, identificador 007 e quantidade 7, proponha declarações adequadas em Portugol.
Pista: distinguir finalidade e aspas.
Solução: caracter inicial = 'A'; cadeia etiqueta = "A"; cadeia codigo = "007"; inteiro quantidade = 7. Os pontos e vírgulas aqui separam exemplos em prosa, não são necessários no programa adotado em 202. Não inferir codificação interna do tipo.

## 8. Síntese e continuidade

Um valor pode ter diversas escritas numéricas. Um padrão de bits precisa de interpretação. ASCII associa 128 valores a elementos textuais e controles; Unicode fornece um espaço de códigos muito maior. Ponto de código, valor escalar, tipo de linguagem e bytes codificados não são equivalentes.

B explicará a transformação UTF-8, inclusive sequências válidas e inválidas. C examinará aparência, marcas combinantes e fontes. B e C são independentes após A, observadas as aulas-base. Nenhum compilador é necessário nesta etapa.

## Registro editorial

Reconsultadas integralmente 107,108,202 e planejamento. Conteúdo curricular recuperado: bases, pesos, largura, bits, bytes e tipos/literais. ASCII, Unicode, código fictício, valores escalares e exercícios de transferência são complementos autorais. Referências técnicas consultadas em 01/12/2026: [RFC 20 — ASCII format for network interchange](https://datatracker.ietf.org/doc/html/rfc20), [Unicode Glossary](https://www.unicode.org/glossary/), [Unicode FAQ — Basic Questions](https://www.unicode.org/faq/basic_q.html), [Unicode FAQ — UTF-8, UTF-16, UTF-32 & BOM](https://unicode.org/faq/utf_bom.html). Exemplos e explicações próprios, não reprodução das fontes. Verificação independente JavaScript das tabelas, código fictício, limites e referências de bytes. Nenhuma execução Portugol, Java ou teste em sistema real; não reabertas apostilas originais. Sem IDs de runtime, alteração de manifesto ou banco transversal.
