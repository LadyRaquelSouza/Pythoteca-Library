# Quando os números não são exatos — C. Frações binárias e ponto flutuante

**Estado:** unidade editorial, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas107,108,202,203,307 e unidade A; B não é pré-requisito.
**Áreas:** Arquitetura de Computadores, Lógica de Programação e Java.

## Problema condutor

Uma calculadora mostra 0,3; um programa Java mostra 0.30000000000000004 para 0.1+0.2. Como explicar a diferença sem atribuir uma falha à matemática? Quando uma aproximação é aceitável?

## Objetivos

- Converter frações binárias por pesos e multiplicações sucessivas.
- Explicar por que determinadas frações possuem expansão binária infinita.
- Distinguir faixa, precisão, arredondamento e apresentação.
- Interpretar resultados especiais e comparações aproximadas em Java.
- Selecionar estratégias numéricas conforme o domínio.

## 1. Recuperação acadêmica

107 e 108 ensinam pesos posicionais, conversões e largura fixa para inteiros não negativos. 202 distingue inteiro e real, com precisão computacional limitada. 203 distingue divisão inteira e fracionária. 307 apresenta float, double, conversões, parseDouble e formatação. A unidade A trata de representação inteira com sinal. Ponto flutuante não usa simplesmente complemento de dois para representar a magnitude fracionária. A extensão abaixo é autoral.

No texto usamos vírgula decimal; em literais Java usamos ponto. A base será indicada quando houver ambiguidade.

## 2. Pesos à direita da unidade

Em base dois, avançar uma posição à direita divide o peso por dois. À direita do separador binário temos 2^-1, 2^-2, 2^-3 e assim por diante.

| Posição | 1 | 0 | -1 | -2 | -3 | -4 |
|---|---:|---:|---:|---:|---:|---:|
| Peso | 2 | 1 | 0,5 | 0,25 | 0,125 | 0,0625 |
| Bits | 1 | 0 | 1 | 0 | 1 | 0 |

10,1010 em base dois vale 2+0,5+0,125=2,625 em decimal. O zero preserva a posição; acrescentar zeros à direita da parte fracionária não altera o valor.

Uma fração com k casas binárias pode ser escrita como inteiro dividido por 2^k. Por exemplo 0,101 em base dois = 5/8. Uma fração racional reduzida possui expansão binária finita exatamente quando seu denominador é potência de dois (incluindo 1). Se o denominador possui outro fator primo, não pode dividir uma potência de dois.

## 3. Converter decimal fracionário para binário

Para uma fração entre zero inclusive e um exclusive, multiplique por dois; a parte inteira (0 ou 1) é o próximo bit. Retire essa parte e repita com o restante. Se o restante zerar, terminou. Para números maiores, converta a parte inteira separadamente.

| Restante | Dobro | Bit | Novo restante |
|---|---|---|---|
| 0,625 | 1,25 | 1 | 0,25 |
| 0,25 | 0,5 | 0 | 0,5 |
| 0,5 | 1 | 1 | 0 |

Resultado 0,101 em base dois, conferido pela soma dos pesos.

Para 0,1 decimal, trabalhe com frações exatas, não com aproximações double:

| Restante | Dobro | Bit | Novo restante |
|---|---|---|---|
| 1/10 | 1/5 | 0 | 1/5 |
| 1/5 | 2/5 | 0 | 2/5 |
| 2/5 | 4/5 | 0 | 4/5 |
| 4/5 | 8/5 | 1 | 3/5 |
| 3/5 | 6/5 | 1 | 1/5 |

O restante 1/5 reaparece. A expansão é 0,0001100110011... em base dois. O bloco 0011 repete após o primeiro zero. Como 1/10 reduzido tem fator 5 no denominador, não termina. Parar depois de um número fixo de bits fornece aproximação, não igualdade.

## 4. Representação em ponto flutuante

A notação científica decimal 6250 = 6,25 × 10^3 separa significando e expoente. Analogamente 10,101 binário = 1,0101 binário × 2^1. Em ponto flutuante binário normalizado, o valor tem sinal, significando e expoente. O expoente permite deslocar a escala; o significando limita os algarismos significativos.

| Formato Java | Bits totais | Sinal | Expoente | Fração armazenada | Precisão normal |
|---|---:|---:|---:|---:|---:|
| float (binary32) | 32 | 1 | 8 | 23 | 24 bits |
| double (binary64) | 64 | 1 | 11 | 52 | 53 bits |

