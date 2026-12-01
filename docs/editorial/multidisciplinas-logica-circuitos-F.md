# Da lógica aos bits e circuitos — F. Projeto integrador: ULA didática de quatro bits

**Estado:** complemento editorial fora do manifesto distribuído. Bases 104,105,108,204 e A–E; extensão Java opcional após 307. Etapa 4 para entrega escrita, 5 para código.

## Objetivos

- Especificar e representar a rede combinacional L01.
- Rastrear portas, transportes e seleção de palavras.
- Comparar a implementação com um oráculo independente.
- Distinguir circuito ideal, modelo de software e CPU real.

## 1. Problema e recuperação

104 e 105 apresentam ULA, UC, registradores e ciclo de instrução; 108 apresenta largura fixa sem sinal e 204 condições. A–E desenvolvem tabelas, portas, operações por posição, soma e seleção. A ULA deste projeto é uma extensão autoral, não reprodução da máquina do material acadêmico. Ela não busca instruções, não armazena resultados e não contém registradores. O aluno pode entregar tudo por escrito, sem simulador, instalação, eletrônica ou compilador.

## 2. Entrega 1: contrato e tabelas

A e B: quatro bits sem sinal (0–15); OP: dois bits (0–3). Saídas R: quatro bits, C: um bit. OP=00 AND, 01 OR, 10 XOR, 11 ADD. Nas operações lógicas C=0. Em ADD, A+B=R+16*C. NOT não é operação selecionável. O texto de entrada da extensão Java deve conter exatamente quatro algarismos ASCII 0/1 para cada operando e dois para OP; zeros iniciais obrigatórios quando necessários, sem espaços, sinal ou prefixo. Ausência e formato inválido rejeitados. Esta gramática é extensão de interface, não comportamento de portas físicas.

Pista: separar dados, seleção e saída. Solução de referência:

| OP | R para A=1010,B=0110 | C |
|---|---|---|
| 00 | 0010 | 0 |
| 01 | 1110 | 0 |
| 10 | 1100 | 0 |
| 11 | 0000 | 1 |

Critério: explicitar largura, significado de C e todas as operações.

## 3. Entrega 2: rede e rastreamento

Para cada posição i, a partir do peso 1, calcule G_i=A_i AND B_i, P_i=A_i XOR B_i, O_i=A_i OR B_i, S_i=P_i XOR c_i e c_(i+1)=G_i OR (P_i AND c_i). c0=0. Os candidatos por bit são G_i,O_i,P_i,S_i. A rede compartilha sinais intermediários, mas não une saídas.

Rastreie A=0111 (7), B=0101 (5).

| i | A_i | B_i | Cin | G | P | O | S | Cout |
|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 2 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 3 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |

Solução: AND=0101, OR=0111, XOR=0010, ADD=1100; carry final zero. Pista: transporte vem da posição anterior, não do seletor. Faça também 1111+0001 e 1000+0101; soluções R=0000,C=1 e R=1101,C=0 em ADD.

## 4. Entrega 3: selecionar e compor

MUX(s,x,y)=(NOT s AND x) OR (s AND y). Para cada i, L_i=MUX(OP0,G_i,O_i), H_i=MUX(OP0,P_i,S_i), R_i=MUX(OP1,L_i,H_i). C=OP1 AND OP0 AND c4.

```text
A_i,B_i,c_i ─► rede de portas ─► G_i,O_i,P_i,S_i
G_i,O_i ─► MUX L (OP0) ─► L_i
P_i,S_i ─► MUX H (OP0) ─► H_i
L_i,H_i ─► MUX final (OP1) ─► R_i
rede de soma ─► c_(i+1) ─► próximo estágio
c4,OP1,OP0 ─► AND ─► C
```

Os pares separados por vírgulas são entradas distintas. Repita quatro vezes a rede de seleção; a última saída de transporte alimenta somente a habilitação de C. Esta lista de conexões também serve como alternativa ao desenho. Pista: OP1 seleciona entre pares, OP0 dentro de cada par. Critério: não inverter seletores nem encaminhar carry para operações lógicas.

