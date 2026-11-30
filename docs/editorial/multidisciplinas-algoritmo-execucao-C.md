# Do algoritmo ao programa em execução — C. Instruções, memória e controle de fluxo

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas103 (CPU e hierarquia), 104 (programa armazenado), 105 (ciclo e máquina fictícia), 106 (comunicação), 204 (seleção); unidade A. B é recomendada, não obrigatória.
**Áreas:** Arquitetura de Computadores e Lógica de Programação. Não exige Java, assembly real ou execução.

## Problema condutor

Na unidade A, uma condição decide se a soma recebe a classificação ALTA ou BAIXA. Na aula105, acompanhamos instruções elementares que modificam registradores e a posição da próxima busca. Como representar uma decisão usando essas operações, sem confundir a descrição de alto nível com a implementação de uma CPU real?

## Objetivos

- Recuperar a distinção entre instrução, endereço, operando e estado.
- Rastrear busca, decodificação, execução e resultado em modelo explícito.
- Relacionar comparação e desvio condicional às alternativas de uma seleção.
- Verificar os dois caminhos de um programa fictício e a parada.
- Distinguir acessos lógicos a memória de transferências físicas e ciclos de clock.
- Investigar erros de destino, comparação e uso de valores não definidos.

## 1. Recuperando a máquina da aula105

A tabela do vídeo A Jornada de um Cálculo separa SOMAR de GUARDAR R3. A linguagem fictícia da aula105 usa outra convenção: SOMAR R3,R1,R2 escreve diretamente o resultado em R3. Não misturar os dois modelos. Ambos podem representar o cálculo 8 + 5, mas agrupam ações de modo diferente.

Usaremos a segunda convenção. R1, R2 e R3 são registradores inteiros didáticos; PC indica a próxima posição lógica de instrução; IR representa a instrução buscada. Cada posição lógica contém uma instrução inteira. Não se trata de endereços de bytes nem de uma codificação binária real. As instruções e os dados compartilham a representação abstrata de memória, ocupando regiões distintas neste exemplo.

A ISA de uma máquina real define operações e formatos reconhecidos pelo processador. Os mnemônicos desta unidade são notações autorais, não uma ISA real nem bytecode Java. A aula105 já ensina DESVIAR para alterar a próxima busca; o aprofundamento acrescentará uma condição explícita para escolher se o desvio acontece.

## 2. Semântica do modelo estendido

Convenções recuperadas de 105:

| Instrução | Efeito |
|---|---|
| CARREGAR R1,8 | R1 recebe o inteiro imediato 8 |
| COPIAR R2,R1 | R2 recebe o valor atual de R1 |
| LER R1,[20] | R1 recebe conteúdo da posição de dados 20 |
| ESCREVER [20],R1 | Posição de dados 20 recebe valor de R1 |
| SOMAR R3,R1,R2 | R3 recebe R1+R2 |
| SUBTRAIR R3,R1,R2 | R3 recebe R1-R2 |
| MOSTRAR R3 | Acrescenta valor de R3 à saída, sem modificar registrador |
| DESVIAR 104 | Próxima busca na posição 104 |
| PARAR | Encerra execução |

Extensões autorais desta unidade:

| Instrução | Efeito |
|---|---|
| COMPARAR_GE R3,20 | C recebe verdadeiro se R3 >= 20, falso caso contrário |
| DESVIAR_SE 108 | Se C verdadeiro, próxima busca em 108; se falso, segue posição seguinte |
| MOSTRAR_TEXTO "ALTA" | Acrescenta o texto literal à saída |

C é uma informação lógica de condição separada dos registradores inteiros. Não presumir que uma CPU real possua exatamente esse indicador ou que todas as comparações sejam implementadas assim. COMPARAR_GE não altera o registrador comparado. Nenhuma outra instrução modifica C neste modelo.

Regras de execução: inicialmente PC aponta para a primeira instrução, IR e registradores e C estão indefinidos, salvo indicação. Saída vazia. Buscar instrução em PC, copiar para IR, determinar a posição seguinte PC+1 e executar seu efeito; desvio tomado substitui essa posição. Ao executar PARAR, o estado fica encerrado e o PC conserva a posição seguinte calculada, mas não ocorre nova busca. Usar registrador, C ou posição de dados indefinidos é erro didático; buscar posição sem instrução também é erro. A execução não modifica as instruções. ESCREVER atua apenas em posições de dados. Em caso de erro didático, interromper o rastro e registrar a posição da falha e a saída parcial; não considerar encerramento normal. COPIAR R3,R3 preserva R3, mas ainda avança o PC e atualiza IR. Aritmética de inteiros matemáticos nos pequenos exemplos, sem largura nem transbordamento modelados. Os passos são sequenciais, sem pipeline nesta simulação.

## 3. Programa de classificação

