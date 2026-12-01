# Da lógica aos bits e circuitos — C. Operações lógicas sobre palavras de bits

**Estado:** unidade editorial complementar, fora do manifesto distribuído.
**Bases:** aulas107,108,204 e unidade A. Extensão Java opcional após aula307. Etapa 4 para estudo escrito, etapa 5 para extensão. Não exige unidade B.

## Objetivos

- Aplicar funções booleanas independentemente a cada posição de uma palavra.
- Interpretar máscaras e consultar, ativar, limpar e alternar bits.
- Distinguir deslocamento de rotação e reconhecer a perda de bits.
- Relacionar operações do modelo de quatro bits aos operadores Java sem confundir larguras.
- Verificar resultados manualmente e, opcionalmente, por execução de código.

## 1. Recuperação da representação

107 estabelece valor posicional e bits; 108 trabalha inteiros não negativos e largura fixa; 204 distingue condições e operadores lógicos. A apresenta AND, OR, NOT e XOR. Aplicá-los a palavras de bits é aprofundamento autoral, não atribuído às apostilas.

Neste modelo, uma palavra é uma sequência de quatro bits, não uma palavra textual nem o tamanho universal de uma palavra de máquina. As posições da esquerda à direita são 3,2,1,0, com pesos 8,4,2,1. 1010 representa 10 e 0110 representa 6. Alinhar pela direita preserva a correspondência entre pesos. Todos os valores de entrada do modelo estão entre 0 e 15; rejeitar outros valores, em vez de truncar silenciosamente a entrada. Quando a operação exige truncamento do resultado, ele será declarado explicitamente.

## 2. Operações bit a bit

Cada par de posições é tratado pela função da unidade A. Não há transporte de uma coluna para outra em AND, OR, XOR ou NOT. Por exemplo, com X=1010 e M=0110:

| Operação | Resultado | Decimal |
|---|---|---:|
| X AND M | 0010 | 2 |
| X OR M | 1110 | 14 |
| X XOR M | 1100 | 12 |
| NOT X (quatro bits) | 0101 | 5 |

Para AND, a coluna de peso 2 é a única com ambos os bits iguais a 1. OR mantém todas as posições onde pelo menos uma entrada contém 1. XOR mantém as posições em que diferem. NOT inverte cada bit, dentro da largura escolhida. A relação NOT X=15-X vale neste modelo de quatro bits sem sinal; não é uma fórmula universal para complementos de qualquer largura.

Não confunda 1010 AND 0110 com uma condição de dois valores booleanos. A operação sobre palavras produz uma palavra de quatro bits; a comparação de um resultado numérico com zero pode produzir um booleano. Também não confunda XOR com soma: 0011 XOR 0001=0010, enquanto a soma aritmética é 0100. Os transportes da soma serão tratados em D.

## 3. Máscaras e consulta

Uma máscara é um padrão de bits que seleciona posições para determinada operação. No contrato deste exercício fictício, os quatro bits significam configurações independentes de uma bancada de estudo: bit 0 luz de leitura, bit 1 ventilação, bit 2 sinal visual, bit 3 modo silencioso. Não são comandos para equipamentos reais. A codificação 1 significa configuração ativa.

| Posição | Peso decimal | Máscara |
|---|---:|---|
| 0 | 1 | 0001 |
| 1 | 2 | 0010 |
| 2 | 4 | 0100 |
| 3 | 8 | 1000 |

Se X=1010, a máscara 0100 consulta bit 2: X AND 0100=0000, portanto inativo. A máscara 0010 consulta bit 1: resultado 0010, portanto ativo. Compare com zero, não com 1: 0010 vale 2. Para consultar qualquer bit de uma máscara múltipla, o resultado deve ser diferente de zero; para consultar se todos os bits selecionados estão ativos, compare X AND M com M. Para máscara zero, o teste de qualquer bit é falso e o teste de todos é verdadeiro por vacuidade (nenhum bit solicitado). Se o problema exigir seleção não vazia, valide a máscara separadamente.

## 4. Ativar, limpar e alternar

| Intenção | Expressão | Efeito em uma posição selecionada |
|---|---|---|
| Ativar | X OR M | Fica 1 |
| Limpar | X AND NOT M | Fica 0 |
| Alternar | X XOR M | Inverte |
| Extrair | X AND M | Mantém o bit selecionado, zera os demais |

