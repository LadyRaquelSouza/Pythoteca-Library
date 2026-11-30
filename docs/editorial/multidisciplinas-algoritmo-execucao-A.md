# Do algoritmo ao programa em execução — A. Um problema, diferentes representações

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas101 (operações fundamentais), 201 (algoritmo e ordem), 202 (variáveis e tipos), 203 (entrada, processamento e saída), 204 (seleção e operadores). O cálculo 8 + 5 recupera a referência audiovisual registrada nas aulas104/105, sem exigir seus conhecimentos específicos nesta unidade.
**Áreas:** Lógica de Programação e Arquitetura de Computadores. Não exige Java, outras Multidisciplinas ou execução.

## Problema condutor

Dois valores inteiros entram no programa; o resultado deve indicar a soma e uma classificação. Como garantir que uma descrição em português, um pseudocódigo e um programa em Portugol resolvem o mesmo problema? E o que podemos concluir sobre a execução física a partir de seus resultados?

## Objetivos

- Especificar entrada, domínio, saída e comportamento de rejeição.
- Distinguir problema, algoritmo, código-fonte, estado e saída.
- Rastrear atribuições e caminhos alternativos, inclusive valores não utilizados.
- Comparar algoritmos diferentes por comportamento observável sob um contrato.
- Construir testes de fronteira e contraexemplos de equivalência.
- Relacionar operações lógicas a recursos computacionais sem mapear variáveis a endereços físicos.

## 1. O contrato antes da linguagem

As aulas201–204 ensinam sequência, variáveis, entrada, soma e decisões. A aula101 distingue entrada, processamento, armazenamento e saída. Vamos integrar esses fundamentos em um contrato verificável.

Receber dois valores a e b já interpretados como inteiros. Aceitar somente 0 a 20 inclusive em cada uma das duas entradas. Se algum valor estiver fora do domínio, produzir REJEITADA e não produzir soma ou classificação como resultado válido. Caso contrário, calcular soma = a + b e classificar ALTA se soma >= 20, BAIXA caso contrário. A soma de entradas válidas está entre 0 e 40; os limites são autorais, não uma exigência das apostilas.

Resultado observável do núcleo: uma linha REJEITADA ou duas linhas, SOMA: número e CLASSE: ALTA/BAIXA, seguidas de encerramento normal do núcleo (retorno normal quando implementado como método). Perguntas de entrada e mensagens do ambiente ficam fora desse contrato de saída. A interpretação de texto inválido é uma etapa anterior, não uma condição aritmética; não pressupor tratamento de exceções.

| Entrada | Resultado esperado |
|---|---|
| 8,5 | SOMA: 13; CLASSE: BAIXA |
| 9,10 | SOMA: 19; CLASSE: BAIXA |
| 10,10 | SOMA: 20; CLASSE: ALTA |
| 20,20 | SOMA: 40; CLASSE: ALTA |
| 0,0 | SOMA: 0; CLASSE: BAIXA |
| -1,10 | REJEITADA |
| 10,21 | REJEITADA |

O ponto e vírgula na tabela separa duas linhas de saída, não faz parte do texto produzido. BAIXA é uma classificação legítima, não uma mensagem de erro.

## 2. Cinco coisas que não são a mesma coisa

| Nível | Exemplo | O que descreve |
|---|---|---|
| Problema | Classificar soma de dois valores | Objetivo e requisitos |
| Algoritmo | Validar, somar, decidir, apresentar | Procedimento abstrato |
| Código-fonte | Comandos em Portugol | Representação textual do procedimento |
| Estado lógico | a=8, b=5, soma=13 | Valores relevantes durante uma execução |
| Saída | SOMA: 13 e CLASSE: BAIXA | Resultado observável |

Um algoritmo pode ser escrito de várias maneiras. Um mesmo fonte pode receber valores diferentes e seguir caminhos distintos. O nome soma no editor não é o número 13 nem um endereço físico fixo. A atribuição altera o valor lógico associado à variável, não o texto do fonte.

A CPU, a memória e outros componentes cooperam durante a execução, mas a tabela de variáveis não mostra o conteúdo literal de registradores, RAM ou barramentos. A unidade C estabelecerá uma máquina fictícia própria para investigar essas distinções.

## 3. Duas soluções equivalentes

Pseudocódigo A (notação didática; não é sintaxe executável):

```
Receber a e b
Se a < 0 OU a > 20 OU b < 0 OU b > 20:
    Mostrar REJEITADA
Senão:
    soma ← a + b
    Se soma >= 20:
        classe ← ALTA
    Senão:
        classe ← BAIXA
    Mostrar SOMA e CLASSE
Encerrar
```

Pseudocódigo B:

```
Receber a e b
Se 0 <= a E a <= 20 E 0 <= b E b <= 20:
    soma ← a + b
    classe ← BAIXA
    Se soma >= 20:
        classe ← ALTA
    Mostrar SOMA e CLASSE
Senão:
    Mostrar REJEITADA
Encerrar
```

