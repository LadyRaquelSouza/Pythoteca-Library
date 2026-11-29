# Do bit à imagem — A. Uma cor, várias representações

**Estado:** unidade auditada editorialmente, complemento autoral. Não integra o manifesto distribuído.  
**Bases:** aula107 (bases e agrupamento de bits), aula108 (pesos e largura fixa), aula109 (RGB, pixels, CSS e interpretação). Esses módulos foram consultados nesta rodada; as apostilas originais não foram reabertas. Não atribuir o conteúdo novo à professora.  
**Áreas:** Arquitetura e representação computacional; ponte introdutória para interfaces e TI. Nenhum conhecimento de Java ou Word é exigido nesta unidade.

## Problema condutor

Uma pessoa recebe três registros da mesma cor: uma tripla decimal, uma sequência de bytes e um código hexadecimal. Como verificar se descrevem a mesma cor, sem depender de olhar para uma amostra na tela? Nesta unidade vamos construir um pequeno procedimento de tradução e conferência entre ferramentas. A aparência é uma observação útil, mas não é prova de equivalência dos dados.

## Objetivos

Ao terminar, você deverá conseguir:
- preservar os limites e a ordem dos três campos ao traduzir representações;
- distinguir largura de campo, valor numérico e escrita de um valor;
- explicar o contrato de interpretação de uma sequência de bytes;
- localizar a origem de uma divergência entre duas representações;
- justificar quando uma comparação numérica não basta para afirmar igualdade de cor física.

## 1. Recuperação breve

Um byte contém oito bits. Um campo inteiro sem sinal de oito bits tem 256 códigos, de 0 a 255. Cada grupo de quatro bits tem 16 códigos, de 0 a F em hexadecimal. Na aula109, a tripla RGB de oito bits por canal usa três campos independentes. Não é necessário repetir toda a Mesa de Conversão: recupere os pesos 128,64,32,16,8,4,2,1 e o significado de R, G e B.

Pergunta de entrada: 00001100 e 1100, ambos binários, têm o mesmo valor? Sim, 12; a primeira escrita especifica oito posições, a segunda quatro. A diferença é decisiva quando a largura identifica a separação de campos.

## 2. O contrato da representação

A sequência de símbolos não determina sozinha o que representa. Vamos fixar uma convenção para os exemplos desta trilha: três canais inteiros sem sinal de oito bits, na ordem vermelho, verde, azul, com interpretação sRGB para os exemplos de cor. Cada canal possui um intervalo permitido, uma posição e um significado. Chamaremos esse conjunto de regras de contrato de representação.

| Campo | Significado | Largura | Intervalo |
|---|---|---:|---|
| R | componente vermelho codificado | 8 bits | 0–255 |
| G | componente verde codificado | 8 bits | 0–255 |
| B | componente azul codificado | 8 bits | 0–255 |

Em um editor, R=18 não significa necessariamente intensidade luminosa proporcional a 18/255. É um código numérico. O espaço de cor e a exibição também importam. A tripla não informa automaticamente como um arquivo guarda os bytes, nem o arranjo dos subpixels da tela.

## 3. Tradução de uma cor de referência

Vamos acompanhar RGB (18,160,205).

| Canal | Decimal | Pesos binários ativos | Binário de oito bits | Hexadecimal |
|---|---:|---|---|---|
| R | 18 | 16+2 | 00010010 | 12 |
| G | 160 | 128+32 | 10100000 | A0 |
| B | 205 | 128+64+8+4+1 | 11001101 | CD |

Cada par hexadecimal representa exatamente um byte. Por exemplo, CD corresponde a 12×16+13=205. O resultado, na notação CSS de seis dígitos, é #12A0CD.

```text
Decimal:      18       160      205
Binário:      00010010 10100000 11001101
Hexadecimal:  12       A0       CD
CSS:          #12A0CD
```

A escrita hexadecimal é mais compacta para leitura humana; não comprime os 24 bits de informação dos campos. Os caracteres escritos em um arquivo de texto e os três bytes de um formato binário são representações diferentes. Não deduza o tamanho do arquivo apenas contando os seis dígitos.

### Procedimento de conferência

1. Identifique a convenção e a ordem dos campos.
2. Verifique se todos os valores cabem na largura.
3. Traduza cada campo independentemente, mantendo zeros à esquerda.
4. Compare campos correspondentes, não apenas a soma.
5. Faça a tradução inversa dos campos divergentes; para confirmar equivalência completa, confira os três.

Esse procedimento é a conexão nova desta unidade: um método de verificar interoperabilidade de representações, além de saber fazer conversões isoladas.

## 4. Quando duas ferramentas discordam

Imagine dois registros de uma cor:
- ferramenta A: RGB (18,160,205);
- ferramenta B: sequência de bytes CD A0 12.

Se B declara ordem RGB, descreve (205,160,18), não a cor de A. Se B declara ordem BGR, o primeiro byte é azul, o segundo verde, o terceiro vermelho. Nesse caso descreve (18,160,205), a mesma tripla.

