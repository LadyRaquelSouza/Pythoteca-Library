# Do algoritmo ao programa em execução — plano curricular

Registro: 30/11/2026. Estado: produção editorial em andamento; unidades A, B, C, D e E escritas; F planejada. Terceira Multidisciplina da carteira. Auditoria da segunda trilha aprovada na CI 46472270852. Complemento autoral, fora do manifesto distribuído.

## Fundamentação e limites

Reconsultados objetivos, títulos de capítulos e trechos relevantes dos módulos101,103,104,105,106,201,203,204,301,302,303,401. Os módulos104 e105 recuperam o cálculo audiovisual 8 + 5 e explicitam a diferença entre a tabela do vídeo (resultado intermediário seguido de GUARDAR) e a linguagem fictícia (SOMAR escreve diretamente no registrador). O módulo103 distingue memória e armazenamento e explica que código de alto nível não é instrução de máquina. O módulo106 distingue dados, endereços e controle. O módulo302 já apresenta JDK, javac, bytecode, JVM, projeto, construção e execução; 301 e303 introduzem main, variáveis, métodos, referências e escopo. A aula401 distingue sistema operacional, interface e aplicativos. Não apresentar esses fundamentos como inéditos.

Aprofundamento proposto: estabelecer uma correspondência verificável entre camadas e rastros de execução, identificar artefatos e evidências de falha sem presumir correspondência de uma linha de Java a uma instrução física. Acrescentar bases explícitas 202 (tipos) e 401/402 (ambiente, arquivos); capítulos de 202 consultados na produção de A; 402 consultada na produção de B; reconsultada em D e E. Não reabertas apostilas originais.

Manter Java 8 e NetBeans 8.2 como referência acadêmica. Exemplos de console são complementares às atividades Swing; execução opcional. Não exigir instalação, Windows, acesso administrativo, depurador, disassemblador ou ferramentas novas. Não ensinar detalhes de escalonamento, paginação, gerenciamento de heap, garbage collector, JIT ou concorrência como se estivessem nas aulas; apenas distinguir conceitualmente níveis necessários, com aprofundamentos futuros condicionados. Python permanece reservado.

## Cenário condutor

Um programa de classificação de soma recebe dois inteiros de 0 a 20 inclusive, calcula a soma e apresenta o valor e a classificação: ALTA quando soma >= 20, BAIXA caso contrário. Para o núcleo, entradas já interpretadas como inteiros; domínio inválido gera mensagem de rejeição e não apresenta soma/classificação como resultado válido. Separar leitura textual e conversão da lógica de domínio; não exigir tratamento de exceções antes de aula307. Exemplos completos poderão usar valores fixos e métodos que recebem inteiros, com leitura opcional se devidamente explicada.

Casos de referência: (8,5) → 13, BAIXA; (9,10) → 19, BAIXA; (10,10) → 20, ALTA; (20,20) → 40, ALTA; (0,0) → 0, BAIXA; (-1,10) e (10,21) rejeitados. O limite pequeno torna a aritmética segura nos exemplos e é uma escolha didática, não regra institucional. O cálculo 8 + 5 recupera explicitamente o material de Arquitetura; a classificação e o contrato são autorais.

Representações: enunciado, fluxograma/pseudocódigo, fragmento Portugol, classe Java de console, artefato .class conceitual e rastro de máquina fictícia. A máquina fictícia não é JVM nem processador real. Sua instrução de comparação e desvio será definida integralmente antes do uso. Não inventar bytecode real ou endereços de máquina. Se forem mostrados bytecodes reais, obtê-los por ferramenta verificável e indicar versão; não é necessário nesta trilha.

## Unidades e dependências

