# Quando os números não são exatos — D. Decimais, arredondamento e dinheiro

**Estado:** unidade editorial, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas203,204,307 e unidades B,C.
**Áreas:** Lógica de Programação, Arquitetura e Java. Prática externa opcional.

## Problema condutor

Um programa calcula descontos de uma lista de compras. O total diverge em um centavo do valor esperado. O problema está na representação, no arredondamento ou na regra escolhida? Como construir um cálculo que possa ser reproduzido e conferido?

## Objetivos

- Distinguir representação decimal, escala, precisão e formato.
- Calcular percentuais e arredondar segundo uma política explícita.
- Escolher entre centavos inteiros e BigDecimal considerando seus limites.
- Implementar o contrato M01 sem double intermediário.
- Testar fronteiras, empates e preservação do estado.

## 1. Recuperação acadêmica: percentuais e tipos

203 apresenta operações, atribuição e precedência. 204 registra o desafio acadêmico de reajustar em 10% salários inferiores a 2500, mantendo o caso de salário alto para valores iguais ou superiores. A versão autoral da Library adiciona validação de salário positivo. O acréscimo é salário × 0,10; o novo salário é salário + acréscimo, equivalente matematicamente a salário × 1,10. Para 2000, o acréscimo é 200 e o novo salário 2200. Para 2500, não há reajuste nesse exercício.

307 apresenta double, conversões e formatação; B mostra limites de inteiros; C explica aproximação binária. Não substituímos a solução acadêmica em Portugol ou Swing. O tratamento decimal exato abaixo é aprofundamento autoral.

## 2. Representar decimais e escolher a unidade

BigDecimal representa um inteiro de precisão arbitrária combinado com uma escala inteira: valor = inteiro não escalado × 10^(-escala). Em 12.50, o inteiro é 1250 e a escala é 2. A precisão é a quantidade de algarismos do inteiro não escalado (zero tem precisão 1). Assim 12.50 tem precisão 4 e 12.5 tem precisão 3; ambos representam o mesmo número. A escala pode ser negativa, por exemplo 1E+3 tem escala -3 e representa 1000. Escala não é sinônimo de precisão.

```java
BigDecimal a = new BigDecimal("12.50");
BigDecimal b = new BigDecimal("12.5");
// a.compareTo(b) == 0: mesmo valor numérico
// a.equals(b): false, pois as escalas diferem
```

Em Java, importe java.math.BigDecimal. Para valores decimais recebidos por texto, prefira construir diretamente a partir do texto validado. new BigDecimal("0.1") representa exatamente um décimo. new BigDecimal(0.1) representa exatamente o valor binário aproximado do double recebido, não um décimo. BigDecimal.valueOf(0.1) usa a representação textual canônica do double e resulta em 0.1; porém valueOf(0.1+0.2) resulta em 0.30000000000000004. Não recupera automaticamente a intenção original.

Formato de entrada (12.50), valor decimal e apresentação brasileira (R$ 12,50) são camadas diferentes. Não arredonde ou converta em double apenas para exibir. BigDecimal é imutável: add, multiply e setScale retornam novos valores; não modificam o receptor.

## 3. Arredondamento como contrato

Arredondar para duas casas escolhe um valor na malha de centavos. HALF_UP escolhe o vizinho mais próximo e, em empate, afasta de zero. HALF_EVEN escolhe o mais próximo e, em empate, o vizinho cujo último algarismo retido é par. DOWN trunca em direção a zero.

| Valor exato | HALF_UP | HALF_EVEN | DOWN |
|---|---:|---:|---:|
| 1,245 | 1,25 | 1,24 | 1,24 |
| 1,255 | 1,26 | 1,26 | 1,25 |
| -1,245 | -1,25 | -1,24 | -1,24 |
| -1,255 | -1,26 | -1,26 | -1,25 |
| 1,249 | 1,25 | 1,25 | 1,24 |

Esses modos não são regras universais de negócios. Escolher também o momento do arredondamento. Uma divisão decimal nem sempre termina: 1/3 não possui representação decimal finita. BigDecimal.ONE.divide(new BigDecimal("3")) lança ArithmeticException; divide(new BigDecimal("3"), 2, RoundingMode.HALF_UP) retorna 0.33. Importar java.math.RoundingMode. O erro não é overflow nem divisão por zero: falta uma política para representar o resultado infinito.

## 4. Centavos inteiros ou BigDecimal?

Para preço 12,50, podemos armazenar 1250 centavos. Somar e multiplicar por quantidade inteira conserva centavos exatos se os resultados couberem no tipo. O máximo int em centavos representa R$ 21.474.836,47; multiplicações intermediárias também precisam caber. long amplia a faixa, não elimina limites. Math.addExact e multiplyExact ajudam a detectar overflow.

