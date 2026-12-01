# Da lógica aos bits e circuitos — A. Das condições às tabelas-verdade

**Estado:** unidade editorial complementar, fora do manifesto distribuído.
**Bases:** aulas202 e 204. **Áreas:** Lógica de Programação e fundamentos de Arquitetura de Computadores. Etapa 3 do percurso; nenhuma Multidisciplina anterior exigida.

## Objetivos

- Distinguir proposições, expressões abertas, perguntas e comandos.
- Avaliar negação, conjunção, disjunção inclusiva e exclusiva.
- Construir tabelas-verdade completas com até três variáveis.
- Demonstrar equivalências e encontrar contraexemplos.
- Separar o valor de uma condição do fluxo de execução que a utiliza.

## 1. Recuperação: condições em Portugol

202 apresenta os tipos básicos, incluindo logico, cujos valores são verdadeiro e falso. 204 apresenta comparação, seleção simples, composta e encadeada. A Library acrescenta a combinação de condições por e, ou e nao como aprofundamento. A passagem à lógica proposicional formal desta unidade é complemento autoral, não conteúdo atribuído às apostilas.

Se idade vale 18, a comparação idade >= 18 produz verdadeiro. A expressão não altera idade. A atribuição idade = 18, em contrapartida, altera o valor armazenado. O comando se avalia a condição para decidir se executa seu bloco.

```portugol
programa
{
    funcao inicio()
    {
        inteiro idade = 18
        logico permitido = idade >= 18
        se (permitido)
        {
            escreva("Entrada liberada")
        }
        senao
        {
            escreva("Entrada negada")
        }
    }
}
```

Rastreamento escrito: idade recebe 18; permitido recebe verdadeiro; apenas o primeiro bloco executa. O valor lógico é o resultado da expressão; a seleção é a decisão sobre o fluxo. Não é necessário executar Portugol para resolver as atividades.

## 2. Proposições, variáveis e codificação

Uma proposição, no recorte clássico desta unidade, é uma afirmação à qual se pode atribuir verdadeiro ou falso. "Dois mais dois são quatro" é verdadeira; "dez é menor que três" é falsa. Não é necessário que uma afirmação seja verdadeira para ser proposição.

"Qual sua idade?" é pergunta; "leia a idade" é comando. A expressão x > 5, sem valor de x nem outra especificação, é aberta: não possui valor lógico determinado apenas pelo texto. Ao fixar x=8, a comparação é verdadeira; com x=2, falsa. Em um programa, a avaliação depende do estado atual.

Usaremos A, B e C como variáveis proposicionais: cada uma representa um valor lógico em determinada avaliação. V e F indicam verdadeiro e falso. Para estabelecer a futura ligação com bits, escolhemos a codificação V=1 e F=0. Isso não significa que a variável logico de Portugol ocupe fisicamente um bit, nem que todos os números não nulos sejam automaticamente verdadeiros na linguagem.

## 3. Operadores fundamentais

Negação (NOT, nao) inverte um valor. Conjunção (AND, e) exige ambos verdadeiros. Disjunção inclusiva (OR, ou) exige pelo menos um verdadeiro e admite ambos.

| A | NOT A |
|---|---|
| 0 | 1 |
| 1 | 0 |

| A | B | A AND B | A OR B |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

Exemplo de 204: nota >= 0 e nota <= 10. Para nota 10, as duas comparações são verdadeiras; para 11, somente a primeira é verdadeira e a conjunção é falsa. Isso é validação de intervalo, não classificação de aprovação. A lista acadêmica de descontos no cinema usa idade menor que 12 ou idade a partir de 60: para 12 e 59 a condição é falsa; para 11 e 60 é verdadeira, supondo idades admissíveis. As regras originais permanecem intactas.

Nas comparações de idade, algumas combinações das subcondições são impossíveis (não se pode ter simultaneamente idade menor que 12 e maior ou igual a 60). A tabela abstrata de OR continua tendo quatro linhas; a aplicação concreta pode restringir as combinações alcançáveis.

## 4. XOR: ou exclusivo

XOR de dois operandos produz verdadeiro exatamente quando eles são diferentes. Não confundir com OR inclusivo. Nesta unidade XOR é notação matemática, não palavra reservada de Portugol.

| A | B | A OR B | A XOR B |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 |