| Unidade | Aulas-base diretas | Dependências internas | Última etapa no percurso | Conexão nova |
|---|---|---|---:|---|
| A. Um problema, diferentes representações | 101, 201, 202, 203, 204 | Nenhuma | 3 | Contrato de entrada e saída, rastreamento equivalente e distinção entre algoritmo, fonte e estado. |
| B. Do fonte ao artefato executável | 301, 302, 402 | A | 4 | Cadeia fonte–compilador–bytecode–JVM; nomes, artefatos, compilação e execução separadas; versões do ambiente. |
| C. Instruções, memória e controle de fluxo | 103, 104, 105, 106, 204 | A | 3 | Correspondência sem equivalência literal entre rastros de alto nível e máquina fictícia; desvio condicional, acessos e representação. |
| D. O programa em seu ambiente | 101, 103, 301, 302, 303, 401, 402 | B, C | 4 | Instâncias em execução, referências, recursos, memória volátil e arquivos; limites do modelo de processo introdutório. |
| E. Localizar a falha na camada certa | 203, 204, 301, 302, 303, 401, 402 | B, C, D | 4 | Classificar falhas por fase, produzir evidências e testes mínimos; distinguir saída antiga, erro de compilação, execução e lógica. |
| F. Projeto integrador: rastrear uma execução | Bases anteriores | A, B, C, D, E | 4 | Especificação, dois programas equivalentes, artefatos, máquina didática, relatório de falhas e rubrica. |

Ordem recomendada A→B→C→D→E→F. B e C podem ser realizadas em outra ordem após A. A é elegível na etapa 3; C na etapa 3; B, D, E e F na etapa 4. Elegibilidade não é bloqueio técnico. Não exige as duas Multidisciplinas anteriores.

## Direção de produção

### A. Um problema, diferentes representações
Definir contrato, entrada, saída e condições; separar algoritmo de linguagem e representação de estado. Construir tabela de rastreio com valores antes/depois, caminhos e fronteiras. Comparar dois pseudocódigos equivalentes e um defeituoso, sem exigir Java. Distinguir validade de entrada de resultado legítimo baixo. Reaproveitar o método de teste da trilha anterior sem torná-la pré-requisito.

### B. Do fonte ao artefato executável
Reconsultar 301/302/402. Apresentar classe Java 8 mínima com main, fontes e classes compiladas, JDK, javac e JVM. Explicar que NetBeans coordena ferramentas e não substitui compilador/JVM. Exemplificar conceitualmente javac Classificacao.java e java Classificacao em diretório sem pacote, com JDK disponível, sem afirmar que comandos foram executados. Distinguir execução de artefato antigo após alteração de fonte, compilação falha e build bem-sucedido. Não supor um .class por arquivo em todos os casos; usar exemplo de uma classe simples. A execução real é opcional e, se testada, registrar versão e ambiente.

### C. Instruções, memória e controle de fluxo
Reconsultar a linguagem fictícia da aula105 e declarar extensões próprias claramente. Rastrear instruções de carregamento, soma, comparação e desvio para entradas previamente válidas. Explicitar estado inicial, PC, registradores, memória, destinos e regra de parada. Usar o modelo de quatro fases conceituais sem impor uma fase de escrita a toda instrução. Distinguir instruções de alto nível, bytecode e ISA. Explicar que uma comparação de resultados não demonstra igualdade de instruções, tempo ou tráfego de barramento. Não calcular ciclos físicos a partir do pseudocódigo. Incluir teste para caminho verdadeiro e falso e exercício de erro de destino.

### D. O programa em seu ambiente
Reconsultar 101,103,301–303,401/402. Distinguir programa armazenado e instância em execução; apresentar processo apenas como abstração introdutória de execução e recursos administrados pelo SO. Distinguir JVM, aplicação Java e processo hospedeiro sem afirmar relação universal 1:1. Rastrear duas execuções separadas do programa, valores locais e referências; introduzir escopo e duração sem mapear obrigatoriamente variáveis locais à RAM/stack ou objetos a endereço físico fixo. Distinguir estado volátil, fonte, artefato e saída persistida; não presumir que executar ou fechar janela grava dados. Práticas de observação opcionais e não destrutivas; Linux/Windows podem oferecer interfaces diferentes.