Nesta unidade, os operandos já são inteiros válidos de 0 a 20, conforme contrato da unidade A. Não implementamos rejeição nesta máquina; a validação é uma pré-condição externa. A região de dados começa com memória[20]=a, memória[21]=b; memória[22] ainda indefinida. PC=100, R1/R2/R3/C indefinidos.

```text
100 LER R1,[20]
101 LER R2,[21]
102 SOMAR R3,R1,R2
103 ESCREVER [22],R3
104 MOSTRAR R3
105 COMPARAR_GE R3,20
106 DESVIAR_SE 109
107 MOSTRAR_TEXTO "BAIXA"
108 DESVIAR 110
109 MOSTRAR_TEXTO "ALTA"
110 PARAR
```

A saída da máquina é uma sequência de valores: número da soma e texto da classe. Corresponde ao conteúdo das duas linhas SOMA e CLASSE do contrato, após interpretar os rótulos de apresentação; não é igualdade textual literal. A escrita em memória[22] é uma escolha didática adicional para observar comunicação, não exigência do algoritmo de alto nível. Não significa salvar arquivo.

## 4. Rastrear os dois caminhos

Entrada a=8,b=5. A tabela mostra estado após a instrução; ? significa indefinido, não zero. A saída é cumulativa.

| PC buscado | Próximo PC | R1 | R2 | R3 | C | memória[22] | Saída |
|---:|---:|---:|---:|---:|---|---:|---|
| 100 | 101 | 8 | ? | ? | ? | ? | vazia |
| 101 | 102 | 8 | 5 | ? | ? | ? | vazia |
| 102 | 103 | 8 | 5 | 13 | ? | ? | vazia |
| 103 | 104 | 8 | 5 | 13 | ? | 13 | vazia |
| 104 | 105 | 8 | 5 | 13 | ? | 13 | 13 |
| 105 | 106 | 8 | 5 | 13 | F | 13 | 13 |
| 106 | 107 | 8 | 5 | 13 | F | 13 | 13 |
| 107 | 108 | 8 | 5 | 13 | F | 13 | 13, BAIXA |
| 108 | 110 | 8 | 5 | 13 | F | 13 | 13, BAIXA |
| 110 | 111 (parado) | 8 | 5 | 13 | F | 13 | 13, BAIXA |

Para a=10,b=10, os passos 100–104 produzem R1=10, R2=10, R3=20, memória[22]=20 e saída 20. Em 105, C=V. Em 106, o desvio leva a 109; 107 e 108 não executam. 109 acrescenta ALTA e 110 encerra com PC=111. A saída é 20, ALTA.

O caminho falso executa dez instruções; o verdadeiro, nove. Em ambos há onze posições de instrução disponíveis. Isso não significa dez ou nove ciclos de clock, nem que uma CPU real necessariamente execute mais depressa o caminho verdadeiro.

## 5. Busca, decodificação e comunicação

Observe a instrução na posição 100 para a=8:

| Etapa conceitual | Informação |
|---|---|
| Busca | PC=100; leitura da instrução; IR recebe LER R1,[20] |
| Decodificação | Identifica leitura de dado na posição 20 e destino R1 |
| Execução | Solicita leitura de memória[20], recebe 8 |
| Resultado | R1 recebe 8; próxima busca em 101 |

A primeira leitura obtém instrução; a segunda obtém operando. Endereço 20 não é o valor 8. Para a instrução 103, o endereço de dado é 22, a operação é escrita e o conteúdo é R3. A busca da instrução 103 continua sendo leitura.

Na comparação 105, o resultado é C, não uma soma nova. Em 106, o resultado é a escolha do próximo PC. Em 110, o efeito é parar. Nem toda instrução produz escrita em registrador de propósito geral.

Contagem no modelo: uma leitura lógica de instrução por passo executado, duas leituras de dados e uma escrita de dados, nos dois caminhos. Assim, caminho BAIXA: dez buscas + duas leituras de dados + uma escrita; caminho ALTA: nove buscas + duas leituras de dados + uma escrita. MOSTRAR e MOSTRAR_TEXTO são abstrações de saída; seu trabalho interno não foi modelado. Não converter essa contagem em tráfego físico, bytes, transações reais ou tempo. Cache, largura, protocolo e sobreposição podem alterar o comportamento físico, como estudado em 103,105,106.

## 6. Erros de fluxo e equivalência

Se DESVIAR_SE 109 for alterado para DESVIAR_SE 107, uma soma alta será classificada BAIXA. Se remover o desvio incondicional da posição 108 e deixar que o caminho baixo siga diretamente a 109 (por exemplo substituindo 108 por uma operação que não altera o valor dos registradores, COPIAR R3,R3), serão produzidas as duas classes no caminho baixo. Se mudar o destino de 108 para 999, haverá erro de busca no caminho baixo, ainda que já tenha aparecido saída parcial.

