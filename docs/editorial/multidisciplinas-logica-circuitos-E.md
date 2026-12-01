# Da lógica aos bits e circuitos — E. Seleção de resultados e ULA combinacional

**Estado:** unidade editorial complementar, fora do manifesto distribuído.
**Bases:** aulas104,105,108 e unidades B,C,D. Etapa 4 do percurso. Estudo escrito suficiente; sem montagem física.

## Objetivos

- Interpretar um multiplexador 2:1 como função combinacional.
- Compor multiplexador 4:1 e replicar seleção em palavras de quatro bits.
- Integrar operações lógicas e somador segundo o contrato L01.
- Distinguir seleção de dados, controle de fluxo e armazenamento.
- Conferir saídas R e C para todos os operandos e seletores válidos.

## 1. Recuperação: UC, ULA e seleção

104 distingue UC, ULA e registradores. 105 apresenta decodificação, execução e destino dos resultados; 108 delimita largura sem sinal. B compõe portas; C aplica funções a palavras; D constrói somadores. Multiplexadores e a ULA L01 são aprofundamentos autorais, não uma descrição da CPU do vídeo.

Uma ULA pode oferecer mais de uma operação. Precisamos escolher qual resultado será encaminhado à saída. No modelo combinacional, os candidatos são funções das entradas atuais; um seletor determina qual deles aparece na saída após estabilização. Isso não significa executar quatro instruções sucessivas, nem que toda ULA real calcule todos os candidatos simultaneamente.

## 2. Multiplexador de duas entradas

Um MUX 2:1 recebe dados X0 e X1, um seletor S e produz Y. Se S=0, Y=X0; se S=1, Y=X1. O seletor não é o dado escolhido.

Y = (NOT S AND X0) OR (S AND X1).

| S | X0 | X1 | Y |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 |

Lista de conexões:

| Porta | Entradas | Saída |
|---|---|---|
| NOT | S | N |
| AND | N,X0 | P |
| AND | S,X1 | Q |
| OR | P,Q | Y |

Quando S=0, N=1, P=X0 e Q=0. Quando S=1, N=0, P=0 e Q=X1. Nenhum dado é armazenado pela rede. A função é diferente de OR(X0,X1): para S=0, X0=0,X1=1, o MUX produz 0, enquanto OR produz 1.

## 3. Multiplexador de quatro entradas

Dois bits de seleção permitem quatro alternativas. Usaremos OP1 como bit mais significativo e OP0 como menos significativo. O número representado é 2*OP1+OP0.

```text
X0 ──► M0 entrada 0
X1 ──► M0 entrada 1    seletor OP0
M0 saída ──► P ──► M2 entrada 0

X2 ──► M1 entrada 0
X3 ──► M1 entrada 1    seletor OP0
M1 saída ──► Q ──► M2 entrada 1

M2 seletor OP1
M2 saída ──► Y
```

Cada M é um MUX 2:1. P=MUX(OP0,X0,X1), Q=MUX(OP0,X2,X3), Y=MUX(OP1,P,Q), onde o primeiro argumento é o seletor.

| OP1 | OP0 | P | Q | Y |
|---|---|---|---|---|
| 0 | 0 | X0 | X2 | X0 |
| 0 | 1 | X1 | X3 | X1 |
| 1 | 0 | X0 | X2 | X2 |
| 1 | 1 | X1 | X3 | X3 |

Por exemplo, dados X0=1,X1=0,X2=0,X3=1 e OP=10: P=1,Q=0,Y=0. Se trocar OP1 por OP0 na composição, códigos 01 e 10 trocam de significado. Testar somente dados iguais não revela essa falha.

## 4. Seleção de palavras

Um MUX de um bit seleciona um bit. Para escolher entre quatro palavras de quatro bits, replicamos a rede 4:1 em cada posição, compartilhando OP1 e OP0. Cada réplica recebe os bits de mesma posição dos quatro candidatos. São 12 blocos MUX 2:1 neste desenho, sem contar as portas internas. Não se trata de um único fio que transporta quatro valores simultaneamente: a palavra possui quatro sinais lógicos.

Exemplo: X0=0010, X1=1110, X2=1100, X3=0000. Com OP=10, o resultado é 1100. Todos os bits usam a mesma seleção; não escolher um operador diferente para cada posição.

O fan-out dos seletores é uma abstração ideal. Não calculamos carga, energia ou atraso. A rede não guarda o seletor nem os resultados anteriores; para isso seriam necessários mecanismos de estado externos ao modelo.

## 5. Contrato L01 e composição da ULA

A e B são palavras de quatro bits sem sinal, 0–15. OP tem dois bits. R é palavra de quatro bits; C é saída de um bit.

| OP | Candidato para R | C |
|---|---|---|
| 00 | A AND B, bit a bit | 0 |
| 01 | A OR B, bit a bit | 0 |
| 10 | A XOR B, bit a bit | 0 |
| 11 | soma de quatro bits (D) | carry final do somador |

NOT foi estudado, mas não é operação selecionável em L01. Para ADD, A+B=R+16*C. Para as operações lógicas, C=0 por convenção, ainda que o somador candidato produza carry 1. C não é indicador universal de overflow com sinal.

```text
A,B ──► AND4 ──► X0 ──► MUX4 entrada 0
A,B ──► OR4  ──► X1 ──► MUX4 entrada 1
A,B ──► XOR4 ──► X2 ──► MUX4 entrada 2
A,B ──► ADD4 ──► X3 ──► MUX4 entrada 3
OP1,OP0 ───────────────► MUX4 seletores
MUX4 saída ────────────► R

ADD4 carry ──► Cadd
OP1,OP0 ──► AND ──► E
E,Cadd ───► AND ──► C
```