## 5. Extensão Java 8 opcional

O laço avalia quatro posições segundo dependências do modelo; não simula ciclos de clock. O retorno empacota R nos quatro bits inferiores e C no bit 4, escolha de software para transportar duas saídas. O cálculo utiliza operadores de C; a referência usa operações diretas sobre palavras e soma/resto/quociente. O vetor esperado tem quatro posições, indexadas por OP (0–3); para a leitura escrita basta usar a tabela do contrato. O método ler usa expressão regular [01]+ (uma ou mais ocorrências de 0 ou 1) e verifica comprimento antes de converter. Não existe entrada interativa obrigatória.

```java
public class UlaL01 {
    static int mux(int s, int x, int y) {
        return ((1 ^ s) & x) | (s & y);
    }
    static int calcular(int a, int b, int op) {
        if (a < 0 || a > 15 || b < 0 || b > 15 || op < 0 || op > 3)
            throw new IllegalArgumentException("Fora do dominio L01");
        int r = 0, c = 0;
        int lo = op & 1, hi = (op >> 1) & 1;
        for (int i = 0; i < 4; i++) {
            int x = (a >> i) & 1, y = (b >> i) & 1;
            int p = x ^ y, g = x & y;
            int soma = p ^ c;
            c = g | (p & c);
            int bit = mux(hi, mux(lo, g, x | y), mux(lo, p, soma));
            r |= bit << i;
        }
        return r | ((hi & lo & c) << 4);
    }
    static int ler(String texto, int largura) {
        if (texto == null || texto.length() != largura || !texto.matches("[01]+"))
            throw new IllegalArgumentException("Formato invalido");
        return Integer.parseInt(texto, 2);
    }
    static int calcularTexto(String a, String b, String op) {
        return calcular(ler(a, 4), ler(b, 4), ler(op, 2));
    }
    static String bits(int v, int largura) {
        return String.format("%" + largura + "s", Integer.toBinaryString(v)).replace(' ', '0');
    }
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError();
    }
    static void testar() {
        int n = 0;
        for (int a = 0; a < 16; a++)
            for (int b = 0; b < 16; b++)
                for (int op = 0; op < 4; op++) {
                    int[] esperado = {a & b, a | b, a ^ b, (a + b) % 16};
                    int carry = op == 3 ? (a + b) / 16 : 0;
                    int z = calcular(a, b, op);
                    conferir((z & 15) == esperado[op]);
                    conferir((z >> 4) == carry);
                    conferir(calcularTexto(bits(a, 4), bits(b, 4), bits(op, 2)) == z);
                    n++;
                }
        int[][] invalidos = {{-1,0,0},{16,0,0},{0,-1,0},{0,16,0},{0,0,-1},{0,0,4}};
        for (int[] caso : invalidos) {
            boolean rejeitou = false;
            try { calcular(caso[0], caso[1], caso[2]); }
            catch (IllegalArgumentException e) { rejeitou = true; }
            conferir(rejeitou);
        }
        String[][] textos = {{null,"0000","00"},{"","0000","00"},{"000","0000","00"},{"00000","0000","00"},{"0012","0000","00"},{" 001","0000","00"},{"０００１","0000","00"},{"0000",null,"00"},{"0000","0000",null},{"0000","0000","0"},{"0000","0000","02"},{"0000","0000","000"}};
        for (String[] caso : textos) {
            boolean rejeitou = false;
            try { calcularTexto(caso[0], caso[1], caso[2]); }
            catch (IllegalArgumentException e) { rejeitou = true; }
            conferir(rejeitou);
        }
        System.out.println(n + " combinacoes validas; 18 rejeicoes aprovadas");
    }
    public static void main(String[] args) {
        testar();
        int z = calcularTexto("1010", "0110", "11");
        System.out.println("R=" + bits(z & 15, 4) + " C=" + (z >> 4));
    }
}
```