A condição inválida de A é a negação da condição válida de B. Em entradas válidas, ambos calculam a mesma soma. A estrutura composta de A atribui classe em um de dois ramos; B estabelece BAIXA inicialmente e altera somente quando necessário. Em entradas inválidas, ambos rejeitam sem calcular nem apresentar soma válida.

A equivalência é relativa ao contrato definido: para cada par de inteiros admitido como entrada ao núcleo, a saída observável é igual e ambos encerram. Não afirmamos que os estados intermediários, o número de atribuições, o tempo ou as instruções físicas sejam iguais. Um teste coincidente não demonstra equivalência; a justificativa por casos explica por que as saídas coincidem em todo o domínio declarado.

## 4. Uma representação em Portugol

Programa completo, compatível em intenção com a sintaxe ensinada nas aulas201–204; execução externa opcional. O exemplo usa leia para obter inteiros, conforme aula202. Pressupõe leituras bem-sucedidas; texto incompatível com inteiro pode produzir erro do ambiente antes da validação abaixo.

```portugol
programa
{
    funcao inicio()
    {
        inteiro a, b, soma
        cadeia classe

        escreva("Primeiro inteiro: ")
        leia(a)
        escreva("Segundo inteiro: ")
        leia(b)

        se (a < 0 ou a > 20 ou b < 0 ou b > 20)
        {
            escreva("REJEITADA\n")
        }
        senao
        {
            soma = a + b
            se (soma >= 20)
            {
                classe = "ALTA"
            }
            senao
            {
                classe = "BAIXA"
            }
            escreva("SOMA: ", soma, "\n")
            escreva("CLASSE: ", classe, "\n")
        }
    }
}
```

As variáveis soma e classe somente são utilizadas depois de receber valores no caminho válido. Não depender de inicialização implícita. A existência de uma declaração não significa que um resultado válido já tenha sido calculado. As perguntas exibidas antes de leia são parte da interface, não da classificação. A mesma lógica poderá receber valores fixos ou argumentos em Java posteriormente.

## 5. Rastrear sem confundir linhas e ações

Vamos comparar o estado lógico dos pseudocódigos A e B com a entrada (10,10). O símbolo — indica que ainda não foi estabelecido valor relevante para aquela variável no rastro, não zero ou NULL.

| Passo A | a | b | soma | classe | Observação |
|---|---:|---:|---:|---|---|
| Receber | 10 | 10 | — | — | Entradas disponíveis |
| Validar | 10 | 10 | — | — | Condição inválida falsa |
| Somar | 10 | 10 | 20 | — | Resultado definido |
| Decidir | 10 | 10 | 20 | ALTA | Condição verdadeira; atribuição |
| Mostrar | 10 | 10 | 20 | ALTA | Duas linhas de resultado |

| Passo B | a | b | soma | classe | Observação |
|---|---:|---:|---:|---|---|
| Receber | 10 | 10 | — | — | Entradas disponíveis |
| Validar | 10 | 10 | — | — | Condição válida verdadeira |
| Somar | 10 | 10 | 20 | — | Resultado definido |
| Atribuir padrão | 10 | 10 | 20 | BAIXA | Valor intermediário |
| Decidir | 10 | 10 | 20 | ALTA | Sobrescreve padrão |
| Mostrar | 10 | 10 | 20 | ALTA | Mesma saída de A |

Para (8,5), B mantém BAIXA e não executa a atribuição ALTA. Para (-1,10), nenhum dos dois chega à soma; a saída contém somente a rejeição. As tabelas agrupam ações conceituais para estudo, não ciclos de instrução nem unidades de tempo.

## 6. Testes que distinguem soluções

Considere três defeitos independentes:

D1: substituir soma >= 20 por soma > 20.
D2: aceitar somente a > 0 e b > 0, mantendo os limites superiores.
D3: usar OU entre as duas verificações completas de domínio de a e b, em vez de E.

| Teste | Contrato | D1 | D2 | D3 |
|---|---|---|---|---|
| 8,5 | 13 BAIXA | Igual | Igual | Igual |
| 10,10 | 20 ALTA | 20 BAIXA | Igual | Igual |
| 0,5 | 5 BAIXA | Igual | Rejeita | Igual |
| -1,10 | Rejeita | Igual | Igual | 9 BAIXA |

Igual significa resultado idêntico ao contrato para aquele caso. D3 aceita se pelo menos um dos operandos estiver no domínio, embora ambos devam estar. Todos os defeitos passam pelo exemplo acadêmico (8,5), portanto esse exemplo sozinho não distingue uma solução correta das defeituosas.

Testar a fronteira de cada operando, não apenas a fronteira da soma: -1, 0, 20, 21 com o outro operando válido. Testar somas 19, 20 e 21 com ambos válidos. Uma entrada inválida pode ter soma numericamente baixa ou alta; não deve receber classificação de sucesso. Os casos precisam ter resultados esperados antes da execução.

