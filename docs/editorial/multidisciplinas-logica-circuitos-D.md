# Da lógica aos bits e circuitos — D. Da soma binária ao somador completo

**Estado:** unidade editorial complementar, fora do manifesto distribuído.
**Bases:** aulas104,107,108 e unidade B. Etapa 4 do percurso. Não exige unidade C, programação ou eletrônica prática.

## Objetivos

- Executar adição binária por colunas e interpretar o transporte.
- Construir meio somador e somador completo com portas lógicas.
- Rastrear a propagação do carry entre quatro posições.
- Distinguir resultado de largura fixa e soma matemática completa.
- Verificar o modelo por tabelas e comparação aritmética independente.

## 1. Recuperação: o percurso de uma soma

104 apresenta a jornada conceitual de 8+5, distinguindo UC, ULA, registradores, armazenamento de resultado e apresentação. 107 e 108 ensinam pesos posicionais, conversões e largura sem sinal. B apresenta portas combinacionais. A construção de somadores é aprofundamento autoral; o vídeo não estabelece que sua CPU possua exatamente a rede aqui desenhada.

A ULA pode calcular uma soma, mas buscar instruções, obter operandos e registrar o resultado são responsabilidades de outros recursos em cooperação. O circuito deste capítulo recebe apenas bits de operandos e produz bits de resultado. Não possui memória própria, clock, registradores, instruções ou acesso à tela.

## 2. Soma binária por colunas

Na base decimal, 9+1=10: escrevemos zero na coluna das unidades e transportamos um para a próxima coluna. Na base dois, a mesma ideia ocorre em 1+1=10₂. O transporte tem peso duas vezes maior que a posição atual. Chamaremos de carry de entrada (Cin) o bit vindo da posição anterior, e de carry de saída (Cout) o bit enviado à posição seguinte.

| Soma de bits | Escrita binária | Bit de soma | Transporte |
|---|---|---|---|
| 0+0 | 00 | 0 | 0 |
| 0+1 | 01 | 1 | 0 |
| 1+0 | 01 | 1 | 0 |
| 1+1 | 10 | 0 | 1 |
| 1+1+1 | 11 | 1 | 1 |

A última linha inclui um transporte recebido. Em cada posição, escrevemos o resto da divisão da soma local por dois e transportamos o quociente inteiro. Começar pela direita, no peso 1. Para somar 0011 e 0001, a posição 0 gera soma 0 e transporte 1; a posição 1 recebe 1, soma 1+0+1 e gera 0 com transporte 1; a posição 2 recebe 1, gera soma 1 e transporte 0; a posição 3 gera 0. Resultado 0100.

## 3. Meio somador

O meio somador (half adder, HA) recebe dois bits A e B, sem carry de entrada. Produz S=A XOR B e C=A AND B. A função XOR corresponde ao bit menos significativo da soma de dois bits; AND identifica o único caso que produz transporte.

| A | B | S | C | S+2C |
|---|---|---|---|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 2 |

Lista de conexões (duas portas em paralelo):

| Porta | Entrada 1 | Entrada 2 | Saída |
|---|---|---|---|
| XOR | A | B | S |
| AND | A | B | C |

Cada entrada alimenta ambas as portas, sem unir saídas. S e C são sinais distintos. A identidade A+B=S+2C expressa a soma matemática, não uma ligação entre fios. Para A=B=1, S=0 e C=1; ler C seguido de S fornece 10₂. Um meio somador não resolve sozinho uma posição que pode receber transporte.

## 4. Somador completo

O somador completo (full adder, FA) recebe A, B e Cin e produz S e Cout. Usaremos dois meios somadores e uma OR. Primeiro, P=A XOR B e G=A AND B. Depois, S=P XOR Cin e H=P AND Cin. Finalmente, Cout=G OR H.

```text
A   ──► HA1 entrada 1
B   ──► HA1 entrada 2
HA1 soma  ──► P ──► HA2 entrada 1
HA1 carry ──► G ──► OR entrada 1
Cin ──────────────► HA2 entrada 2
HA2 soma  ────────► S
HA2 carry ──► H ──► OR entrada 2
OR saída  ────────► Cout
```

