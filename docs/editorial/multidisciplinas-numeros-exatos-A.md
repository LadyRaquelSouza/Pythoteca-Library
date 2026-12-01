# Quando os números não são exatos — A. Inteiros com sinal e largura fixa

**Estado:** unidade editorial inicial, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas107 (valor posicional, bits e bytes), 108 (conversões e largura fixa), 202 (tipos).
**Áreas:** Arquitetura de Computadores e Lógica de Programação. Atividades escritas, sem linguagem ou compilador obrigatório.

## Problema condutor

Uma tabela contém o padrão 11111111. Uma pessoa lê 255, outra lê -1. Ambas podem estar certas? Como representar números negativos em largura fixa e decidir quais valores cabem antes de efetuar uma operação?

## Objetivos

- Recuperar pesos posicionais e distinguir número de padrões e intervalo.
- Interpretar complemento de dois usando peso negativo da posição mais significativa.
- Codificar e decodificar negativos por métodos independentes.
- Explicar assimetria da faixa, mínimo sem oposto representável e extensão de sinal.
- Separar valor matemático, padrão e tipo de linguagem.

## 1. Recuperação acadêmica: pesos e largura

107 ensina a alinhar os bits pela posição de peso 2⁰, multiplicar cada algarismo por seu peso e somar. 108 usa esse procedimento para inteiros não negativos e delimita explicitamente o conteúdo sem sinal. Em oito bits, 10100110 = 128+32+4+2 = 166 na interpretação sem sinal. Zeros internos reservam posições; largura declarada precisa ser conservada.

Com n bits existem 2ⁿ padrões. Em quatro bits, 16 padrões representam 0–15 sem sinal; em oito, 256 padrões representam 0–255. Essa contagem não determina por si só que números sejam associados a cada padrão. 202 distingue inteiro e real pelo significado dos dados e admite inteiro negativo, como no exemplo saldo = -2. A aula não estabelece que esse inteiro utilize oito bits.

Complemento de dois é o aprofundamento autoral desta unidade. Existem outras convenções de representação com sinal; não inferir a convenção a partir do primeiro bit isoladamente. Nos exercícios, n é a largura inteira positiva declarada e os bits são escritos do mais significativo ao menos significativo.

## 2. Alterar a interpretação dos pesos

Em complemento de dois, a posição mais significativa tem peso negativo, -2^(n−1); as demais conservam pesos positivos 2^i. Em quatro bits:

| Posição | 3 | 2 | 1 | 0 |
|---|---:|---:|---:|---:|
| Peso sem sinal | 8 | 4 | 2 | 1 |
| Peso em complemento de dois | -8 | 4 | 2 | 1 |
| Bits de exemplo | 1 | 0 | 1 | 0 |

Sem sinal, 1010 vale 8+2=10. Em complemento de dois vale -8+2=-6. O primeiro bit indica se o valor é negativo neste modelo, mas não é apenas um sinal anexado à magnitude: integra a soma dos pesos.

Em oito bits, 10100110 vale 166 sem sinal e -128+32+4+2=-90 em complemento de dois. 11111111 vale 255 ou -1, respectivamente. Nenhum bit foi modificado; mudou a regra de interpretação.

Método alternativo: calcular U, valor sem sinal. Se o bit mais significativo for zero, o valor com sinal é U; se for um, o valor com sinal é U−2ⁿ. Isso equivale a trocar o peso +2^(n−1) por -2^(n−1), diferença de -2ⁿ.

## 3. Faixa e tabela completa de quatro bits

Para bit inicial zero, os n−1 bits restantes variam de 0 a 2^(n−1)−1. Para bit inicial um, somamos -2^(n−1) a esses mesmos valores, obtendo -2^(n−1) até -1. Assim a faixa é -2^(n−1) a 2^(n−1)−1, com 2ⁿ valores distintos e um único zero.

| Padrão | Sem sinal | Complemento de dois |
|---|---:|---:|
| 0000 | 0 | 0 |
| 0001 | 1 | 1 |
| 0010 | 2 | 2 |
| 0011 | 3 | 3 |
| 0100 | 4 | 4 |
| 0101 | 5 | 5 |
| 0110 | 6 | 6 |
| 0111 | 7 | 7 |
| 1000 | 8 | -8 |
| 1001 | 9 | -7 |
| 1010 | 10 | -6 |
| 1011 | 11 | -5 |
| 1100 | 12 | -4 |
| 1101 | 13 | -3 |
| 1110 | 14 | -2 |
| 1111 | 15 | -1 |