Desconto de 10% sobre cinco centavos produz 4,5 centavos líquidos. Mesmo com inteiros, é necessário definir arredondamento. Para subtotal não negativo S em centavos, desconto de 10% e HALF_UP, o líquido em centavos é quociente inteiro de (90×S+50)/100. Para desconto zero, é S. Essa fórmula só vale para o domínio não negativo e exige verificar os intermediários; não usar para valores negativos ou taxas arbitrárias.

BigDecimal permite expressar diretamente 0.05 × 0.90 = 0.0450 e arredondar explicitamente. Possui limites de implementação, memória e escala; não é precisão infinita nem dispensa validação. Neste projeto, escolhemos BigDecimal para clareza do contrato e centavos inteiros como oráculo independente.

## 5. Contrato monetário M01

Cenário fictício, moeda BRL. Não constitui regra fiscal ou contábil. Preço unitário 0,00–9999,99; quantidade 1–1000. Entrada de máquina: preço com um a quatro dígitos ASCII, ponto e exatamente dois dígitos ASCII; quantidade com um a quatro dígitos ASCII. Zeros iniciais permitidos, sem sinal, espaços, vírgula, notação científica ou separador de milhar. Ausência/cancelamento é categoria distinta de erro de formato ou domínio. Desconto por linha: 0% ou 10%, selecionado explicitamente.

Subtotal = preço × quantidade, exato. Líquido = subtotal × fator (1 ou 0,90), arredondado uma vez por linha para duas casas com HALF_UP. Total é a soma dos líquidos arredondados, limitado a 9999999,99. A rejeição não altera o estado anterior.

| Preço | Quantidade | Desconto | Subtotal | Líquido |
|---:|---:|---:|---:|---:|
| 12,50 | 3 | 10% | 37,50 | 33,75 |
| 0,05 | 1 | 10% | 0,05 | 0,05 |
| 0,05 | 2 | 10% | 0,10 | 0,09 |
| 0,00 | 1 | 0% | 0,00 | 0,00 |
| 9999,99 | 1000 | 0% | 9999990,00 | 9999990,00 |

Duas linhas independentes de 0,05 com desconto resultam em 0,05+0,05=0,10. Uma única linha com quantidade 2 resulta em 0,09. Arredondar somente o agregado exato também daria 0,09. Não reagrupar linhas automaticamente, pois isso modifica o resultado segundo M01.

## 6. Exemplo Java 8 opcional e testes

O código usa somente entradas fictícias. Ausência é informada separadamente, sem tratar zero como ausência. matches verifica a cadeia inteira; [0-9] limita algarismos ASCII e [.] representa ponto literal. A quantidade com quatro dígitos cabe em int antes da validação do domínio. A escolha booleana representa apenas as duas taxas permitidas. O total anterior é interno ao programa e precisa estar válido e em escala 2. O exemplo retorna o candidato; o chamador atualiza somente após retorno normal.

```java
import java.math.BigDecimal;
import java.math.RoundingMode;

public class CompraDecimal {
    static final BigDecimal ZERO = new BigDecimal("0.00");
    static final BigDecimal LIMITE = new BigDecimal("9999999.99");
    static final BigDecimal FATOR = new BigDecimal("0.90");

    static BigDecimal acrescentar(BigDecimal total, String preco,
                                  String quantidade, boolean desconto) {
        if (total == null || total.scale() != 2
                || total.signum() < 0 || total.compareTo(LIMITE) > 0) {
            throw new IllegalArgumentException("Estado invalido");
        }
        if (preco == null || quantidade == null)
            throw new IllegalArgumentException("Entrada ausente");
        if (!preco.matches("[0-9]{1,4}[.][0-9]{2}")
                || !quantidade.matches("[0-9]{1,4}"))
            throw new IllegalArgumentException("Formato invalido");

        BigDecimal p = new BigDecimal(preco);
        int q = Integer.parseInt(quantidade);
        if (p.signum() < 0 || p.compareTo(new BigDecimal("9999.99")) > 0
                || q < 1 || q > 1000)
            throw new IllegalArgumentException("Dominio invalido");

        BigDecimal subtotal = p.multiply(BigDecimal.valueOf(q));
        BigDecimal liquido = subtotal.multiply(desconto ? FATOR : BigDecimal.ONE)
                .setScale(2, RoundingMode.HALF_UP);
        BigDecimal candidato = total.add(liquido);
        if (candidato.compareTo(LIMITE) > 0)
            throw new IllegalArgumentException("Limite total");
        return candidato;
    }

    public static void main(String[] args) {
        BigDecimal total = ZERO;
        String[][] entradas = {
            {"0.05", "1"}, {"0.05", "1"}, {"0.05", "2"},
            {"0.001", "1"}, {"0.00", "0"}, {null, "1"}
        };
        for (String[] linha : entradas) {
            try {
                total = acrescentar(total, linha[0], linha[1], true);
                System.out.println("Aceito: " + total.toPlainString());
            } catch (IllegalArgumentException e) {
                System.out.println(e.getMessage() + ": " + total.toPlainString());
            }
        }
    }
}
```