A,B são sinais de entrada compartilhados, X0–X3 palavras distintas, E sinal de habilitação do carry. ADD4 usa os quatro estágios de D com Cin inicial zero. MUX4 é o conjunto de quatro redes 4:1 do capítulo anterior. C=(OP1 AND OP0) AND Cadd. O contrato rejeita entradas externas fora da largura no modelo de software ou exercício escrito; uma porta física não interpreta texto de usuário.

## 6. Rastreamento e fronteiras

Para A=1010 (10) e B=0110 (6), os candidatos são fixos: X0=0010, X1=1110, X2=1100, X3=0000, Cadd=1. A seleção produz:

| OP | R | Decimal R | C |
|---|---|---:|---|
| 00 | 0010 | 2 | 0 |
| 01 | 1110 | 14 | 0 |
| 10 | 1100 | 12 | 0 |
| 11 | 0000 | 0 | 1 |

Para OP=11, o resultado completo é 16; para OP=01, R=14 e C=0, mesmo que Cadd continue 1. Se ligar C diretamente a Cadd, as operações lógicas violam L01. Para A=1000,B=0101,OP=11, R=1101 e C=0, retomando 8+5 de 104.

A escolha do MUX é seleção de dados, não desvio de execução. Em um processador, a UC pode gerar sinais de seleção ao interpretar uma instrução, mas OP de L01 não é opcode de ISA real. A ULA não busca instruções, não modifica o contador de programa e não grava um registrador sozinha. A expressão de alto nível se/senao também não se traduz necessariamente em um MUX; compilador, ISA e microarquitetura influenciam a implementação. O modelo apenas define uma função combinacional.

A verificação de referência enumera A e B de 0 a 15 e OP de 0 a 3, totalizando 1024 entradas distintas. Para ADD, o oráculo usa resto e quociente inteiro da soma por 16; para AND, OR e XOR usa a operação sobre palavras. Comparar R e C separadamente. Isso verifica a função ideal, não temporização, glitches ou hardware físico.

## 7. Atividades de aplicação

### E1. Seleção
Para S=0,X0=1,X1=0, determine Y.
Pista: selecionar X0.
Solução: 1.

### E2. Contraexemplo
MUX equivale a OR de X0 e X1?
Pista: S=0,X0=0,X1=1.
Solução: não; MUX produz 0 e OR produz 1.

### E3. Rede
Para S=1,X0=1,X1=0, calcule N,P,Q,Y da lista do capítulo 2.
Pista: N=NOT S.
Solução: 0,0,0,0.

### E4. Seletores
Quantos códigos distintos existem com dois bits?
Pista: 2^2.
Solução: quatro, 00,01,10,11.

### E5. Composição
Dados X0=0,X1=1,X2=1,X3=0 e OP=01, encontre P,Q,Y.
Pista: OP0=1,OP1=0.
Solução: P=1,Q=0,Y=1.

### E6. Ordem de seleção
Com X0=0,X1=1,X2=0,X3=0, compare OP=01 e OP=10.
Pista: os índices 1 e 2 são diferentes.
Solução: 1 e 0; o caso detecta troca de seletor.

### E7. Palavras
Selecione X2=1011 entre quatro palavras. Qual OP?
Pista: índice binário 2.
Solução: OP=10 e R=1011.

### E8. Replicação
Quantos MUX 2:1 são usados no seletor de quatro palavras de quatro bits do modelo?
Pista: três por posição.
Solução: 12 blocos.

### E9. L01 lógico
A=1101,B=0110,OP=00. Determine R,C.
Pista: AND por posição.
Solução: R=0100,C=0.

### E10. L01 soma
A=1101,B=0110,OP=11. Determine R,C e soma completa.
Pista: 13+6=19.
Solução: R=0011,C=1, soma 19.

### E11. Carry indevido
Para A=B=1111 e OP=10, qual R,C? Por que não usar Cadd diretamente?
Pista: XOR de palavras iguais e soma candidata 30.
Solução: R=0000,C=0; Cadd=1 não pertence à operação XOR.

### E12. Controle
OP=11 significa que uma instrução real de soma foi buscada da memória?
Pista: contrato didático versus ISA.
Solução: não; é apenas seleção de uma função no circuito L01.

### E13. Estado
Se A,B,OP voltarem aos mesmos valores, qual resultado estável terá o modelo?
Pista: rede combinacional.
Solução: o mesmo R,C, independentemente da ordem anterior das entradas.

### E14. Cobertura
Quantas combinações válidas L01 possui? Quantas comparações se verificar R e C separadamente em todas?
Pista: 16×16×4.
Solução: 1024 combinações e 2048 comparações de saída.

## 8. Síntese e continuidade

MUX seleciona dados segundo sinais de controle. A composição de três MUX 2:1 implementa quatro alternativas, e a replicação por posição permite selecionar palavras. L01 integra AND, OR, XOR, ADD e carry condicionado ao seletor, sem estado próprio. F reunirá contrato, rede, rastreamento e relatório de testes em um projeto escrito ou Java opcional após 307.

## Registro editorial

Reconsultados capítulos pertinentes de [104](../../modules/aula104.json), [105](../../modules/aula105.json), [108](../../modules/aula108.json) e planejamento. B,C,D são dependências internas. Apostilas originais não reabertas. Diagramas, listas e exercícios autorais. Conferência matemática em JavaScript: 2120 comparações, oito entradas MUX 2:1, 64 entradas MUX 4:1 de um bit, 2048 comparações de R e C em todas as 1024 combinações L01. Rede usa portas e ripple-carry; referência usa seleção direta e soma por resto/quociente. Não é simulação eletrônica, teste de temporização ou execução Java. CI pendente; manifesto, runtime e banco transversal preservados.