| Largura | Intervalo sem sinal | Intervalo em complemento de dois |
|---:|---|---|
| 4 | 0 a 15 | -8 a 7 |
| 8 | 0 a 255 | -128 a 127 |
| 16 | 0 a 65535 | -32768 a 32767 |
| 32 | 0 a 4294967295 | -2147483648 a 2147483647 |

Os padrões negativos não estão em ordem crescente quando lidos como valores sem sinal juntamente com os não negativos. A tabela não afirma que qualquer linguagem possua tipos de todas essas larguras ou suporte inteiros sem sinal de 32 bits.

## 4. Codificar negativos: soma do módulo

Antes de codificar, conferir se o valor pertence à faixa com sinal. Para x não negativo representável, usar conversão sem sinal com n posições. Para x negativo representável, obter U=2ⁿ+x e converter U em n bits pelos métodos de 108.

Exemplo -37 em oito bits: -128 ≤ -37 ≤ 127. U=256−37=219. Decompor 219=128+64+16+8+2+1. Resultado 11011011. Conferência por pesos com sinal: -128+64+16+8+2+1=-37.

Exemplo -8 em quatro bits: U=16−8=8, padrão 1000. -9 não cabe nessa faixa; não aplicar a fórmula para apresentar um resultado como representação exata de -9 em quatro bits. Truncar ou reduzir modularmente fora da faixa produz outro valor; será estudado em B.

## 5. Inversão e soma de um

Para negar modularmente um padrão de n bits, inverter todos os bits e somar um mantendo n posições. Se o padrão original tem valor sem sinal U, a inversão vale 2ⁿ−1−U; adicionar um produz 2ⁿ−U, reduzido à largura n. Isso dá o oposto quando o oposto é representável.

| Etapa | Exemplo com 37 em oito bits |
|---|---|
| Magnitude positiva | 00100101 |
| Inverter todos os bits | 11011010 |
| Somar 1 | 11011011 |
| Interpretar com sinal | -37 |

Para conferir, negar novamente 11011011 produz 00100101. Para zero, inverter 00000000 produz 11111111 e somar um produz 100000000; mantendo oito posições, resulta 00000000. Isso descreve o modelo modular, não uma instrução para ignorar overflow em programas.

O mínimo -128 tem padrão 10000000. Inversão 01111111, soma de um 10000000. O resultado modular é o mesmo padrão, porque +128 não cabe em oito bits com sinal. Não concluir que -128 seja igual a +128 na matemática. Analogamente, em quatro bits -8 é representável, +8 não.

Para codificar o mínimo diretamente, usar a soma do módulo da seção 4; não exigir primeiro representar sua magnitude positiva como inteiro com sinal da mesma largura.

## 6. Extensão de sinal e escolha do tipo

Para ampliar um padrão em complemento de dois de n para m bits (m>n), repetir o bit mais significativo à esquerda até atingir m posições. Para valor não negativo, acrescentar zeros; para negativo, acrescentar uns. Isso conserva o valor com sinal. Na interpretação sem sinal, ampliar um valor exige acrescentar zeros.

| Origem (4 bits) | Valor com sinal | Extensão para 8 bits |
|---|---:|---|
| 0110 | 6 | 00000110 |
| 1010 | -6 | 11111010 |
| 1000 | -8 | 11111000 |
| 1111 | -1 | 11111111 |

1010 ampliado com zeros vira 00001010, valor +10 em oito bits com sinal; não preserva -6. Por quê repetir uns preserva o negativo? Na ampliação, o novo peso negativo e a soma dos pesos positivos adicionados equivalem ao peso negativo anterior. Para passar de quatro para oito bits, -128+64+32+16+8=-8.

Estreitar uma representação não é automaticamente seguro. Por exemplo, +10 em oito bits (00001010) não cabe em quatro bits com sinal; manter 1010 dá -6. Antes de estreitar, conferir a faixa desejada. Diferenciar preservar um padrão de bits, preservar um valor e preservar um tipo.