### E. Localizar a falha na camada certa
Construir tabela sintoma–fase–evidência–teste–correção proposta. Exemplos: ponto e vírgula ausente; classe principal ou classpath inadequado; versão incompatível de bytecode; divisão inteira por zero em tempo de execução usando divisor variável; limite lógico > em lugar de >=; fonte alterado mas artefato anterior executado. Distinguir erros de compilação, lançamento/carregamento, execução e lógica. Não afirmar que todo erro de execução é exceção nem que toda falha de lançamento ocorre antes da JVM iniciar. Usar mensagens ilustrativas ou resultados reais identificados; não inventar logs. Evitar mudanças no sistema sem evidência. Separar esta trilha de Diagnóstico sem adivinhação (hardware/SO) e Do projeto à entrega reproduzível (artefatos, dependências, documentação de entrega).

### F. Projeto integrador
Usar variante do cenário com novos limites claramente declarados, não repetir literalmente os exercícios. Quatro entregas: contrato e rastreamento de alto nível; representação em Portugol e Java com mesmas entradas; rastro da máquina fictícia e mapa de camadas/artefatos; diagnóstico e testes com rubrica. Solução de referência separada. Código completo ou fragmento deve ser identificado; execução opcional e trabalho escrito suficiente. Verificar caminhos de fronteira, estado final e equivalência observável. Não exigir leitura de assembly, bytecode real, instalação ou integração à Pythoteca.

## Critérios de aprovação

Cada unidade tem objetivos, explicações, exemplos, atividades com pistas e soluções, síntese e registro de fontes/limites. Distinguir fatos acadêmicos de complementos autorais. Manter rastros reproduzíveis; declarar semântica da máquina fictícia e não confundi-la com CPU real. Conferir resultados por modelo independente quando pertinente; se houver execução real de Java, registrar versão/comandos e distinguir teste de console de GUI. Não atribuir IDs de runtime, alterar manifesto ou misturar exercícios com banco transversal. Após seis unidades, auditar integralmente a trilha.

Unidade A publicada: [Um problema, diferentes representações](multidisciplinas-algoritmo-execucao-A.md), oito capítulos e oito atividades. CI do planejamento aprovada (46485723402). Contrato de saída do núcleo explicitado: REJEITADA ou duas linhas SOMA e CLASSE; perguntas de entrada excluídas da comparação. Unidade B publicada: [Do fonte ao artefato executável](multidisciplinas-algoritmo-execucao-B.md), oito capítulos e oito atividades. CI da unidade A aprovada (46486338648). Exemplo Java compilado com OpenJDK 21.0.12.1 e --release 8, executado na JVM 21; 529 pares verificados, experimento de artefato antigo e falha sintática. Não testado em JVM 8. Unidade C publicada: [Instruções, memória e controle de fluxo](multidisciplinas-algoritmo-execucao-C.md), oito capítulos e nove atividades. CI da unidade B aprovada (46492165139). Máquina fictícia estendida com COMPARAR_GE, DESVIAR_SE e MOSTRAR_TEXTO; semântica e 441 pares válidos verificados em simulador independente. Validação de domínio é pré-condição externa da máquina. Unidade D publicada: [O programa em seu ambiente](multidisciplinas-algoritmo-execucao-D.md), oito capítulos e nove atividades. CI da unidade C aprovada (46493016306). Estado.java compilado com --release 8 e executado duas vezes na JVM 21.0.12.1; saída e lista de arquivos verificadas. Unidade E publicada: [Localizar a falha na camada certa](multidisciplinas-algoritmo-execucao-E.md), oito capítulos e nove atividades. CI da unidade D aprovada (46495017196). Laboratório real em OpenJDK 21.0.12.1 com alvo 8: compilação, classe ausente, artefato antigo, erro lógico, sintaxe e divisão por zero; incompatibilidade JVM 8 mantida hipotética. Próxima produção: F, Projeto integrador.
