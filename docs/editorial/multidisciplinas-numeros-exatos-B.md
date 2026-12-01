# Quando os números não são exatos — B. Operações, limites e overflow

**Estado:** unidade editorial, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas203, 204, 307 e unidade A.
**Áreas:** Arquitetura de Computadores, Lógica de Programação e Java. Prática Java opcional.

## Problema condutor

Um contador de unidades deve aumentar sem jamais ficar negativo. O operador de adição está correto, mas, depois de uma atualização, o contador apresenta um número negativo. Como distinguir entrada inválida, limite de negócio, limite do tipo e falha de representação?

## Objetivos

- Distinguir resultado matemático, resultado modular e faixa representável.
- Separar carry de overflow com sinal.
- Prever a largura efetiva de expressões inteiras Java e os efeitos de casts.
- Detectar operações fora da faixa e preservar o estado válido.
- Construir testes de fronteira, inclusive para resultados intermediários.

## 1. Recuperação acadêmica: calcular antes de atribuir

203 separa entrada, processamento e saída. Em total = a + b, primeiro se calcula a expressão e depois se armazena o resultado. A precedência também determina resultados intermediários. 204 ensina condições, alternativas e testes nos limites. 307 distingue tipos, conversões, validação e exceções. Uma entrada pode ser um inteiro válido sem satisfazer o domínio do problema.

A unidade A mostrou que oito bits com sinal representam -128 a 127, enquanto oito bits sem sinal representam 0 a 255. Os exemplos modulares abaixo são modelos didáticos, não afirmações sobre a implementação de inteiro do Portugol.

## 2. Resultado matemático, largura e carry

Se uma operação inteira excede a faixa escolhida, ocorre overflow no sentido de resultado não representável. Para o modelo modular de n bits, conservar os n bits inferiores equivale a reduzir o resultado ao resto não negativo módulo 2^n. Em oito bits, esse resto fica entre 0 e 255. Para interpretação com sinal, subtrair 256 quando o resto é maior ou igual a 128.

| Operação | Resultado matemático | Padrão de 8 bits | Interpretação escolhida |
|---|---:|---|---|
| 127 + 1 | 128 | 10000000 | -128 com sinal |
| -128 - 1 | -129 | 01111111 | 127 com sinal |
| 255 + 1 | 256 | 00000000 | 0 sem sinal |
| -1 + 1 | 0 | 00000000 | 0 com sinal |

Carry de saída de uma adição binária é o bit que ultrapassa a largura. Em 01111111 + 00000001 não há carry de saída, porém há overflow com sinal. Em 11111111 + 00000001 há carry de saída, mas interpretando -1 + 1 não há overflow com sinal. Assim, carry e overflow com sinal não são equivalentes.

Para adição de dois valores com sinal, se os operandos têm o mesmo sinal e o resultado modular possui sinal oposto, houve overflow. Com sinais opostos, a soma cabe na faixa. Esse critério é para adição, não uma regra universal para multiplicação ou subtração. Não usar apenas a negatividade do resultado como detector.

## 3. Tipos inteiros e promoção em Java

| Tipo | Bits | Faixa |
|---|---:|---|
| byte | 8 | -128 a 127 |
| short | 16 | -32768 a 32767 |
| int | 32 | -2147483648 a 2147483647 |
| long | 64 | -9223372036854775808 a 9223372036854775807 |

Nas operações aritméticas binárias entre esses tipos, byte e short são promovidos a int; se um operando é long, o outro também é convertido a long. A promoção acontece antes da operação. Inteiros Java usam complemento de dois; uma soma, subtração ou multiplicação inteira comum conserva os bits inferiores do resultado na largura efetiva, sem lançar exceção apenas por overflow.

```java
byte a = 127;
byte b = 1;
int soma = a + b;           // 128
byte estreito = (byte) soma; // -128
// byte erro = a + b;       // Não compila
```

Aqui a soma não sofreu overflow de int. O cast descartou informação ao estreitar o resultado. A atribuição direta não é permitida para essa expressão de variáveis. Existe uma exceção para expressões constantes int representáveis no tipo de destino, como byte pequeno = 10 + 20; não generalizar para variáveis.