O bit inicial 1 dos valores normais é implícito. O expoente é codificado com deslocamento; padrões reservados representam zeros, subnormais e valores especiais. Não é necessário memorizar a codificação. Subnormais permitem valores menores que o mínimo normal, com menos bits significativos efetivos. Java SE 8 admite conjuntos de valores de expoente estendido em certas expressões não FP-strict; os exemplos usam strictfp para delimitar a semântica de referência.

Precisão não é quantidade fixa de casas decimais. Próximo de 2^53, double representa 2^53 e 2^53+2, mas não 2^53+1. A distância entre valores representáveis cresce conforme a magnitude. float encontra fronteira análoga em 2^24. A faixa é a extensão de magnitudes possíveis; a precisão indica a resolução disponível.

## 5. Aproximação, arredondamento e limites

Em Java, literais 0.1 e 0.2 são aproximações binárias; sua adição também é arredondada. No exemplo, o resultado exibido é 0.30000000000000004. Já 0.5+0.125=0.625 é exato. Não afirmar que toda operação double seja inexata.

O arredondamento binário usual é para o valor representável mais próximo, escolhendo o significando par em caso de empate. Isso explica 2^53+1 arredondar para 2^53. Formatar com duas casas pode mostrar 0,30, mas não altera a variável original.

Cancelamento numérico ocorre quando subtrair valores próximos elimina algarismos significativos comuns e pode expor erros anteriores. Por exemplo, (1e16+1)-1e16 resulta em zero em double, pois a adição já perdeu a unidade; a subtração não consegue recuperá-la. Não confundir com cancelamento de diálogo.

Overflow de ponto flutuante pode resultar em infinito; underflow envolve magnitudes muito pequenas, podendo produzir subnormais ou zero por arredondamento. Double.MIN_VALUE é o menor valor positivo não nulo, não o mais negativo; Double.MIN_NORMAL é o menor positivo normal. Double.MAX_VALUE é o maior positivo finito. Em contraste com divisão inteira por zero, 1.0/0.0 produz infinito positivo, 0.0/0.0 produz NaN. NaN significa resultado não numérico, não ausência de entrada. +0.0 e -0.0 comparam iguais por ==, mas seus recíprocos têm sinais opostos. NaN não compara igual nem a si mesmo com ==.

## 6. Comparações e prática opcional

Igualdade exata é adequada quando o contrato exige representação exata e as operações preservam essa representação. Para medidas aproximadas, escolha uma tolerância conforme resolução e domínio; não use epsilon universal.

Exemplo fictício: sensor fornece valores entre -100 e 100 graus; consideramos duas leituras suficientemente próximas se a diferença absoluta for no máximo 0,001 grau. Rejeitamos valores não finitos e fora do domínio. Esse critério é autoral, não especificação de equipamento. A própria fronteira é avaliada em double e pode sofrer arredondamento; se o limite precisar de interpretação decimal exata, adote outro modelo. Em grandezas que variam muito de escala, uma tolerância relativa compara a diferença com uma fração da maior magnitude absoluta; perto de zero, pode ser necessário combinar tolerância absoluta e relativa. Avaliar também overflow da diferença e do cálculo da tolerância no domínio escolhido. Não usar comparação aproximada para identidade, centavos ou limites contratuais exatos.

```java
public strictfp class Fracoes {
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError();
    }
    static boolean perto(double a, double b) {
        return Double.isFinite(a) && Double.isFinite(b)
            && Math.abs(a) <= 100 && Math.abs(b) <= 100
            && Math.abs(a-b) <= 0.001;
    }
    public static void main(String[] args) {
        double soma = 0.1 + 0.2;
        double n = 9007199254740992.0;
        System.out.println(soma);
        System.out.println(n == n + 1);
        System.out.println(1.0 / 0.0);
        System.out.println(0.0 / 0.0);
        conferir(soma == 0.30000000000000004);
        conferir(0.5 + 0.125 == 0.625);
        conferir(n == n + 1);
        conferir(n + 2 == 9007199254740994.0);
        conferir(16777216f + 1f == 16777216f);
        conferir(Double.isInfinite(Double.MAX_VALUE * 2));
        conferir(Double.MIN_VALUE / 2 == 0.0);
        conferir(1.0 / -0.0 == Double.NEGATIVE_INFINITY);
        conferir(Double.isNaN(0.0 / 0.0));
        conferir(perto(0.1+0.2, 0.3));
        conferir(!perto(Double.NaN, 0.3));
        conferir(!perto(10.0, 10.002));
        conferir(!perto(101, 101));
        conferir(!perto(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY));
    }
}
```

