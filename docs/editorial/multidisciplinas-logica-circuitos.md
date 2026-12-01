# Da lógica aos bits e circuitos — plano curricular

Registro: 01/12/2026. Oitava Multidisciplina da carteira principal. CI da auditoria da sétima aprovada (46651173854). Estado: unidades A–F auditadas, CI de consolidação pendente. Conteúdo complementar autoral, fora dos manifestos distribuídos.

## Problema condutor

Como transformar uma condição de um programa em uma função booleana, expressá-la com portas digitais e usar as mesmas operações para selecionar e somar números binários? A trilha termina com uma pequena unidade lógico-aritmética combinacional fictícia (ULA didática) de quatro bits sem sinal. Não confundir esse modelo com a implementação de uma CPU real, nem com uma máquina que busca e executa instruções.

## Bases verificadas e fronteiras

Reconsultados objetivos e capítulos de 104 (UC, ULA, registradores, percurso de 8+5), 105 (busca, decodificação, execução, resultado e máquina fictícia), 107 (bits e valor posicional), 108 (largura fixa sem sinal e conversões), 204 (condições, e/ou/nao, seleção), 202 (tipo logico), 307 (boolean, validação, curto-circuito Java). 202 e 307 são bases adicionais explícitas; 307 condiciona as extensões Java das unidades C e F, não a trilha escrita. Não reabertas apostilas originais. Antes de cada unidade recuperar integralmente capítulos pertinentes.

Lógica proposicional formal, tabelas completas, equivalências, XOR, NAND/NOR, portas e composição, máscaras, multiplexadores e somadores constituem aprofundamento novo; não atribuir às aulas presenciais. Não exigir Multidisciplinas anteriores, Python, eletrônica analógica, montagem de circuitos, simulador, compilador ou FPGA. Não pressupor conhecimento de complemento de dois. Usar somente valores sem sinal de quatro bits no projeto; distinguir carry de overflow com sinal sem aprofundar o último. Sem especificar tensões universais de 0/1; níveis lógicos são abstrações dependentes da tecnologia, não simplesmente ausência/presença de eletricidade. Sem afirmar que uma condição de alto nível corresponde diretamente a uma porta ou que toda ULA tem a mesma estrutura.

## Progressão

| Unidade | Aulas-base diretas | Dependências internas | Etapa do percurso |
|---|---|---|---|
| A. Das condições às tabelas-verdade | 202,204 | Nenhuma | 3 |
| B. Das expressões às portas digitais | 104,107,204 | A | 4 |
| C. Operações lógicas sobre palavras de bits | 107,108,204 | A | 4 (extensão Java após 307, etapa 5) |
| D. Da soma binária ao somador completo | 104,107,108 | B | 4 |
| E. Seleção de resultados e ULA combinacional | 104,105,108 | B,C,D | 4 |
| F. Projeto integrador: ULA didática de quatro bits | 104,105,108,204 | A–E | 4 |

Etapas conferidas no percurso-guiado.md: 202 posição 9/etapa 2; 104,105,204 posições 14,15,17/etapa 3; 107,108 posições 22,23/etapa 4; 307 posição 32/etapa 5. B e C independentes após A; D não exige C. Ordem recomendada A–F, consulta livre, sem bloqueios técnicos. A versão escrita completa pode ser estudada na etapa 4; extensão Java é opcional. A carteira original permanece integralmente preservada.

## Convenções e contrato de referência L01

Verdadeiro/falso são valores lógicos; 1/0 são sua codificação escolhida. AND, OR inclusivo, NOT, XOR (dois operandos diferentes) e NAND/NOR. Parênteses explícitos; não presumir a mesma precedência em todas as linguagens. Ordem de linhas de tabelas: 00,01,10,11 para dois argumentos; 000 a 111 para três. Circuito combinacional ideal: saídas dependem das entradas atuais após estabilização, sem memória própria. Sem análise de temporização real.

Palavras de quatro bits A e B, representando inteiros 0–15; seleção de dois bits OP. Saída R de quatro bits e C de um bit. OP=00 AND, 01 OR, 10 XOR, 11 ADD. C=0 para operações lógicas por convenção do projeto; para ADD, C é o carry de saída do quarto somador. Em ADD, valor matemático A+B=R+16*C. Não interpretar C como indicador universal de overflow com sinal. NOT é ensinado antes, mas não integra as quatro operações selecionáveis. Nenhum estado, clock, registrador, desvio, instrução ou acesso à memória interno ao circuito. Entradas inválidas são rejeitadas no modelo escrito/software, não por uma porta que reconheça texto. L01 não é ISA real.