NOT M usa quatro bits. Nas três primeiras operações, posições com máscara zero permanecem como estavam. Na extração, posições com máscara zero ficam zero. Não confunda limpar com extrair: limpar bit 2 usa NOT 0100=1011; extrair bit 2 usa 0100.

Partindo de X=1010, M=0100, ativar produz 1110; limpar produz 1010; alternar produz 1110; extrair produz 0000. São quatro operações independentes sobre o mesmo X inicial. Se aplicar alternativamente XOR duas vezes com a mesma máscara, recupera X. Ativar ou limpar duas vezes com a mesma máscara tem o mesmo efeito que uma vez.

Rastreamento sequencial distinto: começar 1010, ativar 0100 →1110, limpar 0010 →1100, alternar 1001 →0101. Registrar o estado após cada operação evita confundir casos independentes com operações sucessivas.

## 5. Deslocamentos: extensão escrita

Deslocar à esquerda uma posição move bits para pesos maiores, descarta o que sai pela esquerda e preenche a direita com zero. Deslocar à direita no modelo sem sinal move bits para pesos menores, descarta o que sai pela direita e preenche a esquerda com zero. Rotação, que não estudaremos aqui, recolocaria bits descartados no extremo oposto.

| Entrada | Esquerda 1 | Direita 1 |
|---|---|---|
| 1010 | 0100 | 0101 |
| 0011 | 0110 | 0001 |
| 1111 | 1110 | 0111 |
| 0001 | 0010 | 0000 |

Para deslocamento de k posições, com 0≤k≤4, esquerda = resto de X×2^k dividido por 16; direita = parte inteira de X/2^k. Quatro posições zeram a palavra. O exemplo 1010 à esquerda produz 0100, não 10100: o bit de peso 16 excede a largura. Se quisermos preservar o resultado matemático 20, precisamos ampliar a representação. Esses deslocamentos são definidos pelo nosso contrato, não por todas as linguagens.

## 6. Extensão opcional Java 8

Após 307, compare operações de inteiros e de booleanos. Java int tem 32 bits; não existe tipo primitivo de quatro bits. Os literais 0b1010 e 0b0100 representam inteiros 10 e 4; 0xF é hexadecimal para 15. A máscara 0b1111 conserva as quatro posições inferiores. Para entradas previamente validadas, AND, OR e XOR não excedem quatro bits. Complemento e deslocamento esquerdo precisam de máscara no resultado do modelo.

Para inteiros, & é AND, | é OR, ^ é XOR e ~ é complemento bit a bit. Operações sobre byte, short e char são promovidas a int quando não há operando long; não supor que ~byte retorne byte. Para booleanos primitivos, & e | também realizam AND e OR, avaliando o segundo operando quando a avaliação do primeiro termina normalmente. && e || podem dispensar essa avaliação; ^ booleano é XOR e ! é negação lógica. ~ não é negação de booleano.

Java << desloca à esquerda; >> preserva o sinal e >>> preenche com zeros à esquerda. Para nossos int não negativos e distâncias de 0 a 4, >> e >>> dão o mesmo resultado. Em int, a distância efetiva utiliza os cinco bits inferiores do segundo operando (em long, seis); não extrapolar a regra de quatro bits para deslocamentos Java de qualquer distância. Negativos e complemento de dois não são requisitos desta unidade.

Exemplo completo, salve como Mascaras.java:

```java
public class Mascaras {
    static final int LIMITE = 0b1111;
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError();
    }
    public static void main(String[] args) {
        int x = 0b1010, m = 0b0100;
        System.out.println(x & m);
        System.out.println(x | m);
        System.out.println(x ^ m);
        System.out.println(x & (~m & LIMITE));
        System.out.println(~x & LIMITE);
        conferir((x & m) == 0);
        conferir((x | m) == 14);
        conferir((x ^ m) == 14);
        conferir((x & (~m & LIMITE)) == 10);
        conferir((~x & LIMITE) == 5);
        conferir(((x << 1) & LIMITE) == 4);
        conferir((x >>> 1) == 5);
        String entrada = null;
        conferir(!(entrada != null && !entrada.isEmpty()));
        boolean falhou = false;
        try { boolean teste = entrada != null & !entrada.isEmpty(); }
        catch (NullPointerException e) { falhou = true; }
        conferir(falhou);
        conferir(true ^ false);
        byte pequeno = 10;
        conferir((~pequeno & LIMITE) == 5);
    }
}
```