A ampliação de int para long preserva o valor de qualquer int, mas não recupera informação perdida anteriormente.

## 4. A largura do resultado intermediário

```java
int a = 50000;
int b = 50000;
long tarde = a * b;
long cedo = (long) a * b;
long tambemTarde = (long) (a * b);
```

O resultado matemático é 2500000000. As duas expressões tardias calculam primeiro em int e produzem -1794967296; somente então convertem esse número para long. A expressão cedo produz 2500000000, pois a multiplicação já acontece em long.

O sufixo L indica literal long: 50000L * 50000 também calcula em long. Aumentar a largura reduz o risco para determinados domínios, mas long também possui limites. Para inteiros arbitrariamente grandes, BigInteger é uma possibilidade futura; não é pré-requisito desta unidade.

## 5. Divisão inteira e fronteiras especiais

Em Java, a divisão inteira trunca o quociente em direção a zero: 7 / 2 = 3; -7 / 2 = -3; -7 % 2 = -1. Dividir inteiro por zero lança ArithmeticException quando a operação é avaliada. O resultado fracionário pertence à unidade C.

Existe um caso particular: Integer.MIN_VALUE / -1 produz Integer.MIN_VALUE, sem exceção. O quociente matemático +2147483648 não cabe em int. Promover antes da divisão resolve este caso: ((long) Integer.MIN_VALUE) / -1 produz 2147483648. A mesma assimetria existe para o mínimo de long; não confundir divisão por zero com overflow.

## 6. Detecção e atualização segura

Java 8 oferece Math.addExact e Math.multiplyExact, com variantes para int e long. Quando o resultado inteiro não cabe no tipo da operação, esses métodos lançam ArithmeticException. Um retorno normal não garante que o resultado satisfaça as regras de negócio.

Cenário autoral: estoque inteiro não negativo; capacidade máxima 1000; cada entrada deve ser positiva. A atualização só ocorre depois de conferir o candidato. Os métodos abaixo operam sobre valores já convertidos, sem interface gráfica. A exceção de conversão de texto continua sendo tratada separadamente, como em 307.

```java
public class EstoqueSeguro {
    static final int LIMITE = 1000;

    static int receber(int atual, int entrada) {
        if (atual < 0 || atual > LIMITE || entrada <= 0) {
            throw new IllegalArgumentException("Dados invalidos");
        }
        int candidato = Math.addExact(atual, entrada);
        if (candidato > LIMITE) {
            throw new IllegalArgumentException("Capacidade excedida");
        }
        return candidato;
    }

    public static void main(String[] args) {
        int estoque = 990;
        int[] entradas = {10, 1, 0, -5, Integer.MAX_VALUE};
        for (int entrada : entradas) {
            try {
                estoque = receber(estoque, entrada);
                System.out.println("Aceito: " + estoque);
            } catch (ArithmeticException e) {
                System.out.println("Overflow: " + estoque);
            } catch (IllegalArgumentException e) {
                System.out.println("Rejeitado: " + estoque);
            }
        }
    }
}
```

Saída esperada: Aceito: 1000; Rejeitado: 1000 (três vezes); Overflow: 1000. Cada tentativa começa no estado deixado pela anterior. Se receber lança exceção, a atribuição não acontece. IllegalArgumentException indica domínio inválido neste contrato; ArithmeticException indica resultado não representável. Uma alternativa sem exceção aritmética neste domínio é testar entrada > LIMITE - atual antes de somar, após validar ambos. A diferença é segura porque atual já pertence a 0–1000. Não transpor essa fórmula para domínios arbitrários sem analisar suas fronteiras.

Para multiplicação de int, Math.multiplyExact(50000, 50000) lança ArithmeticException; Math.multiplyExact(50000L, 50000L) retorna 2500000000. Escolher a variante pelo domínio, não pelo tipo da variável que receberá o retorno.

## 7. Atividades de aplicação

### B1. Fronteira positiva
Calcule 126+1 e 127+1 em oito bits com sinal. Pista: máximo 127.
Solução: 127 (01111111), sem overflow; -128 (10000000), com overflow.