Exemplo fictício: uma atividade exige escolher exatamente uma de duas modalidades. Se nenhuma ou ambas foram escolhidas, o requisito não é atendido. Em Portugol, uma maneira de expressar a condição usando operadores conhecidos é (a ou b) e nao (a e b), onde a e b são variáveis logicas. Essa é uma expressão, não um programa completo.

A fórmula funciona porque OR exige pelo menos uma escolha e NOT(AND) exclui ambas. A tabela confirma cada caso. Para três operandos, XOR encadeado indica paridade ímpar, não necessariamente exatamente um verdadeiro; nesta unidade não usaremos XOR de três operandos para representar escolha exclusiva.

## 5. Construção de tabelas-verdade

Uma variável produz 2 combinações; duas produzem 4; três produzem 8. Em geral, n variáveis booleanas independentes permitem 2^n atribuições. Repetir a mesma variável em uma expressão não cria nova variável. Para evitar omissões, use ordem binária crescente: a última coluna muda em cada linha, a penúltima a cada duas, a primeira a cada quatro.

Cenário fictício: acesso a oficina autorizado quando a pessoa está inscrita e há vaga, ou quando possui convite. O convite é uma alternativa suficiente neste contrato, mesmo sem inscrição ou vaga; não é uma regra de segurança real.

A = inscrito; B = vaga; C = convite. P = A AND B. Autorizado = P OR C.

| A | B | C | P = A AND B | Autorizado |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

Método: listar entradas; criar coluna intermediária para cada subexpressão; aplicar a tabela do operador a cada linha; comparar com a regra verbal. Para A=0,B=0,C=1, P é falso mas o convite autoriza. Se alguém escrever A AND (B OR C), essa linha passará a produzir falso. Uma única atribuição divergente é contraexemplo de equivalência.

Em pseudocódigo booleano ou no contexto de variáveis logicas já declaradas em Portugol, o cálculo pode ser escrito como autorizado = (inscrito e vaga) ou convite. Não confunda atribuição do resultado com comparação de igualdade. Use parênteses explícitos, sem presumir precedência igual em todas as linguagens.

## 6. Equivalências e leis de De Morgan

Duas expressões são logicamente equivalentes quando produzem a mesma saída para toda atribuição de suas variáveis. Uma tabela completa permite demonstrar a equivalência de expressões finitas; testar apenas uma linha coincidente não basta.

As leis de De Morgan transformam a negação de uma combinação em combinação de negações:
- NOT(A AND B) equivale a (NOT A) OR (NOT B).
- NOT(A OR B) equivale a (NOT A) AND (NOT B).

| A | B | NOT A | NOT B | NOT(A AND B) | (NOT A) OR (NOT B) | NOT(A OR B) | (NOT A) AND (NOT B) |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

As duas colunas de cada lei coincidem nas quatro linhas. Dupla negação NOT(NOT A) = A: se A=0, a primeira negação produz 1 e a segunda 0; se A=1, ocorre o inverso. Outras equivalências úteis: A AND B = B AND A; A OR B = B OR A; A AND (B OR C) = (A AND B) OR (A AND C). Nesta notação, = afirma igualdade de valores, não atribuição.

Uma condição de intervalo pode ser reformulada: nao (nota >= 0 e nota <= 10) equivale a (nota < 0 ou nota > 10) quando a nota é um número real matemático definido. A negação de "ambas as condições" significa que pelo menos uma falhou, não necessariamente as duas. Tipos e valores especiais de uma linguagem podem exigir cuidado adicional, por isso não generalizamos a transformação de comparações a entradas inválidas ou valores não numéricos.

A AND (B OR C) não equivale a (A AND B) OR C: a atribuição 001 já demonstra a diferença. Equivalências desta unidade tratam funções puras com valores definidos, sem leituras, mutações, exceções ou outras consequências da avaliação. Reformular expressões em um programa com efeitos pode alterar quais operações acontecem; não inferir comportamento de curto-circuito específico de Portugol sem testar.

## 7. Atividades de aplicação

### A1. Proposições
Classifique: "7 é maior que 3", "Digite um número", "Qual o resultado?", "x é menor que 2" com x não definido.
Pista: distinguir valor lógico determinado de expressão aberta.
Solução: proposição verdadeira; comando; pergunta; expressão aberta.

