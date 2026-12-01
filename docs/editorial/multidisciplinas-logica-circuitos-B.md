# Da lógica aos bits e circuitos — B. Das expressões às portas digitais

**Estado:** unidade editorial complementar, fora do manifesto distribuído.
**Bases:** aulas104,107,204 e unidade A. Etapa 4 do percurso. Nenhuma montagem física obrigatória.

## Objetivos

- Relacionar funções booleanas e portas digitais.
- Interpretar entradas, saídas, inversão e conexões.
- Converter expressões em redes combinacionais e vice-versa.
- Construir NOT, AND, OR e XOR exclusivamente com NAND.
- Conferir circuitos por tabelas completas, distinguindo modelo lógico de implementação física.

## 1. Recuperação: da ULA aos sinais

104 identifica a ULA como responsável por operações aritméticas e lógicas, distinguindo-a da UC, dos registradores e da memória. 107 apresenta bits e distingue sinal físico, representação lógica e interpretação. 204 recupera condições compostas. A unidade A estabelece as tabelas booleanas. As portas e os circuitos seguintes são aprofundamento autoral; não correspondem a uma descrição integral de uma CPU.

O circuito digital utiliza sinais físicos para representar valores lógicos. Faixas de tensão, por exemplo, podem representar 0 e 1, mas os limites dependem da tecnologia. Zero não significa necessariamente ausência de eletricidade. Uma porta lógica recebe sinais e produz uma saída segundo uma função. O nosso modelo ideal considera valores definidos e estáveis; não descreve transistores, ruído, atrasos ou alimentação elétrica.

## 2. Portas fundamentais

As caixas rotuladas abaixo representam funções, não símbolos normativos nem pinagem de componentes. Entradas à esquerda, saída à direita; setas indicam dependência lógica.

```text
         ┌─────┐
A ─────► │     │
         │ AND ├──► Y
B ─────► │     │
         └─────┘

         ┌─────┐
A ─────► │     │
         │ OR  ├──► Y
B ─────► │     │
         └─────┘

A ───── [NOT] ── Y

         ┌─────┐
A ─────► │     │
         │ XOR ├──► Y
B ─────► │     │
         └─────┘
```

Cada par de linhas que termina numa caixa representa duas entradas distintas, não um curto-circuito entre elas. Nos diagramas seguintes, a notação funcional explicita a identidade de cada entrada. NOT possui uma entrada; AND, OR e XOR são aqui portas de duas entradas.

| A | B | AND | OR | XOR |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

NOT(0)=1; NOT(1)=0. O mesmo significado lógico vale para o operador matemático e a porta ideal, embora a realização física e a avaliação de um programa sejam processos diferentes.

## 3. NAND e NOR

NAND significa NOT AND; NOR significa NOT OR. A negação incide sobre a saída da função inteira, não apenas sobre uma entrada.

| A | B | NAND | NOR |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

NAND é falsa somente quando ambas são verdadeiras; NOR é verdadeira somente quando ambas são falsas. Em símbolos gráficos convencionais de formato distintivo, uma pequena circunferência na saída indica inversão: AND com inversão representa NAND, OR com inversão representa NOR. Há outras convenções gráficas; aqui usamos caixas nomeadas para não depender de reconhecer símbolos.

Não confundir NAND(A,B) com AND(NOT A,NOT B): pela lei de De Morgan, a primeira equivale a OR(NOT A,NOT B); a segunda equivale a NOR(A,B).

## 4. Compor funções e ler conexões

Retomamos a autorização fictícia da unidade A: Y=OR(AND(A,B),C). Cada porta tem sua saída identificada; P é resultado intermediário.

```text
A ─────► G1 entrada 1
B ─────► G1 entrada 2
G1 = AND(A,B) ──► P

P ─────► G2 entrada 1
C ─────► G2 entrada 2
G2 = OR(P,C) ───► Y
```

Lista de conexões equivalente:

| Porta | Tipo | Entrada 1 | Entrada 2 | Saída |
|---|---|---|---|---|
| G1 | AND | A | B | P |
| G2 | OR | P | C | Y |

Para 101, G1 recebe 1 e 0, produz P=0; G2 recebe P=0 e C=1, produz Y=1. A tabela completa de A continua válida. A ordem de avaliação escrita segue dependências, não um relógio ou uma sequência de instruções. Entradas independentes podem mudar; a saída ideal descrita vale após estabilização.

Uma mesma saída pode alimentar várias entradas: isso é ramificação de sinal (fan-out). Na representação lógica não há limite numérico de cargas; em hardware real, há restrições elétricas e temporais. Ramificar uma saída não equivale a unir duas saídas. Em diagramas gráficos, uma junção deve ser marcada ou identificada por nome de sinal; cruzamento sem junção não representa ligação. Usaremos listas de conexões para evitar ambiguidade.

Circuitos combinacionais desta trilha são acíclicos: não há caminho de realimentação da saída a uma entrada anterior. Não guardam estado próprio; circuitos com memória ficarão para outra oportunidade.

## 5. Universalidade de NAND

Chamemos N(x,y)=NAND(x,y). A mesma entrada pode alimentar os dois pinos de entrada de uma porta no modelo lógico. Não estamos conectando duas saídas.

| Função | Rede de portas NAND |
|---|---|
| NOT A | N(A,A) |
| A AND B | P=N(A,B); Y=N(P,P) |
| A OR B | P=N(A,A); Q=N(B,B); Y=N(P,Q) |

NOT: N(A,A)=NOT(A AND A)=NOT A. AND: negar NAND novamente recupera AND. OR: N(NOT A,NOT B)=A OR B pela lei de De Morgan.

Como NOT, AND e OR permitem expressar qualquer função booleana finita (por exemplo, combinar com OR as conjunções que identificam cada linha verdadeira de uma tabela), NAND é funcionalmente completa. Para uma linha 101, a conjunção A AND NOT B AND C só é verdadeira nessa linha. Para uma função sempre falsa, A AND NOT A fornece zero; sua negação fornece um. Não é necessário memorizar uma biblioteca de circuitos nem demonstrar otimização mínima.

Exemplo de XOR usando quatro NAND:

| Porta | Entrada 1 | Entrada 2 | Saída |
|---|---|---|---|
| G1 | A | B | P |
| G2 | A | P | Q |
| G3 | B | P | T |
| G4 | Q | T | Y |

Todas são NAND. P alimenta G2 e G3; A e B também se ramificam. A tabela permite conferir a composição:

| A | B | P | Q | T | Y |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 | 0 |

O resultado coincide com XOR. A porta NOR também é funcionalmente completa: NOT A=NOR(A,A), OR=NOT(NOR(A,B)), AND=NOR(NOT A,NOT B). Isso não implica que toda implementação física deva usar exclusivamente uma família de portas. Custo, energia, atraso e tecnologia influenciam decisões reais.

## 6. Da rede à expressão e da expressão à rede

Se G1=NOT B, G2=AND(A,G1), G3=OR(G2,C), então Y=(A AND NOT B) OR C. Leia primeiro os sinais de entrada, depois substitua nomes intermediários até obter a expressão. No sentido inverso, separe subexpressões: NOT B, AND com A, OR com C. Não troque agrupamento por conveniência.

A autorização de A pode ser implementada somente com NAND: P=N(A,B); Q=N(C,C); Y=N(P,Q). A dupla negação implícita em De Morgan devolve (A AND B) OR C.

| A | B | C | P | Q | Y |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 | 1 |

A equivalência descreve a saída estável para todas as entradas, não o mesmo atraso de propagação ou consumo. Um programa que avalia uma expressão booleana também não necessariamente executa uma porta por operador; compilação, instruções e circuitos são níveis distintos.

## 7. Atividades de aplicação