## 7. Atividades de aplicação

Oito atividades autorais opcionais. Resolva por escrito e consulte as soluções depois.

### A1. Classificar as representações
Classifique: "somar dois valores", "validar e depois somar", soma = a + b escrito no editor, soma=13 em um rastro e SOMA: 13 no terminal. Explique por que alterar o último texto não modifica automaticamente a variável.
Pista: distinguir objetivo, procedimento, fonte, estado e saída.
Solução: respectivamente problema, algoritmo, código-fonte (fragmento), estado lógico e saída. Editar uma cópia da saída não executa atribuição na variável.

### A2. Domínio e classificação
Preveja os resultados para (0,20), (20,1), (21,0) e (-1,20).
Pista: validar cada entrada antes de calcular.
Solução: 20 ALTA; 21 ALTA; REJEITADA; REJEITADA. A última teria soma matemática 19, mas não é entrada válida.

### A3. Rastro com valor sobrescrito
Use pseudocódigo B para (12,8). Registre soma e classe após soma, atribuição padrão e decisão; diga quais valores aparecem na saída.
Pista: estado intermediário não é saída.
Solução: soma 20, classe ainda não estabelecida; classe BAIXA; classe ALTA; saída SOMA: 20 e CLASSE: ALTA. BAIXA intermediária não é apresentada.

### A4. A negação correta
Escreva a condição válida e sua negação sem usar comparações encadeadas. Explique por que trocar E por OU sem negar as comparações não resolve.
Pista: cada entrada precisa estar dentro dos dois limites.
Solução: (a>=0 e a<=20) e (b>=0 e b<=20); negação a<0 ou a>20 ou b<0 ou b>20. Trocar somente o conectivo aceitaria pares parcialmente inválidos.

### A5. Contraexemplo de fronteira
Um programa usa soma > 20, outro soma >= 20. Dê um teste que os distinga e dois que não os distingam, ambos com entradas válidas.
Pista: escolha soma exatamente 20.
Solução: (7,13) distingue; (7,12) e (7,14) não distinguem, pois ambos produzem BAIXA e ALTA, respectivamente.

### A6. Ordem e dados não definidos
Um algoritmo mostra classe antes de avaliá-la e depois atribui ALTA ou BAIXA. Por que não atende ao contrato mesmo se o ambiente fornece algum valor inicial?
Pista: saída precisa depender da soma atual.
Solução: classe é utilizada antes de receber resultado da decisão; eventual valor inicial não garante classificação correta. Mover a apresentação para depois da atribuição em ambos os caminhos válidos.

### A7. Equivalência com ordem diferente
Um terceiro algoritmo rejeita entradas inválidas sem calcular ou apresentar resultado válido; para entradas válidas, calcula soma, atribui ALTA como padrão e troca para BAIXA se soma < 20; apresenta a soma e a classe. É equivalente a A no contrato? Justifique por casos.
Pista: as duas faixas válidas são complementares.
Solução: sim, para entradas válidas abaixo de 20 troca para BAIXA; nas demais mantém ALTA. Para inválidas, pressupõe rejeição sem resultados, como A. Não implica mesmos estados intermediários ou desempenho.

### A8. Da lógica ao computador
Um colega diz que a linha soma = a + b ocupa exatamente um ciclo de CPU e que a variável soma corresponde sempre ao mesmo endereço físico. Identifique os dois erros e explique o que o rastro lógico permite afirmar.
Pista: distinguir descrição de alto nível e implementação física.
Solução: uma linha pode exigir várias instruções ou ser transformada pelo ambiente; ciclos dependem da implementação e do estado da máquina. O nome da variável não estabelece endereço físico fixo. O rastro permite afirmar que, após a atribuição válida, o valor lógico soma é a+b, sem especificar localização ou tempo.

## 8. Síntese e continuidade

O contrato define quais resultados são aceitáveis; algoritmos e fontes são representações de uma solução; rastros descrevem estados relevantes; testes comparam evidências observáveis. Equivalência de saída não significa equivalência física.

Na unidade B, representaremos o mesmo contrato em Java e distinguiremos fonte, compilação, bytecode e ambiente de execução. A unidade C poderá ser estudada antes de B: ela acompanhará um caminho didático de instruções e registradores sem exigir Java.

## Registro editorial

Reconsultados capítulos das aulas101,201,202,203,204 e plano da trilha. Recuperação: entrada/processamento/saída, tipos, atribuição, seleção, limites e rastreamento. Complemento autoral: contrato observável, comparação por casos de algoritmos equivalentes, estados intermediários e testes discriminantes. Oito atividades próprias. Não reabertas apostilas originais nem executado Portugol. Verificação independente em JavaScript de equivalência e contraexemplos, sem alegar compilação ou execução física. Sem IDs de runtime ou alteração de manifesto/banco transversal.