Exemplo A=1010 (10), B=0110 (6): AND=0010,C=0; OR=1110,C=0; XOR=1100,C=0; ADD=0000,C=1. Exemplo de retorno ao percurso 8+5: 1000+0101=1101,C=0. Multiplexador 2:1: Y=(NOT S AND X0) OR (S AND X1). Quatro opções selecionáveis usando três multiplexadores 2:1 por bit, OP baixo escolhe dentro de pares 00/01 e 10/11, OP alto escolhe par. Para carry, C=OP alto AND OP baixo AND carry_ADD. Somador completo: S=A XOR B XOR Cin; Cout=(A AND B) OR ((A XOR B) AND Cin). Encadeamento do bit menos significativo ao mais significativo, Cin inicial 0.

## Direção de produção

### A. Das condições às tabelas-verdade

Recuperar 202,204, distinguir proposição de pergunta, comando e expressão aberta; uma comparação de valores definidos pode ser proposição no contexto. Introduzir variáveis proposicionais, V/F e codificação 1/0, negação, conjunção, disjunção inclusiva e XOR binário. Construir tabelas de uma a três variáveis, avaliar subexpressões em colunas, contraexemplo e equivalência por todas as linhas. Ensinar De Morgan e dupla negação com tabelas, não memorização sem prova. Cenário fictício de acesso a oficina: autorizado=(inscrito AND vaga) OR convite, sem dados reais. Separar valor lógico de fluxo de seleção; expressões puras nas equivalências, não presumir equivalência de efeitos colaterais. Exercícios com pistas/soluções, condições de 204 sem alterar as regras acadêmicas.

### B. Das expressões às portas digitais

Recuperar ULA de 104, bits de 107 e A. Introduzir porta como função de entradas lógicas, AND/OR/NOT/XOR e NAND/NOR, símbolos ou caixas rotuladas com legenda, fios e junções inequívocos. Explicar composição e avaliação na ordem das dependências, fan-out conceitual e diferença entre saída lógica ideal e implementação física. Converter expressão em circuito e circuito em expressão; demonstrar NOT com NAND de entradas ligadas, AND e OR por NAND via De Morgan. Não impor uma família física de portas nem ensinar montagem elétrica. Verificar todas as combinações de exemplos. Circuitos sem ciclos e sem memória.

### C. Operações lógicas sobre palavras de bits

Recuperar 107,108,204 e A. Distinguir operação sobre dois booleanos de operação aplicada independentemente a cada posição da palavra, alinhamento e largura. AND para selecionar/limpar, OR para ligar, XOR para alternar, NOT de quatro bits. Posição zero é a menos significativa; máscara 0100 seleciona bit 2. Testar leitura com resultado não zero, não comparar máscara diretamente a 1. Introduzir deslocamentos como extensão opcional com largura explícita, perda de bits e preenchimento por zeros no modelo sem sinal. Java opcional após 307: &&/|| e ! versus &/|/^/~, promoção a int, & e | booleanos avaliam ambos operandos, curto-circuito, ^ booleano; ~x & 0xF restringe quatro bits. Explicar que >> e >>> diferem para negativos e que modelo de quatro bits não é tipo Java; não exigir complemento de dois, deixar negativos e distâncias de deslocamento fora dos exercícios essenciais. Conferir JLS SE 8 §§15.15,15.19,15.22–15.24 antes de escrever exemplos e registrar execução real quando houver.

### D. Da soma binária ao somador completo

Recuperar 104,107,108 e B. Ensinar soma binária coluna a coluna incluindo 1+1=10 e carry. Meio somador S=XOR, C=AND; tabela completa. Somador completo com Cin, oito linhas, decomposição em dois meios somadores e OR dos carries. Demonstrar identidade matemática A+B+Cin=S+2*Cout. Encadear quatro estágios, carry inicial zero, rastrear 8+5 e 15+1. Diferenciar resultado de quatro bits e resultado de cinco bits, carry final e limite representável sem sinal. Sem confundir carry com overflow com sinal; não pressupor conhecimento da sétima trilha. Verificar todos os 256 pares de quatro bits e as oito combinações do somador completo.

### E. Seleção de resultados e ULA combinacional

Recuperar 104,105,108 e B,C,D. Ensinar multiplexador 2:1 por tabela e expressão, depois seleção 4:1 por composição, replicação por bit. Apresentar contrato L01 e tabela das operações; candidatos AND/OR/XOR/ADD calculados no modelo combinacional, seletor determina R e máscara do carry. Distinguir seleção de dados de desvio de controle, UC de ULA, operação combinacional de armazenamento e ciclo de instrução. Mostrar diagrama de blocos legível e rastreio A=10,B=6 para quatro OPs. Não representar como microarquitetura de processador real. Testar 1024 combinações (16×16×4) contra operações matemáticas independentes. Não antecipar flip-flops, memória digital, pipeline detalhado ou montagem.