### B1. Abstração
Por que 0 lógico não significa necessariamente ausência de eletricidade?
Pista: representação depende da tecnologia.
Solução: é um estado abstrato, que pode ser codificado por uma faixa de sinais físicos.

### B2. Entrada e saída
Quantas entradas possuem NOT e AND no nosso modelo?
Pista: consulte as funções.
Solução: uma e duas, respectivamente.

### B3. Negação de saída
Calcule NAND e NOR para 00,01,10,11.
Pista: negue as saídas de AND e OR.
Solução: NAND 1,1,1,0; NOR 1,0,0,0.

### B4. Erro de identificação
NAND(A,B) equivale a AND(NOT A,NOT B)?
Pista: teste 01.
Solução: não; NAND=1 e a segunda=0. A segunda é NOR.

### B5. Conexões
G1=AND(A,B); G2=NOT(G1). Qual expressão e qual porta equivalente?
Pista: negar o resultado.
Solução: NOT(A AND B), NAND.

### B6. Rastrear circuito
Para A=1,B=1,C=0, encontre P e Y em Y=OR(AND(A,B),C).
Pista: G1 antes de G2.
Solução: P=1,Y=1.

### B7. Fan-out
P alimenta duas portas diferentes. Isso significa ligar duas saídas entre si?
Pista: uma origem, dois destinos.
Solução: não; uma saída se ramifica para duas entradas.

### B8. NAND como inversor
Construa NOT A apenas com NAND e confira 0 e 1.
Pista: repita a entrada.
Solução: NAND(A,A); saídas 1,0.

### B9. NAND como AND
Construa AND usando duas NAND.
Pista: inverter a primeira saída.
Solução: P=NAND(A,B); Y=NAND(P,P); saídas 0,0,0,1.

### B10. NAND como OR
Construa OR usando três NAND.
Pista: De Morgan.
Solução: P=NAND(A,A); Q=NAND(B,B); Y=NAND(P,Q); saídas 0,1,1,1.

### B11. XOR de quatro NAND
Rastreie P,Q,T,Y do capítulo 5 para A=0,B=1.
Pista: G1 alimenta G2 e G3.
Solução: P=1,Q=1,T=0,Y=1.

### B12. Expressão e rede
Converta Y=(NOT A AND B) OR C em lista de conexões.
Pista: nomeie cada resultado intermediário.
Solução: G1 NOT(A)→P; G2 AND(P,B)→Q; G3 OR(Q,C)→Y.

### B13. Equivalência de redes
Compare G1=OR(A,B), Y=AND(G1,C) com Y=OR(AND(A,B),C).
Pista: teste 001.
Solução: primeira 0, segunda 1; não equivalentes.

### B14. Limites
Dois circuitos com a mesma tabela-verdade têm necessariamente mesmo tempo de resposta e consumo?
Pista: função versus implementação.
Solução: não; tabela estável não descreve as propriedades físicas.

## 8. Síntese e continuidade

Portas são funções lógicas implementáveis fisicamente. Composição por sinais intermediários permite representar funções maiores; NAND e NOR são bases funcionalmente completas. A tabela-verdade é um instrumento de verificação do modelo combinacional. C aplicará funções a palavras inteiras de bits, independentemente de B; D retomará esta unidade para construir somadores. Nenhuma montagem ou simulação física foi exigida.

## Registro editorial

Reconsultados capítulos pertinentes de [104](../../modules/aula104.json), [107](../../modules/aula107.json), [204](../../modules/aula204.json) e registro de A; apostilas originais não reabertas. Diagramas rotulados, listas de conexões e exercícios autorais. Conferência em JavaScript: 48 comparações matemáticas para NAND/NOR, inversores, AND/OR, XOR de quatro NAND e autorização em duas redes, incluindo todas as entradas pertinentes. Não é simulação elétrica, teste de temporização ou execução de Portugol. CI pendente. Manifestos, runtime e banco transversal preservados.