### B2. Fronteira negativa
Calcule -128-1 no mesmo modelo. Pista: reduza -129 módulo 256.
Solução: 127 (01111111); o resultado matemático não cabe.

### B3. Carry
Compare 01111111+00000001 e 11111111+00000001 com sinal.
Pista: examine o nono bit e a faixa matemática separadamente.
Solução: primeira sem carry, com overflow; segunda com carry, sem overflow (-1+1=0).

### B4. Promoção
byte x=120; byte y=10; int z=x+y; qual valor? E (byte)z?
Pista: a operação usa int.
Solução: 130 e -126; a perda ocorre no cast, não na adição.

### B5. Multiplicação intermediária
int x=60000, y=40000; long t=x*y; preveja t e corrija.
Pista: 2400000000 excede o máximo int.
Solução: -1894967296; long t=(long)x*y; produz 2400000000.

### B6. Divisão
Preveja -9/4, -9%4 e Integer.MIN_VALUE/-1.
Pista: truncamento rumo a zero e assimetria.
Solução: -2, -1, -2147483648.

### B7. Exceções diferentes
Classifique Integer.parseInt("2147483648"), Math.addExact(Integer.MAX_VALUE,1) e a entrada -1 para estoque.
Pista: conversão, operação, domínio.
Solução: NumberFormatException; ArithmeticException; inteiro representável, mas entrada inválida segundo o contrato.

### B8. Limite sem overflow
Estoque 995, entrada 6. Math.addExact retorna 1001. Aceitar?
Pista: capacidade 1000.
Solução: rejeitar e manter 995; não houve overflow, mas o domínio foi violado.

### B9. Sequência
Estoque 998, entradas 2, 3, -1, 1. Registre estados.
Pista: validar antes de atribuir.
Solução: 1000, 1000, 1000, 1000; somente a primeira tentativa é aceita.

### B10. Multiplicação exata
Compare Math.multiplyExact(46340,46340) e Math.multiplyExact(46341,46341).
Pista: compare quadrados com Integer.MAX_VALUE.
Solução: 2147395600; ArithmeticException (2147488281 excede a faixa).

### B11. Critério seguro
Para estoque válido 0–1000 e entrada positiva, explique por que entrada <= 1000-atual permite somar com segurança.
Pista: a diferença está entre 0 e 1000.
Solução: a condição equivale a atual+entrada <= 1000 na matemática; a diferença é representável, e a soma aceita fica entre 1 e 1000.

### B12. Testes discriminantes
Proponha testes independentes para estoque 999 que diferenciem sucesso, capacidade excedida, entrada zero, entrada negativa e overflow.
Pista: reinicie o estado em cada caso.
Solução: 1, 2, 0, -1, Integer.MAX_VALUE; respectivamente 1000, 999, 999, 999, 999. Nos últimos quatro, rejeitar; o último lança ArithmeticException no cálculo. Critério: verificar categoria e estado, não apenas mensagem.

## 8. Síntese e continuidade

A faixa do tipo é diferente do domínio de negócio. A largura da operação precede a atribuição; cast tardio não corrige overflow anterior. Validar candidatos antes de atualizar o estado impede propagar resultados inválidos. C estudará frações binárias e ponto flutuante, independentemente de B após A.

## Registro editorial

Reconsultadas aulas203,204,307 da Library e unidade A; apostilas originais não reabertas. Referências oficiais: [JLS SE 8 §4.2](https://docs.oracle.com/javase/specs/jls/se8/html/jls-4.html#jls-4.2), [§5.1.3 e §5.6.2](https://docs.oracle.com/javase/specs/jls/se8/html/jls-5.html), [§15.17 e §15.18](https://docs.oracle.com/javase/specs/jls/se8/html/jls-15.html), [Math Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/lang/Math.html). Exemplos autorais e contrato fictício. Conferidos 65536 pares de adição de oito bits por redução modular e BigInt.asIntN em JavaScript. Código Java deve ser testado separadamente; não implica execução de Portugol, Swing ou runtime Pythoteca. Sem alteração de manifesto ou banco transversal.