Conexão com 202: saldo pode exigir inteiro com sinal; quantidade de itens pode ter domínio não negativo mesmo quando representada em tipo com sinal. Um código "007" continua textual se os zeros iniciais são significativos. Escolher o tipo pelo significado e validar limites do domínio separadamente. Não presumir largura real de inteiro do Portugol, nem comportamento de seu overflow. B introduzirá operações e regras específicas de Java.

## 7. Atividades de aplicação

Dez atividades autorais opcionais, com pistas e soluções. Declarar largura e interpretação em cada resposta.

### A1. Contagem e faixa
Quantos padrões existem em cinco bits? Quais as faixas sem sinal e em complemento de dois?
Pista: 2⁵ padrões; o peso negativo é -2⁴.
Solução: 32 padrões; 0–31 sem sinal e -16–15 com sinal.

### A2. Pesos
Interprete 1101 em quatro bits nos dois modelos.
Pista: substituir apenas o peso do primeiro bit.
Solução: 8+4+1=13 sem sinal; -8+4+1=-3 em complemento de dois.

### A3. Duas interpretações
Em oito bits, interprete 10000001, primeiro sem sinal, depois em complemento de dois.
Pista: recuperar 108 e subtrair 256 se o primeiro bit for um.
Solução: 129 e -127. A resposta sem sinal de 108 continua correta.

### A4. Codificar negativo
Represente -25 em oito bits com sinal por soma do módulo.
Pista: 256−25.
Solução: 231=128+64+32+4+2+1; 11100111. Conferência: -128+64+32+4+2+1=-25.

### A5. Negação modular
Obtenha -18 em oito bits a partir de +18 por inversão e soma de um.
Pista: 18=00010010.
Solução: inverter 11101101; somar um 11101110; interpretação -18.

### A6. Fronteiras
Quais dentre -129, -128, -1, 0, 127, 128 são representáveis exatamente em oito bits com sinal?
Pista: faixa -128 a 127.
Solução: -128,-1,0,127; -129 e 128 não cabem. Não truncar para representar exatamente.

### A7. Mínimo sem oposto
Negue modularmente 1000 em quatro bits. O resultado representa +8?
Pista: inverter e somar um mantendo quatro posições.
Solução: 0111+1=1000, ainda -8. +8 não é representável nessa largura.

### A8. Extensão
Amplie 1101 de quatro para oito bits preservando primeiro o valor com sinal e depois o sem sinal.
Pista: repetir bit inicial para sinal, zero para sem sinal.
Solução: 11111101 preserva -3; 00001101 preserva 13.

### A9. Estreitamento
00001111 em oito bits com sinal pode ser representado exatamente em quatro bits com sinal? O que ocorre se conservar só quatro bits inferiores?
Pista: +15 excede o máximo 7.
Solução: não; 1111 representa -1 em complemento de dois de quatro bits. O padrão restante não preserva o valor.

### A10. Tipo e domínio
Um sistema fictício aceita saldo de -20 a 20 e quantidade de 0 a 50. Qual largura mínima de complemento de dois para representar cada domínio inteiro? Basta escolher a largura?
Pista: comparar faixas de cinco, seis e sete bits.
Solução: saldo exige seis bits (-32–31); quantidade exige sete (-64–63). É necessário também validar as faixas de negócio. Isso é modelo de representação, não declaração de tipos reais do Portugol.

## 8. Síntese e continuidade

A representação com sinal não altera a quantidade de padrões, mas sua interpretação. Complemento de dois usa um peso negativo e faixa assimétrica. Codificar exige conferir domínio representável; ampliar ou estreitar requer saber se o valor deve ser preservado. O mesmo padrão pode ter significados diferentes.

B distinguirá resultado matemático, overflow, carry e comportamento de operações Java. C introduzirá pesos fracionários e ponto flutuante. Ambas independentes após A, conforme aulas-base.

## Registro editorial

Reconsultados capítulos pertinentes de 107,108,202 e planejamento. Recuperação acadêmica: valor posicional, conversões, zeros à esquerda, largura sem sinal e tipos. Complemento autoral: pesos com sinal, tabela, métodos de codificação, extensão e exercícios. Verificação matemática independente em JavaScript: todos os padrões de quatro e oito bits, equivalência de interpretação por pesos e por subtração do módulo, ida e volta, negação modular, extensão de sinal e fronteiras. Não executados Portugol ou Java; não reabertas apostilas originais. Sem alteração de manifesto, banco transversal ou runtime.