Salvar em UlaL01.java. Com JDK 8: javac -encoding UTF-8 UlaL01.java; java UlaL01. Em JDK moderno pode usar javac --release 8 -encoding UTF-8 UlaL01.java. bits usa preenchimento de espaços e substituição por zeros para valores válidos; não trunca e não é validador. conferir usa AssertionError explícito. A forma abreviada r |= expressão equivale a r = r | expressão neste contexto. O operador ?: escolhe um valor conforme condição; não é obrigatório dominá-lo para a entrega escrita.

## 6. Entrega 4: relatório de testes

| A | B | OP | R | C | Motivo |
|---|---|---|---|---|---|
| 0000 | 0000 | 11 | 0000 | 0 | zero |
| 1111 | 0001 | 11 | 0000 | 1 | propagação completa |
| 1111 | 1111 | 11 | 1110 | 1 | máximo |
| 0011 | 0001 | 11 | 0100 | 0 | carry interno |
| 1000 | 0101 | 11 | 1101 | 0 | sem carry |
| 1010 | 0110 | 00 | 0010 | 0 | AND |
| 1010 | 0110 | 01 | 1110 | 0 | OR |
| 1010 | 0110 | 10 | 1100 | 0 | XOR |
| 1010 | 0110 | 11 | 0000 | 1 | ADD |
| 1111 | 1111 | 10 | 0000 | 0 | carry mascarado |
| 1010 | 0100 | 01 | 1110 | 0 | ativação por máscara |

Testar também valores inteiros -1 e 16 em cada operando, -1 e 4 em OP. Para texto, testar nulo, vazio, larguras incorretas, símbolos não binários, espaço e algarismos não ASCII. O código cobre seis rejeições de domínio e doze de formato. Rejeição significa exceção prevista sem retorno de resultado, não estado anterior preservado: L01 não tem estado interno.

Para cobertura completa, enumerar 16×16×4=1024 casos. Oráculo: AND, OR e XOR sobre palavras; ADD usa R=(A+B) mod 16, C=quociente inteiro por 16; operações lógicas C=0. Comparar cada saída, testar percurso textual válido e registrar discrepâncias. Na entrega escrita, fornecer regra de enumeração, tabela de casos discriminantes e justificativa de equivalência (identidade do somador e seleção por MUX), sem exigir escrever 1024 linhas à mão.

## 7. Avaliação e reflexão

Critérios: contrato explícito, rede com conexões inequívocas, rastreamento correto, C condicionado, comparação independente e limites reconhecidos. Perguntas finais: por que XOR não substitui ADD? Por que OP não é instrução? Por que um laço Java não mede latência física? Soluções: XOR ignora transporte; OP seleciona uma função e não define busca/decodificação/destino; execução do software não reproduz propagação elétrica. O projeto não exige memória, interface Swing, montagem ou FPGA.

## 8. Síntese e continuidade

A proposição virou função; a função virou porta; a composição realiza soma e seleção; a verificação demonstra a correspondência do modelo ao contrato. O projeto encerra a produção A–F, não a integração técnica no aplicativo. Próxima etapa: auditoria editorial integral.

## Registro editorial

Bases acadêmicas 104,105,108,204 recuperadas nas unidades anteriores e planejamento reconsultado nesta rodada; apostilas originais não reabertas. Código compilado em OpenJDK 21.0.12.1 com javac --release 8 -encoding UTF-8; três avisos de obsolescência, sem erros; javap major version 52. Execução: "1024 combinacoes validas; 18 rejeicoes aprovadas" e "R=0000 C=1". 3072 comparações válidas (R,C e percurso textual) e 18 rejeições, total 3090 verificações. Não execução em JVM 8, NetBeans, Portugol, circuito físico ou teste de temporização. CI pendente. Manifestos, runtime e banco transversal preservados.