### A2. Valor lógico e tipo
Uma variável logico com valor verdadeiro equivale ao texto "verdadeiro"? E a codificação 1 significa que ela ocupa um bit na memória?
Pista: separar significado, tipo e representação.
Solução: não em ambos os casos; texto e valor lógico são tipos diferentes, e nossa codificação abstrata não determina armazenamento físico.

### A3. Comparações
Para idades 17,18,19, avalie idade >= 18.
Pista: igualdade pertence ao intervalo.
Solução: falso, verdadeiro, verdadeiro.

### A4. Negação
Construa a tabela de NOT(NOT A).
Pista: duas inversões consecutivas.
Solução: A=0 produz 0; A=1 produz 1. Equivale a A.

### A5. Operadores
Calcule AND, OR e XOR para A=1 e B=1. Explique.
Pista: XOR exclui o caso de ambos verdadeiros.
Solução: 1,1,0.

### A6. Escolhas
Escreva uma expressão com AND, OR e NOT que exija exatamente uma das duas escolhas.
Pista: pelo menos uma, mas não ambas.
Solução: (A OR B) AND NOT(A AND B). Saídas na ordem 00,01,10,11: 0,1,1,0.

### A7. Organização
Quantas linhas tem uma tabela de (A AND A) OR B? E de (A AND B) OR C?
Pista: conte variáveis distintas.
Solução: 4 e 8, respectivamente.

### A8. Oficina
Avalie autorização L=(A AND B) OR C quando A=1,B=0,C=0; depois C=1.
Pista: primeiro calcule A AND B.
Solução: 0 e 1; convite autoriza independentemente de A AND B.

### A9. Contraexemplo
Demonstre que A OR B não é equivalente a A XOR B.
Pista: experimente ambas verdadeiras.
Solução: A=B=1 produz 1 para OR e 0 para XOR; basta essa divergência.

### A10. De Morgan
Negue "inscrito e com vaga" sem negar a expressão inteira.
Pista: troque AND por OR e negue cada termo.
Solução: (NOT inscrito) OR (NOT vaga). Não exige que ambos falhem.

### A11. Tabela de três variáveis
Verifique por tabela A AND (B OR C) e (A AND B) OR (A AND C).
Pista: ordem 000 a 111, colunas intermediárias para cada OR ou AND.
Solução: ambas produzem 0,0,0,0,0,1,1,1. São equivalentes.

### A12. Fluxo e valor
Nota 8 satisfaz nota >= 7 e nota >= 5. No exemplo acadêmico de seleção encadeada, qual bloco executa? E se forem dois se independentes?
Pista: não confunda condições verdadeiras com blocos selecionados.
Solução: no encadeamento apenas aprovação; em dois se independentes, ambos os blocos executam se não houver mudanças de estado ou interrupções entre eles.

### A13. Regra e domínio
Uma aplicação de oficina muda a regra: convite só autoriza se houver vaga. Escreva nova expressão e encontre entrada que diferencie a regra anterior.
Pista: vaga deve ser necessária nos dois caminhos.
Solução: B AND (A OR C). Para A=0,B=0,C=1, a regra antiga aceita e a nova rejeita. O teste distingue contratos, não prova que uma regra seja universalmente melhor.

## 8. Síntese e continuidade

Uma proposição tem valor lógico; uma expressão combina valores; uma seleção usa seu resultado para determinar fluxo. Tabelas completas permitem provar equivalência ou refutá-la por contraexemplo. A codificação 0/1 prepara a passagem a portas digitais. B trabalhará as funções AND, OR, NOT, XOR e suas composições como circuitos; C aplicará as mesmas funções a palavras de bits. Não são necessários conhecimentos de eletrônica ou programação além das bases.

## Registro editorial

Reconsultados capítulos pertinentes de 202 e 204 na Library; apostilas originais não reabertas. Referências acadêmicas: [Variáveis e entrada de dados](../../modules/aula202.json), [Estruturas de seleção](../../modules/aula204.json); planejamento [Da lógica aos bits e circuitos](multidisciplinas-logica-circuitos.md). Tabelas, cenário e exercícios de aprofundamento autorais. Conferência matemática em JavaScript: 62 verificações agrupadas, incluindo todas as atribuições das funções de dois operandos, leis de De Morgan, expressão XOR equivalente, comutatividade, cenário de oficina, distributividade e identidades de uma variável. Não é execução de Portugol ou simulação eletrônica. CI pendente. Manifestos e banco transversal preservados.