Saída esperada em cinco linhas: 0, 14, 14, 10, 5. A exceção deliberada é confinada ao teste; em uma aplicação, use curto-circuito para proteger a referência e não provoque exceção como estratégia de validação. conferir lança AssertionError se uma previsão falhar, sem depender de habilitar assert. O exemplo usa entradas fixas válidas; não é leitor de entradas nem programa Swing.

## 7. Atividades de aplicação

### C1. Posições
Identifique os bits ativos de 1010 e seus pesos.
Pista: numere da direita para a esquerda a partir de zero.
Solução: posições 3 e 1, pesos 8 e 2.

### C2. Alinhamento
Complete o número 3 para quatro bits e encontre sua largura fixa.
Pista: 3=2+1.
Solução: 0011.

### C3. AND
Calcule 1101 AND 0110.
Pista: somente ambos iguais a 1.
Solução: 0100, decimal 4.

### C4. OR
Calcule 1101 OR 0110.
Pista: pelo menos um bit 1.
Solução: 1111, decimal 15.

### C5. XOR
Calcule 1101 XOR 0110.
Pista: posições diferentes.
Solução: 1011, decimal 11.

### C6. NOT
Inverta 0011 em quatro bits.
Pista: preserve largura.
Solução: 1100, decimal 12.

### C7. Consulta
Bit 3 de 1001 está ativo? Por que comparar resultado com 1 falha?
Pista: máscara 1000.
Solução: AND resulta 1000 (8), diferente de zero, mas não igual a 1.

### C8. Máscara múltipla
Para X=1010 e M=1100, existe algum selecionado ativo? Todos estão ativos?
Pista: compare AND com zero e M.
Solução: resultado 1000; algum sim, todos não.

### C9. Ativar
Ative posições 0 e 2 de 1010.
Pista: máscara 0101 e OR.
Solução: 1111.

### C10. Limpar
Limpe posição 3 de 1101.
Pista: AND com NOT 1000.
Solução: 1101 AND 0111=0101.

### C11. Alternância
Alterne posições 3 e 0 de 0110; repita.
Pista: XOR com 1001.
Solução: 1111 e depois 0110.

### C12. Rastreamento
Comece 0011, ative 1000, limpe 0001, alterne 0110.
Pista: use estado anterior de cada passo.
Solução: 1011,1010,1100.

### C13. Deslocamentos
Desloque 1101 uma posição à esquerda e duas à direita, independentemente.
Pista: quatro bits, sem rotação.
Solução: 1010 e 0011.

### C14. Fronteira
Desloque 1111 quatro posições à esquerda no modelo. Qual diferença para multiplicar 15 por 16?
Pista: limite da palavra.
Solução: 0000, enquanto a multiplicação matemática resulta em 240.

### C15. Java opcional
Por que (~0b0011) & 0xF, e não apenas ~0b0011, representa NOT de quatro bits?
Pista: int tem 32 bits.
Solução: a máscara conserva apenas os quatro bits inferiores, produzindo 12 (1100).

### C16. Java opcional
Com entrada=null, compare entrada != null && !entrada.isEmpty() e entrada != null & !entrada.isEmpty().
Pista: avaliação do segundo operando.
Solução: a primeira é falsa sem avaliar isEmpty; a segunda lança NullPointerException.

## 8. Síntese e continuidade

Funções booleanas podem operar posição a posição. Máscaras expressam quais posições queremos consultar ou modificar. Largura determina os bits disponíveis; operadores de linguagens seguem regras próprias. D estudará soma binária com transporte, retomando B sem exigir esta unidade. E combinará operações de palavra e soma na ULA L01.

## Registro editorial

Reconsultados capítulos pertinentes de [107](../../modules/aula107.json), [108](../../modules/aula108.json), [204](../../modules/aula204.json), [307](../../modules/aula307.json) e planejamento; apostilas originais não reabertas. Extensão técnica referenciada na [JLS SE 8, capítulo 15](https://docs.oracle.com/javase/specs/jls/se8/html/jls-15.html), §§15.15,15.19,15.22–15.24. Conferência independente em JavaScript: 1712 verificações matemáticas; 256 pares X,M com seis comparações cada, 16 complementos e 160 comparações de deslocamento. Exemplo Mascaras compilado com javac --release 8 e executado em OpenJDK 21.0.12.1 Debian; cinco linhas esperadas, 11 verificações sem falhas, major version 52 confirmada por javap, três avisos de obsolescência de alvo Java 8. Não é execução em JVM 8, NetBeans, Portugol ou simulação eletrônica. CI pendente; manifesto, runtime e banco transversal preservados.