### F. Projeto integrador: ULA didática de quatro bits

Quatro entregas: contrato e tabelas; circuito lógico e somador com rastreamento; seleção e composição com diagrama ou pseudocódigo, implementação Java opcional após 307; relatório de testes e limites. Exigir representação de C em todas operações, rejeição de entradas fora da largura no modelo de software, testes de zero, máximo, carry, seletores, máscaras e contraexemplos. Usar entradas fictícias; não simular que o circuito possui registradores ou realiza busca de instruções. Prova de exatidão do modelo por oráculo independente para todas as 1024 combinações; testar separadamente gramática de entrada se houver código. Entrega escrita suficiente. Auditoria integral ao fim.

## Critérios editoriais

Objetivos verificáveis, recuperação breve, conteúdo novo ensinado antes de cobrar, exemplos resolvidos com raciocínio, atividades com pistas e soluções, síntese, fontes e limites. Diagrama deve ter direção e junções claras, texto alternativo ou tabela equivalente. Conferir todas as linhas de tabelas e casos de seleção; distinguir teste matemático de simulação física. Se houver Java, registrar versão, compilação e execução reais, sem confundir --release 8 com JVM 8. Sem alterar módulos, catálogo, banco transversal ou contrato de runtime.

Conferência preliminar do planejamento em JavaScript: 280 verificações (16 avaliações de De Morgan, oito somadores completos e 256 pares de somadores encadeados), sem execução de Java ou simulação eletrônica. Próxima produção: A, Das condições às tabelas-verdade. CI do planejamento pendente.

CI do planejamento aprovada (46651883997). Unidade A produzida: [Das condições às tabelas-verdade](multidisciplinas-logica-circuitos-A.md), oito capítulos e treze atividades com pistas e soluções. 62 verificações matemáticas em JavaScript, sem execução de Portugol ou simulação eletrônica. CI pendente. Próxima produção: B, Das expressões às portas digitais.

CI da unidade A aprovada (46653604075). Unidade B produzida: [Das expressões às portas digitais](multidisciplinas-logica-circuitos-B.md), oito capítulos, quatorze atividades com pistas e soluções, diagramas e listas de conexões. 48 comparações matemáticas em JavaScript; sem simulação elétrica ou execução de Portugol. CI pendente. Próxima produção: C, Operações lógicas sobre palavras de bits.

CI da unidade B aprovada (46654689703). Unidade C produzida: [Operações lógicas sobre palavras de bits](multidisciplinas-logica-circuitos-C.md), oito capítulos, 16 atividades (duas Java opcionais), 1712 verificações matemáticas em JavaScript e 11 verificações no exemplo Mascaras. Compilação --release 8 e execução em OpenJDK 21.0.12.1; major version 52, três avisos de obsolescência, não execução na JVM 8. CI pendente. Próxima produção: D, Da soma binária ao somador completo.

CI da unidade C aprovada (46655946077). Unidade D produzida: [Da soma binária ao somador completo](multidisciplinas-logica-circuitos-D.md), oito capítulos e quatorze atividades com pistas e soluções. 788 comparações matemáticas em JavaScript, incluindo todas as oito combinações do somador completo e os 256 pares de quatro bits. Sem simulação eletrônica ou execução Java. CI pendente. Próxima produção: E, Seleção de resultados e ULA combinacional.

CI da unidade D aprovada (46657078702). Unidade E produzida: [Seleção de resultados e ULA combinacional](multidisciplinas-logica-circuitos-E.md), oito capítulos e quatorze atividades com pistas e soluções. 2120 comparações matemáticas em JavaScript, incluindo oito entradas MUX 2:1, 64 entradas MUX 4:1 e 2048 comparações de saída nas 1024 combinações L01. Sem simulação eletrônica ou execução Java. CI pendente. Próxima produção: F, Projeto integrador: ULA didática de quatro bits.

CI da unidade E aprovada (46657898615). Unidade F produzida: [Projeto integrador: ULA didática de quatro bits](multidisciplinas-logica-circuitos-F.md), oito capítulos, quatro entregas, 1024 combinações Java e 18 rejeições aprovadas (3090 verificações). OpenJDK 21.0.12.1, --release 8, major 52, não JVM 8. CI pendente. Próxima etapa: auditoria integral A–F.

CI da unidade F aprovada (46658575784). [Auditoria editorial](multidisciplinas-logica-circuitos-auditoria.md): 48 capítulos, 71 atividades, um projeto; 73 verificações agrupadas e 3101 verificações Java reexecutadas. CI de consolidação pendente. Próxima prioridade: Da decisão ao evento.