Lista de conexões equivalente: HA1(A,B) produz P,G; HA2(P,Cin) produz S,H; OR(G,H) produz Cout. Todas as setas indicam dependência lógica; não uma sequência de instruções executadas por uma CPU.

| A | B | Cin | P | G | H | S | Cout |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |

Cout é 1 quando pelo menos dois dos três bits de entrada são 1. S é 1 quando a quantidade de bits 1 é ímpar. As duas saídas satisfazem A+B+Cin=S+2*Cout. Para demonstrar sem memorizar a tabela: A+B=P+2G; P+Cin=S+2H. Substituindo, A+B+Cin=S+2(G+H). G e H não podem ser ambos 1: G=1 implica A=B=1 e P=0, logo H=0. Portanto G+H=G OR H.

## 5. Quatro somadores encadeados

Escolhemos quatro bits sem sinal, pesos 1,2,4,8. Cada FA recebe os bits de mesma posição dos operandos e o carry proveniente da posição de menor peso. O primeiro recebe Cin=0. A saída do último carry corresponde ao peso 16. Usar quatro FA mantém o modelo uniforme, embora o primeiro pudesse ser um HA.

```text
c0=0 ─► FA0 ──c1──► FA1 ──c2──► FA2 ──c3──► FA3 ──► c4
        A0,B0       A1,B1       A2,B2       A3,B3
           │           │           │           │
           S0          S1          S2          S3
```

Os pares A_i,B_i indicam entradas de cada estágio. As saídas S_i são individuais, não ligações entre si. Ler o resultado R como S3 S2 S1 S0; C=c4. A direção do carry vai do menor para o maior peso, embora escrevamos o numeral com maior peso à esquerda.

Em cada estágio i, A_i+B_i+c_i=S_i+2*c_(i+1). Multiplique essa igualdade por 2^i e some as quatro: os termos de carry internos cancelam entre os dois lados, pois cada transporte tem o peso da próxima posição. Como c0=0, obtemos A+B=R+16*C. O encadeamento é conhecido como ripple-carry: a saída de transporte de um estágio influencia o seguinte. Em hardware real, isso pode introduzir atraso; há outras arquiteturas de somadores. O modelo não mede temporização nem afirma que quatro estágios exigem quatro ciclos de clock.

## 6. Rastreamento e fronteiras

Retomada de 8+5: A=1000, B=0101. A tabela segue a ordem de cálculo, da direita para a esquerda no numeral.

| Posição | Peso | A_i | B_i | Cin | S_i | Cout |
|---|---:|---|---|---|---|---|
| 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2 | 4 | 0 | 1 | 0 | 1 | 0 |
| 3 | 8 | 1 | 0 | 0 | 1 | 0 |

R=1101 (13), C=0. Este exemplo não gera transporte em nenhuma posição; não basta para testar um encadeamento. Para 15+1, A=1111 e B=0001:

| Posição | A_i | B_i | Cin | S_i | Cout |
|---|---|---|---|---|---|
| 0 | 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 0 | 1 | 0 | 1 |
| 2 | 1 | 0 | 1 | 0 | 1 |
| 3 | 1 | 0 | 1 | 0 | 1 |

R=0000, C=1; resultado completo 10000₂=16. O resultado de quatro bits é o resto da divisão por 16. Carry final indica que a soma de dois valores sem sinal excedeu 15 neste modelo. Não é indicador universal de overflow com sinal; outra interpretação de bits exige outras regras. Carry intermediário pode existir sem carry final, como 3+1=4. Para 15+15, R=1110 e C=1, resultado completo 11110₂=30, o máximo de dois operandos válidos. Não confundir carry com um quinto bit armazenado automaticamente em uma variável de quatro bits: o contrato precisa prever a saída adicional.

## 7. Atividades de aplicação