Saída esperada, em seis linhas: Aceito: 0.05; Aceito: 0.10; Aceito: 0.19; Formato invalido: 0.19; Dominio invalido: 0.19; Entrada ausente: 0.19. toPlainString apresenta decimal sem notação científica; a localização pt-BR será aplicada no projeto F, sem conversão a double.

Testes independentes adicionais (total anterior indicado): 9999990.00 + linha 9.99 sem desconto aceita 9999999.99; nova linha 0.01 rejeitada. Preço 0000.00, quantidade 0001 aceita zero; preço 10000.00 falha no formato; quantidade 1001 falha no domínio; NaN e Infinity falham no formato. Preço com vírgula ou três casas deve ser rejeitado, não silenciosamente corrigido. A aplicação de interface poderia apresentar categorias de erro distintas sem expor detalhes internos.

## 7. Atividades de aplicação

### D1. Percentual
Calcule aumento de 10% de 1800 e o novo salário. Pista: distinguir acréscimo e fator.
Solução: 180 e 1980. O exercício acadêmico só aplica a regra abaixo de 2500.

### D2. Escala e precisão
Compare 0.050 e 0.05. Pista: inteiro não escalado.
Solução: 50 com escala 3 e precisão 2; 5 com escala 2 e precisão 1; compareTo retorna 0, equals é falso.

### D3. Construção
Qual construção preserva exatamente a entrada textual 0.10? Pista: não passar por double.
Solução: new BigDecimal("0.10"), escala 2.

### D4. Empates
Arredonde 2,345 e -2,345 com HALF_UP e HALF_EVEN. Pista: paridade da casa dos centavos.
Solução: HALF_UP 2,35 e -2,35; HALF_EVEN 2,34 e -2,34.

### D5. Truncamento
Compare DOWN e HALF_UP para -3,129. Pista: DOWN aproxima de zero.
Solução: -3,12 e -3,13.

### D6. Divisão
Como obter 2/3 com duas casas? Pista: explicitar modo.
Solução: new BigDecimal("2").divide(new BigDecimal("3"), 2, RoundingMode.HALF_UP), resultado 0.67.

### D7. Centavos
Calcule o líquido de 15 centavos com 10% de desconto pelo oráculo inteiro. Pista: (90×15+50)/100.
Solução: quociente 14 centavos; líquido exato 13,5 centavos.

### D8. Ordem do arredondamento
Compare três linhas independentes de 0,05 e uma linha de quantidade 3, todas descontadas. Pista: arredondar por linha.
Solução: 0,15 contra 0,14 (0,135 arredondado).

### D9. Domínio e formato
Classifique 01.00 com quantidade 0002; 1,00 com quantidade 1; 1.00 com quantidade 0; 1.000 com quantidade 1.
Pista: sintaxe antes do domínio.
Solução: aceita 2,00 sem desconto; formato inválido; domínio inválido; formato inválido.

### D10. Limite
Total 9999999,98, nova linha 0,01 sem desconto. E mais outra igual?
Pista: conferir candidato antes de atualizar.
Solução: primeira aceita 9999999,99; segunda rejeita e preserva esse total.

### D11. Overflow intermediário
Em centavos, explique por que int pode falhar ao calcular 90×999999000. Pista: compare com máximo de int.
Solução: 89999910000 excede 2147483647; usar largura comprovadamente suficiente, como long neste domínio, ou BigDecimal.

### D12. Estado e imutabilidade
BigDecimal total = new BigDecimal("5.00"); total.add(new BigDecimal("1.00")); qual total?
Pista: add retorna novo objeto.
Solução: 5.00; atribuir o retorno somente após validar o candidato.

### D13. Testes discriminantes
Proponha testes de ausência, sintaxe inválida, domínio inválido, empate e limite total. Pista: não usar o mesmo caso para todas as categorias.
Solução possível: null, "0.001", quantidade "0", preço "0.05" com desconto, e total máximo seguido de linha 0.01. Conferir categoria e estado anterior/posterior.

## 8. Síntese e continuidade

Representação exata não elimina decisões sobre arredondamento. Escala, precisão, formato, faixa e domínio são conceitos distintos. M01 explicita a unidade, os limites e o momento do arredondamento. E tratará da persistência conceitual e integridade dos dados, sem pressupor banco executável.

## Registro editorial

Reconsultadas aulas203,204,307 e planejamento; apostilas originais não reabertas. Referências técnicas para conferência: [BigDecimal Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/math/BigDecimal.html), [RoundingMode Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/math/RoundingMode.html). Conferência matemática em JavaScript com BigInt: 200200 casos (preços 0–1000 centavos, quantidades 1–100, taxas 0 e 10), comparando fórmula de arredondamento e decomposição quociente/resto. Não é execução Java nem teste integral do contrato. Código e CI pendentes de validação; manifestos, runtime e banco transversal preservados.