A sequência física de bytes não precisa coincidir com a ordem conceitual da tripla. Não confunda uma convenção de canais com a ordem de bytes de uma palavra inteira na memória (endianness), que será assunto complementar em outra unidade ou extensão.

### Um erro de largura

RGB (3,16,5) corresponde a 03 10 05, portanto #031005. Se alguém elimina zeros à esquerda em cada campo, obtém a escrita ambígua 3 10 5 e, ao juntar, 3105. Não é o código hexadecimal CSS RGB de seis dígitos desejado. Preservar o valor isolado não basta quando o comprimento identifica as fronteiras.

### Um erro de conferência

(18,160,205) e (205,160,18) somam 383, mas são triplas diferentes. Comparar somas não verifica a identidade dos canais. A próxima unidade mostrará como construir uma representação numérica única e reversível por pesos posicionais; o módulo109 já introduz essa ideia, e vamos aprofundar sua justificativa e uso, sem fingir que a fórmula é inédita.

## 5. Atividades de aplicação

As cinco atividades são autorais e opcionais. Não exigem programa, editor de imagens ou acesso a Word. Tente responder antes de consultar pistas e soluções.

### A1. Laudo de equivalência

Uma especificação pede RGB (9,80,240). Um arquivo de configuração apresenta #0950F0. Verifique cada campo pelos pesos ou pela decomposição hexadecimal. Escreva os três bytes em binário e conclua se a especificação foi preservada.

Pista: 50 hexadecimal não é cinquenta decimal.

Solução: 09=9, 50=5×16=80, F0=15×16=240. Binário 00001001 | 01010000 | 11110000. Equivalentes na convenção RGB definida. Aceitar outro método correto com conferência dos três campos.

### A2. Dois protocolos

O registro X declara RGB (7,64,200); o registro Y declara ordem BGR com bytes C8 40 07. Um terceiro registro Z declara ordem RGB com os mesmos bytes de Y. Quais registros representam a mesma tripla? Justifique.

Pista: o significado do primeiro campo depende da ordem declarada.

Solução: C8=200,40=64,07=7. X e Y equivalem; Z representa (200,64,7). Exigir a distinção da ordem e não somente comparação visual.

### A3. Campo incompleto

Um conversor recebe (0,15,128) e produz a cadeia 0F80 juntando representações hexadecimais mínimas de cada canal (0, F e 80). Escreva o código CSS de seis dígitos correto. Explique por que o conversor precisa preservar campos mesmo quando um valor é zero.

Pista: cada campo ocupa dois dígitos.

Solução: 00 0F 80, isto é, #000F80. A largura delimita campos; a saída mínima 0F80 não conserva a estrutura exigida. Não interpretar uma notação CSS de quatro dígitos como substituta de seis: sua convenção é diferente.

### A4. Encontrar a divergência

O registro decimal é RGB (34,129,16). Um relatório mostra os bytes 00100010 | 10000001 | 00010000 e o hexadecimal #228110. Outro relatório mostra #221081. Qual é coerente com os dados originais? Localize o erro no outro.

Pista: traduza cada par, mantendo as posições.

Solução: primeiro relatório coerente: 22=34,81=129,10=16. O segundo troca G e B. A resposta precisa identificar os campos trocados.

### A5. O que podemos garantir?

Duas telas exibem a mesma declaração CSS #12A0CD, mas parecem ter tonalidades ligeiramente diferentes. Uma colega conclui que uma das conversões está errada. Avalie a conclusão e proponha uma conferência que separe dados e aparência.

Pista: distinguir código, interpretação e dispositivo físico.

Solução: a declaração pode ser numericamente igual nas duas telas e a aparência variar por características, configuração ou gerenciamento de cor. Conferir os valores e a convenção primeiro; depois investigar condições de exibição. Não concluir defeito ou erro de conversão apenas pela diferença observada.

## 6. Síntese e continuidade

Uma cor digital pode ter diferentes escritas mantendo os mesmos campos. A conversão precisa preservar valor, largura, ordem e convenção. Não confunda hexadecimal com compressão, código numérico com luminosidade, nem equivalência de dados com aparência física idêntica.

Na unidade B, usaremos a aritmética posicional para explicar por que é possível reunir os três campos em um inteiro e recuperar cada um sem ambiguidade. Não será necessário usar operadores bit a bit.

## Registro editorial

Base consultada: modules/aula107.json, aula108.json e aula109.json. Recuperação: valor posicional, oito bits, RGB, agrupamento hexadecimal. Aprofundamento autoral: contrato explícito, conferência de equivalência entre registros, tratamento de ordem e largura, distinção de dados e aparência. Os exemplos foram elaborados para esta unidade; não são questões de apostilas. As conversões foram verificadas por cálculo inteiro; não houve teste em editores, CSS renderizado ou Java. As atividades ainda não possuem IDs de runtime e não alteram o banco de 149 questões.