### D1. Soma local
Calcule 1+1 e 1+1+1 em binário, identificando S e C.
Pista: o transporte tem peso 2.
Solução: 10₂, S=0,C=1; 11₂, S=1,C=1.

### D2. Conversão
Escreva 8 e 5 em quatro bits sem sinal.
Pista: pesos 8,4,2,1.
Solução: 1000 e 0101.

### D3. Meio somador
Quais portas produzem S e C? Para 01, quais saídas?
Pista: XOR e AND.
Solução: S=XOR=1; C=AND=0.

### D4. Necessidade de Cin
Por que um HA não basta para calcular a posição 1 de 0011+0001?
Pista: posição 0 produz transporte.
Solução: a posição 1 precisa somar 1+0+1; HA de A e B ignoraria Cin e produziria soma incorreta.

### D5. Somador completo
Para A=1,B=0,Cin=1, calcule P,G,H,S,Cout.
Pista: dois meios somadores.
Solução: P=1,G=0,H=1,S=0,Cout=1.

### D6. Caso máximo local
Rastreie A=B=Cin=1.
Pista: G=1 implica P=0.
Solução: P=0,G=1,H=0,S=1,Cout=1; resultado local 3.

### D7. Identidade
Por que G e H não podem ambos ser 1?
Pista: G=1 exige A=B.
Solução: A=B=1 implica P=0, logo H=0. Isso permite OR dos dois carries.

### D8. Encadeamento
Qual entrada do FA2 recebe o carry de FA1?
Pista: a saída c2.
Solução: Cin do FA2 é c2; seus outros operandos são A2 e B2.

### D9. Transporte interno
Rastreie 0011+0001 por posição, da direita para a esquerda.
Pista: registrar S e Cout em cada linha.
Solução: pares (S,Cout)=(0,1),(0,1),(1,0),(0,0); R=0100,C=0.

### D10. Fronteira
Calcule 1111+0001, R e C.
Pista: todos os quatro estágios propagam ou geram transporte.
Solução: R=0000,C=1; soma completa 16.

### D11. Máximo
Calcule 1111+1111, R, C e soma decimal completa.
Pista: 30=16+14.
Solução: R=1110,C=1; 30.

### D12. Rastrear outro caso
Calcule 0111+0101, incluindo o carry após cada posição.
Pista: 7+5=12 é oráculo, não substitui rastreamento.
Solução: pares (S,Cout)=(0,1),(0,1),(1,1),(1,0); R=1100,C=0.

### D13. Teste discriminante
Por que testar apenas 8+5 não comprova que a ligação de carry funciona?
Pista: veja os transportes da tabela.
Solução: não há carry em 8+5; 3+1 e 15+1 distinguem falhas de propagação interna e final.

### D14. Camadas de abstração
O circuito encadeado guarda automaticamente 13 em R3 ou busca a instrução SOMAR?
Pista: circuito combinacional versus CPU.
Solução: não; produz saídas dependentes das entradas. Registradores, controle e ciclo de instrução são outros recursos.

## 8. Síntese e continuidade

O meio somador implementa dois bits com XOR e AND. O somador completo incorpora o carry recebido. Quatro estágios encadeados produzem R de quatro bits e C adicional, com A+B=R+16*C. A próxima unidade combinará esse circuito com as operações lógicas e multiplexadores para selecionar uma saída conforme L01. Não é necessário montar circuitos nem executar código para compreender ou verificar o modelo.

## Registro editorial

Reconsultados capítulos pertinentes de [104](../../modules/aula104.json), [107](../../modules/aula107.json), [108](../../modules/aula108.json) e planejamento; unidade B como dependência. Apostilas originais não reabertas. Exemplos, diagramas e exercícios autorais. Conferência matemática em JavaScript: 788 comparações, quatro identidades de meio somador, 16 verificações de soma e carry nas oito combinações do FA, 768 comparações de resto, quociente e recomposição para todos os 256 pares de operandos. Não é simulação eletrônica, teste de temporização, execução de Portugol ou Java. CI pendente; manifesto, runtime e banco transversal preservados.