Se executar DESVIAR_SE antes de COMPARAR_GE, sem C previamente definido, a máquina sinaliza erro didático. Não substituir condição indefinida por falso. Esses defeitos afetam caminhos diferentes; testar somente 8+5 não revela todo problema.

Justificativa de equivalência para entradas válidas: os dois primeiros passos recuperam a e b; SOMAR escreve a+b em R3; COMPARAR_GE estabelece exatamente a condição do algoritmo A; os desvios asseguram que somente a classe correspondente seja mostrada e PARAR seja alcançado. A saída normalizada é equivalente ao núcleo válido de A. Não afirmar equivalência para entradas inválidas, não cobertas por esta máquina.

## 7. Atividades de aplicação

Nove atividades autorais opcionais. Salvo indicação, reiniciar a máquina a cada atividade e usar o programa da seção 3.

### C1. Endereço e conteúdo
Com memória[20]=6, compare CARREGAR R1,20 e LER R1,[20], independentemente.
Pista: imediato versus conteúdo.
Solução: primeiro R1=20, segundo R1=6. Apenas LER exige leitura adicional do dado no endereço 20.

### C2. Rastro na fronteira
Use a=9,b=10. Informe R3, C, posições executadas após 105, saída e memória[22].
Pista: soma 19.
Solução: R3=19, C=F; 106,107,108,110; saída 19,BAIXA; memória[22]=19.

### C3. Igualdade incluída
Use a=7,b=13. Informe C, próximo PC após 106, instruções ignoradas e saída.
Pista: >= inclui igualdade.
Solução: C=V, PC=109; 107 e 108 ignoradas; saída 20,ALTA.

### C4. A escrita não é uma saída
Com a=20,b=20, examine o estado imediatamente após 103. A saída já existe? Foi salvo arquivo?
Pista: escrita em posição de dados não é MOSTRAR.
Solução: R3=40, memória[22]=40; saída vazia, nenhum arquivo salvo pelo modelo.

### C5. Destino errado
Substitua 106 por DESVIAR_SE 107. Compare (8,5) e (10,10).
Pista: caminho falso já seguia para 107.
Solução: 8,5 continua 13,BAIXA; 10,10 passa a 20,BAIXA, violando contrato. O segundo é teste discriminante.

### C6. Dupla classificação
Substitua 108 por COPIAR R3,R3. Qual saída para (8,5) e (10,10)?
Pista: após copiar, PC segue a 109.
Solução: 13,BAIXA,ALTA no primeiro; 20,ALTA no segundo. A primeira execução viola exclusividade da classe.

### C7. Estado indefinido e parada
Considere apenas 100 DESVIAR_SE 102; 101 PARAR; 102 PARAR, com C indefinido. Pode concluir que 101 será executada? E se inicializar C=V?
Pista: indefinido não equivale a falso.
Solução: primeiro caso erro didático em 100, sem execução de 101; segundo, desvia a 102, para com próximo PC=103, sem nova busca.

### C8. Contabilidade lógica
Para (0,20) e (0,0), conte buscas de instruções, leituras adicionais de dados e escritas de dados. É possível obter o tempo em nanossegundos?
Pista: identificar caminho e operações LER/ESCREVER.
Solução: (0,20) nove buscas, duas leituras, uma escrita; (0,0) dez buscas, duas leituras, uma escrita. Não há temporização, largura, cache nem protocolo suficientes para estimar tempo real.

### C9. Transferência: outro limite
Um contrato separado recebe dois inteiros previamente válidos de 0 a 10 e classifica soma >= 12 como ALTA. Qual instrução precisa mudar? Teste (5,6), (6,6), (10,10). Quais hipóteses externas mudam?
Pista: estrutura do fluxo permanece.
Solução: 105 COMPARAR_GE R3,12; saídas 11,BAIXA; 12,ALTA; 20,ALTA. O domínio externo passa a 0–10; a máquina continua sem validar entradas. Nenhuma mudança em destinos necessária.

## 8. Síntese e continuidade

Seleção de alto nível pode ser representada por comparação e alteração do fluxo de instruções. Registradores, PC, IR, memória e saída descrevem aspectos diferentes do estado. Um rastro lógico permite conferir resultados e caminhos, sem demonstrar tempo ou execução física.

Na unidade D, relacionaremos o programa armazenado e a execução aos recursos fornecidos pelo sistema operacional. A unidade B deve estar estudada antes de D.

## Registro editorial

Reconsultados capítulos de 103,104,105,106,204 e plano. Recuperação: ciclo, PC/IR, registradores, mnemônicos, comunicação, comparação e seleção. Complemento autoral: COMPARAR_GE, DESVIAR_SE, MOSTRAR_TEXTO, regras de parada/erro explícitas, rastro integrado e testes de fluxo. Nove atividades próprias. Simulador independente em JavaScript conferiu todas as 441 entradas válidas, destinos, contagens, estado e defeitos selecionados. Não é emulador de CPU real nem executor de Portugol/Java. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