Saída: 0.30000000000000004, true, Infinity, NaN, em linhas separadas. conferir lança AssertionError caso a previsão falhe; não depende da opção -ea. Double.isFinite rejeita NaN e infinitos. A classe é autocontida e não exige Swing.

## 7. Atividades de aplicação

### C1. Pesos
Converta 11,011 binário. Pista: 2+1+1/4+1/8.
Solução: 3,375.

### C2. Conversão
Converta 0,375 decimal por multiplicações sucessivas. Pista: dobre o restante.
Solução: 0,75 (0); 1,5 (1, resta 0,5); 1 (1); 0,011 binário.

### C3. Finitude
Classifique 3/16, 1/5, 3/12 e 1/20. Pista: reduza antes de verificar o denominador.
Solução: finita, infinita, finita (1/4), infinita.

### C4. Truncamento
Qual valor representam os primeiros quatro bits fracionários de 0,1 decimal? Pista: 0001.
Solução: 1/16=0,0625; aproximação por truncamento, diferença 0,0375.

### C5. Notação
Normalize 101,01 binário. Pista: desloque duas posições.
Solução: 1,0101 binário × 2^2.

### C6. Precisão
Por que o double não representa todo inteiro até o máximo finito? Pista: 53 bits significativos.
Solução: a distância entre representáveis cresce; 2^53+1 não cabe exatamente embora sua magnitude esteja dentro da faixa.

### C7. Exatidão
Compare 0.5+0.125 com 0.1+0.2. Pista: denominadores reduzidos.
Solução: 0.625 exato; segunda soma resulta em 0.30000000000000004.

### C8. Apresentação
Formatar 0.1+0.2 com duas casas torna a variável exata? Pista: formatação retorna texto.
Solução: não; a apresentação pode ocultar a diferença, sem modificar a representação.

### C9. Valores especiais
Classifique 1.0/0.0, 0.0/0.0 e Double.MIN_VALUE/2. Pista: distinguir infinito, NaN e underflow.
Solução: infinito positivo, NaN, zero positivo.

### C10. Cancelamento
Preveja (1e16+1)-1e16. Pista: analise a adição primeiro.
Solução: zero; a unidade foi perdida no resultado intermediário.

### C11. Comparação
No contrato do sensor, avalie perto(10,10.0005), perto(10,10.002) e perto(NaN,10).
Pista: finitude, domínio e diferença.
Solução: true, false, false.

### C12. Escolha do modelo
Um contador de peças, uma temperatura aproximada e um preço contratual em centavos devem usar a mesma política?
Pista: diferença entre contagem, medida e valor decimal.
Solução: não; contador inteiro com faixa adequada, medida aproximada com tolerância justificada, preço com representação decimal exata ou centavos inteiros e política explícita de arredondamento. D ensinará essas alternativas.

## 8. Síntese e continuidade

Frações binárias usam potências negativas de dois. Algumas expansões não terminam e ponto flutuante representa apenas um conjunto finito de valores, com espaçamento variável. Faixa, precisão e apresentação são propriedades diferentes. Comparações dependem do significado do dado. D unirá os limites inteiros de B às aproximações de C para construir cálculos decimais verificáveis.

## Registro editorial

Bases 107,108,202,203,307 e A reconsultadas na Library; apostilas originais não reabertas. Referências para conferência: [JLS SE 8 §4.2.3–4.2.4](https://docs.oracle.com/javase/specs/jls/se8/html/jls-4.html), [§15.4](https://docs.oracle.com/javase/specs/jls/se8/html/jls-15.html#jls-15.4), [Double Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/lang/Double.html). Conferência em JavaScript: 2046 frações diádicas de denominadores 2^1 a 2^10, conversão e recuperação exatas. Código Fracoes compilado com javac --release 8 e executado em OpenJDK 21.0.12.1: 14 verificações passaram, quatro linhas de saída conforme previsto; três avisos sobre source/target 8 obsoletos. Não é teste em JVM 8, Portugol ou Swing. CI pendente. Manifestos e banco transversal inalterados.
