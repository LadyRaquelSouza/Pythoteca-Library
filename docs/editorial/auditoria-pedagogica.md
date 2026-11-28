# Auditoria pedagógica — percurso guiado e revisão intercalada

Registro inicial: 28/11/2026. Estado: AUDITORIA EDITORIAL INICIAL CONCLUÍDA. Registros históricos abaixo preservados.

## Decisões de escopo

A Pythoteca deve oferecer dois fluxos de estudo complementares e um eixo de revisão transversal:
1. Estudo por disciplina: progressão interna, consulta livre e preparação para avaliações.
2. Estudo guiado: percurso recomendado que intercala as seis disciplinas com dependências justificadas, recuperação de conteúdos e conexões naturais.
3. Revisão generalizada: banco ampliado de atividades autorais, intercalando matérias e assuntos já apresentados, sem limitar a revisão à aula atual.

O progresso de uma mesma aula deve ser compartilhado conceitualmente pelos dois fluxos. A implementação do leitor, armazenamento de progresso, seleção adaptativa e interface pertence ao aplicativo e requer contrato próprio; este documento não afirma que tais funções já existam. Não alterar o schema v2 nem atribuir categoria ou IDs novos sem validar o contrato. Consulta livre não deve ser bloqueada por pré-requisitos pedagógicos.

## Conclusão oficial do percurso guiado — APROVADA EDITORIALMENTE

Recomendação oficial de 28/11/2026: adotar a ordem completa de [percurso-guiado.md](percurso-guiado.md), em sete etapas, mantendo a consulta e o estudo isolado por disciplina. IDs em ordem:

1. aula101 → aula401 → aula402 → aula201 → aula501 → aula601
2. aula102 → aula103 → aula202 → aula203 → aula602 → aula603 → aula502
3. aula104 → aula105 → aula106 → aula204 → aula205 → aula604 → aula605 → aula403
4. aula107 → aula108 → aula109 → aula301 → aula302 → aula303 → aula503
5. aula304 → aula305 → aula306 → aula307 → aula606 → aula607 → aula608
6. aula308 → aula309 → aula504 → aula609 → aula610 → aula505
7. aula310 → aula311 → aula611 → aula612

Blocos coerentes intercalados, não rodízio rígido. Preservar a sequência interna de cada disciplina e o bloco Java 304–307. Dependências pedagógicas e transições recomendadas estão discriminadas no documento do percurso; não bloquear consulta nem impor ordem a quem já domina conteúdo. Progresso compartilhado e retomada no primeiro objetivo pendente são requisitos de integração, não funções aqui implementadas. Revisões opcionais após aula, bloco, etapa e percurso; usar conhecimentos efetivamente estudados ou marcados conhecidos. Política e exemplos verificáveis em [distribuicao-revisoes.md](distribuicao-revisoes.md). Banco inicial: 149 questões autorais (57 integradas, 24 quizzes, 125 textos), 45 aulas com recuperação imediata, 2.027 exercícios no acervo editorial (1.878 dos módulos, 461 essenciais, 1.417 opcionais; 149 transversais separados do manifesto). Conferidos 59 vínculos pedagógicos diretos e 19 transições recomendadas, sem inversões, 45 IDs únicos, sete sessões e uma global. Não é certificação de todas as respostas nem eficácia medida. Atalhos Word acadêmicos provisórios; práticas essenciais futuras de Lógica e Java dependem de executores validados, cujo planejamento contempla Java convencional e Swing. Não exigir Windows/Word/Python legado. Multidisciplinas constituem frente distinta, próxima etapa editorial.

## Critérios de auditoria

- Conferir objetivos, capítulos, exemplos e exercícios dos 45 módulos; mapear conhecimentos pressupostos, dependências necessárias e desejáveis; evitar ciclos e antecipação de conceitos.
- Comparar sequência por disciplina com alternativas intercaladas. Alternar por blocos coerentes, não por sorteio indiscriminado; manter continuidade em assuntos que exigem encadeamento.
- Registrar atividades essenciais e opcionais, distribuição, redundância, lacunas e dificuldade. Preservar IDs e progresso; ampliar ou reformular atividades somente com ganho pedagógico.
- Avaliar intercâmbios já registrados em intercambio.md, priorizando conexões úteis. Não tornar projetos integradores pré-requisitos obrigatórios.
- Manter apostilas como base acadêmica; distinguir relato presencial, complemento técnico, exercício autoral e limitações de fonte. Preservar cautelas de Word localizado, práticas Python pausadas e ausência de obrigação de executar Word/Writer ou Windows.

## Banco de revisão generalizada — requisito explícito

Ampliar efetivamente a quantidade e variedade de exercícios de revisão, além dos exercícios de assimilação já existentes. A revisão deve atravessar as seis matérias, sem exigir que todo exercício misture várias disciplinas. Uma sessão pode alternar questões de uma matéria para outra; questões integradoras devem exigir conexões reais.

Propor um inventário de objetivos por módulo e construir novas questões para lacunas, com recuperação sem pistas excessivas, interpretação, aplicação, diagnóstico de erros, comparação, rastreamento, cenários e problemas integrados. Evitar clones que apenas trocam nomes ou números. Priorizar operadores relacionais e lógicos em Portugol, peculiaridades de Word e retomada de fundamentos de representação e dados. Usar exemplos novos, não republicar questões institucionais.

Metadados desejáveis para futura integração: identificador permanente próprio, módulos/objetivos relacionados, disciplinas, pré-requisitos, dificuldade, tipo de atividade, enunciado, pistas graduais, resposta/explicação ou critérios de avaliação, origem autoral e eventual requisito de ambiente. A seleção deve restringir revisão de recuperação ao conteúdo já apresentado ou marcado como conhecido; distinguir sondagem diagnóstica e revisão. Questões interdisciplinares exigem cobertura dos objetivos de todas as matérias envolvidas. O nome da matéria não precisa revelar antecipadamente o método de resolução.

Planejar revisão logo após aprendizagem, retorno após outras aulas e retomadas mais distantes; ajustar frequência conforme erros e tempo desde a última recuperação, sem fixar algoritmo ou intervalos definitivos antes de discutir o leitor. Dar prioridade a questões novas e objetivos frágeis, sem excluir sucessos anteriores; não exigir completar o banco inteiro para avançar. Oferecer revisão geral e recortes por disciplina/objetivo, com possibilidade de sessão manual.

## Entregáveis finais

- Matriz de dependências e diagnóstico de sequência interna.
- Sequência guiada recomendada, completa e verificável (45 IDs atuais, salvo decisão documentada de expansão), com revisão intercalada e justificativas.
- Inventário de exercícios e cobertura por objetivo; banco novo de revisão com contrato compatível ou arquivo editorial separado até definição do leitor.
- Registro de decisões, alternativas rejeitadas e pendências; validação estrutural e teste de consistência da sequência. Não confundir CI com validação pedagógica ou teste real do aplicativo.

## Registro inicial

O manifesto v2 contém 45 aulas: Arquitetura 101–109, Lógica 201–205, Java 301–311, SO 401–403, TI 501–505, Modelagem 601–612. A auditoria parte desse conjunto, não do catálogo legado de Python. CI da última consolidação de TI (46156791333) concluída com sucesso. Nenhuma sequência final foi decidida nem exercício novo publicado neste registro.


## Auditoria de obrigatoriedade — Arquitetura e práticas futuras (28/11/2026)

Inventário dos 45 módulos: Arquitetura 690/35, Lógica 326/20, Java 423/55, SO 58/45, TI 137/90, Modelagem 244/160 (total/explicitamente essenciais antes desta intervenção). Total corrigido: 1.878 exercícios, 405 essenciais, 1.473 restantes; contagens preliminares de Modelagem e total estavam incorretas. Não equiparar atributo ausente a comportamento confirmado do leitor.

Nos módulos 101–106, os exercícios originais omitiam required e os acréscimos opcionais usavam false. Inspecionados objetivos e enunciados dos seis módulos e essenciais de 107–109. Selecionados 59 exercícios existentes para cobrir objetivos e variadas competências; demais recebem false explícito. Sem criação, remoção, alteração de enunciados ou IDs. A maior parte dos selecionados é discursiva ou de cálculo/rastreamento; respostas exigem avaliação adequada, não equivalem a aprovação automática. A escolha é editorial e revisável na auditoria geral. Os 35 essenciais de 107–109 permanecem intactos.

| Aula | Total | Essenciais | IDs selecionados |
|---|---:|---:|---|
| 101 | 53 | 8 | 15, 34, 36, 42, 46, 47, 48, 49 |
| 102 | 67 | 10 | 36, 41, 43, 44, 46, 51, 54, 57, 59, 60 |
| 103 | 76 | 11 | 37, 45, 47, 48, 49, 52, 54, 56, 57, 60, 62 |
| 104 | 63 | 9 | 39, 42, 44, 47, 48, 51, 53, 55, 58 |
| 105 | 76 | 10 | 31, 37, 39, 40, 45, 49, 53, 61, 67, 71 |
| 106 | 84 | 11 | 29, 42, 45, 46, 47, 53, 55, 59, 67, 74, 81 |

Após a intervenção: Arquitetura 690 exercícios, 94 essenciais, 596 opcionais. Biblioteca: 1.878 exercícios, 464 essenciais, 1.414 restantes. A auditoria posterior verificará carga, qualidade e distribuição dos essenciais sem impor percentual uniforme. Não foi testado o comportamento do leitor com a mudança de required; a migração do progresso não deve exigir repetir aulas anteriormente concluídas sem política explícita.

Decisão da estudante: preservar nesta fase os essenciais de Lógica e Java. A revisão definitiva desses essenciais deverá incluir atividades práticas de construção, depuração, rastreamento e testes de programas quando os respectivos executores/compiladores estiverem implementados e validados no aplicativo. Não aumentar questões teóricas obrigatórias apenas para equilibrar contagens. Práticas de papel e atividades opcionais não substituem a futura avaliação executável. O banco transversal novo deverá considerar competências já apresentadas, sem depender de runtime ainda indisponível. Nenhum executor implementado por este commit.


## Proposta de percurso guiado — verificação inicial

A proposta de sete etapas, sequência completa e matriz de dependências está em [percurso-guiado.md](percurso-guiado.md). Conferência programática contra manifesto: 45 aulas únicas, ordem interna preservada, dependências propostas e conexões recomendadas sem inversões. Preferência editorial por blocos intercalados. Ainda não é conclusão oficial; revisar após auditoria dos exercícios e definição das revisões generalizadas. Nenhum módulo ou exercício alterado neste commit.


## Auditoria de exercícios — Arquitetura (28/11/2026)

Consultados os nove JSONs reais, agrupamentos, modalidades, essenciais, amostras de enunciados por grupo e repetição de modelos por normalização dos dígitos. A heurística identifica famílias de variantes, não duplicidade semântica comprovada nem avaliação de todas as soluções. 690 exercícios, 94 essenciais, 596 opcionais. CI do percurso proposto 46163615752 aprovada.

| Aula | Diagnóstico | Prioridade de revisão inédita |
|---|---|---|
| 101 | Grupos variados, operações, camadas, diagnóstico; cinco intercâmbios, alguns em Python | Distinguir sintomas e evidências, fluxo dado/arquivo/saída; conectar SO e TI |
| 102 | Interfaces e compatibilidade bem cobertas; quatro essenciais em fonte/térmica | Interpretar ficha técnica fictícia, múltiplas restrições, diferenciar conector/protocolo e investigar sem desmontar |
| 103 | Hierarquia e diagnóstico cobertos; quatro variantes de taxa, seis de capacidade | Interpretar indicadores simultâneos, escolher hipótese e teste, comparar unidade/taxa/latência |
| 104 | Conceitos e jornada de soma; comunicação e gargalos | Explicar caminho de instrução e dado em cenário novo, distinguir modelo abstrato de implementação |
| 105 | 22 rastreamentos em quatro famílias (8+6+4+4) | Detectar estado inconsistente, explicar efeito de desvio e escrita, integrar lógica sem equiparar pseudoinstruções a CPU real |
| 106 | 28 cálculos/rastreamentos em quatro famílias (8+8+8+4) | Escolher cálculo adequado sem fórmula anunciada, identificar hipóteses e limites, combinar endereçamento e binário após 108 |
| 107 | Muitas variantes de decomposição e validação | Resolver ambiguidade de base, justificar erro, interpretar notação em contexto |
| 108 | 134 questões em quatro famílias: 50 pesos, 27 divisões, 39 binário-decimal, 18 largura fixa | Escolher método sem indicação, conferir resposta, diagnosticar erro, combinar representação e capacidade |
| 109 | Conversões abundantes, exemplos RGB e pixels | Interpretar custo de imagem, canal inválido, representação versus aparência e armazenamento, conectar Java após 310 |

Decisão: preservar exercícios e IDs atuais. As variantes de treino são úteis para fluência, mas não constituem competências independentes. No futuro seletor transversal, limitar concentração de uma família por sessão quando houver alternativas, sem excluir variantes para treino direcionado. Inéditos devem exigir escolha de estratégia, explicação de hipóteses, análise de erros e transferência de contexto; não apenas trocar números. A revisão deve poder alternar questões monodisciplinares e integradoras. Não depender de Python, compilador ou desmontagem física. A seleção de essenciais de 101–106 permanece; não foi auditada individualmente a correção de todas as respostas nesta passagem. Nenhum exercício novo publicado neste registro; produção do banco separado ocorrerá após diagnóstico das demais disciplinas e definição de representação editorial compatível.


## Auditoria de exercícios — Lógica de Programação (28/11/2026)

Consultados os cinco JSONs 201–205: grupos, modalidades, essenciais, amostras e padrões de repetição; leitura individual dos 145 enunciados de 204 e 205. Não se certificaram todas as soluções nem se executou Portugol. CI anterior 46163722927 aprovada.

| Aula | Total | Quiz | Texto | Essenciais | Prioridade para revisão inédita |
|---|---:|---:|---:|---:|---|
| 201 | 50 | 40 | 10 | 4 | Planejamento de algoritmos, ordem, saídas, distinguir descrição de execução; erros em pequenos fragmentos |
| 202 | 61 | 46 | 15 | 4 | Escolher tipos em contexto, rastrear valores e leituras, distinguir literais e variáveis, tipos versus domínios (603) |
| 203 | 70 | 51 | 19 | 4 | Expressões diretamente na saída, precedência, atualização de estado, percentuais e testes; distinguir fórmula de atribuição |
| 204 | 82 | 59 | 23 | 4 | Construir condições relacionais e compostas, validar entradas, testar fronteiras, negar requisitos e distinguir escolhas exclusivas de condições independentes |
| 205 | 63 | 45 | 18 | 4 | Escolher estrutura sem indicação, rastrear casos sem pare, menu anunciado versus comportamento, proteger parâmetros antes do cálculo e distinguir tipo inválido de opção fora do domínio |
| Total | 326 | 241 | 85 | 20 | |

Os essenciais atuais são três quizzes e uma questão textual por módulo; alguns textos já pedem construção de código, não execução automatizada. Preservar obrigatoriedade até os executores de Portugol/Java estarem disponíveis e validados. O banco de revisão generalizada não deve depender deles; priorizar rastreamento manual, construção de fragmentos, justificativa, depuração e casos de teste, sem confundir análise estática com execução real.

A204 já contempla todos os operadores relacionais (==, !=, >, <, >=, <=), e/ou/nao, agrupamento, inclusive/exclusive, condições impossíveis/abrangentes, estado lógico armazenado, dois se independentes versus cadeia e fronteiras. A205 já contempla seleção discreta, pare, caso contrario, tipo/domínio, ausência de repetição, simulação de consultas e três aplicações combinadas (61–63). Não acrescentar séries de reconhecimento equivalentes. Priorizar novos problemas com requisitos expressos em linguagem natural, condições construídas pelo estudante, comparação de alternativas, testes que distinguem implementações, diagnóstico de efeitos sobre estado e saídas, validação antes de cálculo, composição escolha/caso e se. A calculadora com operador textual já registrada continua como prática futura, sem tornar laços ou tratamento de exceções pré-requisitos antecipados. Intercâmbios possíveis: 101+201/203 (entrada/processamento/saída), 103+202 (valor armazenado versus capacidade real), 603+202 (tipo/domínio), 608+204 (integridade e validação sem equivalência automática), 301/307+202/204 (tipos, igualdade e conversão; sintaxe explicitamente identificada quando necessário), 505+205 (regras de seleção e documentos personalizados, sem pressupor implementação de iteração). Nenhum exercício ou módulo alterado nesta etapa; não republicar enunciados institucionais. Banco novo será construído após os demais diagnósticos.


## Auditoria de exercícios — Java (28/11/2026)

Consultados os onze JSONs 301–311: títulos de todos os exercícios, agrupamentos, modalidades, obrigatoriedade e heurística de repetição por normalização de dígitos. Leitura adicional dos 81 enunciados abertos de 303 e 305–311 (10+10+11+11+11+10+8+10). CI anterior 46163830013 aprovada. Sem execução Java ou certificação individual das soluções. Não detectadas repetições exatas após normalização numérica; isso não exclui redundância semântica.

| Aula | Total | Quiz | Texto | Prioridade de revisão inédita |
|---|---:|---:|---:|---|
| 301 | 41 | 33 | 8 | Diagnóstico de sintaxe e fluxo, rastrear chamadas, distinguir linguagem e ambiente |
| 302 | 38 | 31 | 7 | Investigar falhas de compilação, execução e lógica, preservar arquivos do projeto |
| 303 | 39 | 29 | 10 | Rastrear referências compartilhadas, instâncias independentes, escopo, static e duração do estado |
| 304 | 39 | 29 | 10 | Escolher componentes a partir de requisitos; distinguir propriedades, identidade e comportamento |
| 305 | 37 | 27 | 10 | Rastrear eventos sucessivos, estado anterior, delegação e responsividade sem confundir evento com persistência |
| 306 | 42 | 31 | 11 | Distinguir cancelamento, fechamento e confirmação; verificar caminhos sem efeitos indevidos |
| 307 | 41 | 30 | 11 | Comparar condições, tipos e conversões, null e curto-circuito; separar formato e domínio |
| 308 | 41 | 30 | 11 | Traduzir requisitos em componentes e validações; verificar escolhas exclusivas/independentes e restauração |
| 309 | 38 | 28 | 10 | Investigar modelo mutável, identidade versus índice, resultado desatualizado e ausência de seleção |
| 310 | 32 | 24 | 8 | Diagnosticar transições visuais e contraste, combinar RGB e propriedades; reutilizar comportamento |
| 311 | 35 | 25 | 10 | Testar invariantes do acumulador, transições de estado, rejeição de entrada sem alterar total e reinício |
| Total | 423 | 317 | 106 | |

Cada módulo tem cinco essenciais. Dos 55, 54 são quiz e um é texto (301/34, reformatar). Preservar esta obrigatoriedade provisória até executores validados; futura revisão deve avaliar construção e execução de programas, correção, casos de teste e interpretação de resultados. Não promover questões de reconhecimento apenas para equilibrar números. Atividades Swing dependem de suporte a ambiente gráfico ou de estratégia específica de teste; compilação/execução Java simples não comprova suporte à GUI ou ao projeto NetBeans. Não tornar tarefas gráficas executáveis obrigatórias antes de verificar o contrato. Os 106 textos existentes incluem práticas de código e cenários; não tratar todos como execução automatizada.

O novo banco deve privilegiar transferência: 202+301/307 (tipos e conversões), 204+305/307/308 (condições, curto-circuito e escolhas independentes), 205+306/309 (seleção por valor e índice, sem equiparar estruturas), 103+302 (diagnóstico de execução e recursos), 303+603/607 (referências e identidade, não equivalência classe/entidade), 308+608 (validação versus integridade persistente), 109+310 (RGB, canais e estado visual), 203+311 (subtotal e estado acumulado), 402+302 (arquivos de projeto). Questões inéditas devem distinguir implementações por contraexemplos e exigir previsão de estado após sequências de eventos, não apenas pedir nomes de métodos. Evitar duplicar diretamente os cenários 308/40–41, 309/37–38, 310/31–32 e 311/35, que já exercitam esses objetivos. Sem novos módulos, exercícios ou mudanças de required nesta etapa. Próxima auditoria: SO.


## Auditoria de exercícios — Sistemas Operacionais (28/11/2026)

Consultados integralmente os enunciados e respostas esperadas dos 58 exercícios de 401–403, objetivos, grupos e obrigatoriedade. Todos são mode text; muitos exigem recuperação curta de comandos, outros explicação ou diagnóstico. Base declarada nos módulos: quatro imagens Área de Trabalho, Partes 01–04, revisão visual anterior registrada. Não se reabrem as imagens nesta auditoria do banco nem se executa Windows. CI anterior 46171961116 aprovada. A estudante esclareceu que Java convencional e Swing já estão contemplados no planejamento técnico do aplicativo; não reabrir a discussão de arquitetura de executores nesta auditoria. A avaliação prática futura permanece condicionada à implementação validada, sem afirmar suporte já disponível.

| Aula | Total | Essenciais | Opcionais | Prioridade de revisão inédita |
|---|---:|---:|---:|---|
| 401 | 18 | 14 | 4 | Identificar recurso por objetivo, distinguir janela, aplicativo, ícone fixado, sessão e execução; recuperar atalhos em contexto |
| 402 | 21 | 17 | 4 | Rastrear estados de arquivos após cópia/movimentação/renomeação, distinguir atalhos e originais, escolher procedimentos seguros e identificar contexto de comandos |
| 403 | 19 | 14 | 5 | Diagnosticar escala versus resolução e áudio por evidências, distinguir entrada/saída e propor teste reversível |
| Total | 58 | 45 | 13 | |

A proporção de essenciais (45/58) é alta, mas o custo de recuperação de muitos comandos é pequeno; não equiparar número de questões à carga cognitiva. Preservar os 45 essenciais nesta passagem e os 25 atalhos do material, evitando multiplicar perguntas idênticas. A auditoria final de carga deve considerar tempo/complexidade, não percentual uniforme. Não exigir execução em Windows nem prática equivalente em Linux. A revisão transversal deve incluir cenários com escolhas de procedimentos, estado antes/depois, privacidade de capturas, efeitos de configurações, hipóteses concorrentes e testes seguros, além de recuperação direta dos atalhos acadêmicos.

Achado de dependência: 402/20, essencial, pede comparação Ctrl+A/Ctrl+S da Parte 03 com Word Bradesco 2016 PT-BR, mas no percurso candidato 402 antecede 501 e 502. Verificar no fechamento se a explicação autocontida de 402 é suficiente; mesmo assim, a recuperação interdisciplinar genuína deve ocorrer após Word. Recomenda-se transferir a exigência dessa comparação para revisão pós-501/502, preservando ID e conteúdo, ou manter como questão contextualizada explicitamente ensinada dentro de 402; decisão de required pendente da auditoria TI e do contrato de progressão. Não inverter toda a sequência por um exercício. Outros atalhos devem indicar aplicativo, versão/idioma e contexto, sem misturar Windows convencional e Word localizado.

Intercâmbios prioritários: 101/102+401/403 (hardware/software/E/S, sem presumir que sintoma prove falha física); 103+403 (diagnóstico por indicadores, apenas fundamentos internos de SO disponíveis); 402+302 (arquivos de projeto, .java/.form e cópias); 402+501/502 (arquivos, salvamento e atalhos contextualizados); 403+109/310 (resolução, pixels, escala e cores, depois dos respectivos módulos); 402+505 (organização de fontes de dados e documentos gerados, sem confundir atalhos com arquivos). Nenhum módulo ou exercício alterado nesta rodada. Próxima auditoria: TI, incluindo carga de recuperação de atalhos e divergências entre fontes.


## Auditoria de exercícios — Tecnologia da Informação (28/11/2026)

Consultados os 137 enunciados e respostas dos módulos 501–505, grupos e obrigatoriedade, além dos capítulos 501/7 (rand), 502/2 e /5, 505/2 (mala direta) e 402/5. Não reabertas apostilas originais nesta etapa; análise fundamentada nos módulos e seus registros de proveniência. Sem teste local de Word. CI anterior 46173692679 aprovada.

| Aula | Total | Essenciais após ajustes | Prioridade de revisão inédita |
|---|---:|---:|---|
| 501 | 25 | 16 | Arquivos, formatos, cópia versus link, recuperação, contexto dos atalhos e rand |
| 502 | 38 | 24 | Recuperar atalhos em situações práticas, diferenciar caracteres/parágrafos/páginas, diagnóstico de layout e substituição |
| 503 | 25 | 15 | Escolher estrutura, estilo, lista, tabela, diagrama ou objeto; preservar associação dos dados |
| 504 | 21 | 16 | Atualização de campos, revisão, colaboração, acessibilidade e documentos com estrutura inconsistente |
| 505 | 28 | 18 | Mala direta com filtros e conferência, proteção, impressão, exportação e recuperação cumulativa de comandos |
| Total | 137 | 89 | |

Preservar memorização de atalhos acadêmicos por recuperação direta e contextualizada; não impor equivalência prática com Writer. O padrão Bradesco Word 2016 PT-BR continua provisório, não afirmar versão/idioma de Fernando nem universalidade dos comandos. Relatos presenciais rand e mala direta têm cobertura explícita em 501/22, 502/32, 505/24 e 505/02–06,27–28; ampliar situações de transferência, não repetir a mesma pergunta. O segundo parâmetro de rand controla texto por parágrafo, não garante linhas visuais.

Ajustes publicados preservando IDs e quantidade: 402/20 passa a opcional, com indicação de revisão após 501–502; capítulo 402/5 explicita Ctrl+A abrir e Ctrl+S sublinhar conforme Bradesco, de modo que a consulta autônoma continua possível. 502/38 deixa de duplicar o essencial 502/22 e passa a aplicação opcional de quebra de página. 504/07 explicita o referente (lista de figuras versus sumário), permitindo apresentação isolada. 505/28 explicita três registros, dois selecionados e dois resultados, sem apagar dados. SO passa a 44 essenciais/14 opcionais; TI a 89/48. Biblioteca mantém 1.878 questões, agora 462 essenciais e 1.416 restantes segundo inventário anterior. Nenhuma alteração nos essenciais de Lógica/Java.

Revisão inédita: alternar pergunta de comando por finalidade, finalidade por comando e decisão em cenário, sempre nomeando padrão/contexto quando necessário. Priorizar conflitos Ctrl+A/B/S/T/O/L/U/R e comandos de formatação, sem respostas universais. Intercâmbios 402+501/502 (contexto), 109+503 (imagem e tamanho), 603/606+503/505 (registros e campos, ordenação conjunta), 204+505 (filtros e seleção), 401+504 (acessibilidade e interface). Não exigir compiladores, Windows, Word ou Writer para a revisão conceitual. Próxima auditoria: Modelagem de Dados.


## Auditoria de exercícios — Modelagem de Dados (28/11/2026)

Consultados os doze JSONs 601–612: 244 enunciados, agrupamentos, modalidades, obrigatoriedade e respostas textuais; respostas de alternativas conferidas em 601–604, 606 e 609. Nos demais módulos, alternativas não foram integralmente inspecionadas nesta passagem. Não reabertas apostilas nem executado SGBD. CI anterior 46174002411 aprovada. Total confirmado: 25 quizzes, 219 textos, 160 essenciais, 84 opcionais. Nenhuma repetição exata de enunciado detectada pela normalização de dígitos; não exclui redundância semântica.

| Aula | Total | Essenciais | Prioridade de revisão inédita |
|---|---:|---:|---|
| 601 | 14 | 9 | Separar dados, metadados, aplicação e SGBD; investigar evidências e recuperação |
| 602 | 15 | 9 | Extrair requisitos de cenário ambíguo, separar níveis e testar mudanças |
| 603 | 20 | 12 | Construir dicionário, distinguir tipo/domínio/identidade e minimização de dados |
| 604 | 19 | 12 | Identificar fato relacional, papéis, atributos de vínculo e perda semântica |
| 605 | 21 | 12 | Inferir somente cardinalidades justificadas, comparar convenções, detectar ambiguidade |
| 606 | 20 | 14 | Interpretar relações e resultados de consulta, seleção/projeção/junção e duplicatas |
| 607 | 19 | 12 | Identificar candidatas por regras, testar chaves compostas e preservar unicidade |
| 608 | 22 | 16 | Investigar violações simultâneas, efeitos de ações referenciais, validação versus integridade |
| 609 | 21 | 14 | Distinguir existência de identificação e dimensões independentes de especialização |
| 610 | 23 | 14 | Comparar mapeamentos por contraexemplos e regras residuais |
| 611 | 23 | 16 | Inferir dependências a partir de regras, normalizar e testar decomposição |
| 612 | 27 | 20 | Transferir roteiro de projeto para outro domínio, evolução e critérios de aceitação |

A carga dos 160 essenciais é maior em termos de elaboração do que a de atalhos de SO/TI. Não impor proporção uniforme, mas revisar redundâncias e carga no fechamento. Candidatos a revisão de obrigatoriedade: 605/04 depende explicitamente de 605/01 e 605/05 omite parte do enunciado; ambos precisam de contexto autônomo para banco embaralhado. 603/16 usa Swing antes do Java no percurso, mas o próprio enunciado contém o valor e a resposta é conceitual; revisar se exige terminologia não ensinada, sem antecipar execução. 612/25 é um projeto substancial, distinto de uma resposta curta; avaliar como marco de síntese, não como tarefa comum em sessão breve. 611/17 pressupõe decomposição sem perda pela dependência id→nome, resposta coerente no cenário. 610/06 merece explicitar que id_pessoa referencia Pessoa e id_armario referencia Armário, além da unicidade; a solução atual já explicita ambas as FKs em texto. 605/07 contém hipótese explícita de máximo N; não transformar hipótese em requisito confirmado. Questões de notação devem identificar convenção acadêmica, UML ou participação para evitar inversão de extremidades. Nenhuma mudança de módulo nesta passagem; ajustes de enunciado e carga serão tratados no fechamento, preservando IDs.

Intercâmbios prioritários: 202+603 (tipo/domínio), 204+605/608 (condições e limites, sem equiparar validação de interface a restrição de banco), 303+604/609 (objetos e conceitos, sem equivalência automática), 308+603/608 (cadastro e integridade), 505+606 (registros/campos), 311+610/611 (linhas de compra, preço histórico e identidade), 103+601/602 (armazenamento e níveis, sem confundir modelo lógico e físico). Não exigir SQL executável, JDBC, persistência Java ou conhecimentos não estudados. Novas questões devem usar domínios originais variados, incluir dados concretos e contraexemplos, comparar soluções e justificar regras, em vez de replicar a biblioteca de 612. Não confundir exercícios integradores opcionais com pré-requisitos do percurso.

## Fechamento do diagnóstico de variedade — seis disciplinas

Inventário de referência após correções TI/SO: 45 módulos, 1.878 exercícios, 462 explicitamente essenciais e 1.416 restantes; Arquitetura 690/94, Lógica 326/20, Java 423/55, SO 58/44, TI 137/89, Modelagem 244/160 (total/essenciais). Soma aritmética das contagens por disciplina, não nova leitura simultânea dos 45 arquivos. Diagnóstico de variedade concluído nas seis disciplinas, com profundidade desigual registrada em cada seção; não é certificação de todas as respostas nem auditoria integral das apostilas. Próximos trabalhos: fechar ajustes de autonomia dos enunciados e carga, especificar banco transversal separado (metadados e validação), produzir exercícios inéditos em lotes e verificar distribuição por objetivos/etapas, concluir oficialmente percurso após essas verificações. Não publicar categoria nova no manifesto v2 sem contrato do leitor.


## Fechamento de ajustes pontuais e carga (28/11/2026)

CI do diagnóstico de Modelagem 46174958782 aprovada. Alterados 603/16 (formulário genérico e domínio explícito, sem pressupor Swing), 605/04–05 (enunciados autônomos com a regra de comprador/pedido), 605/07 (máximo N e vínculo exatamente um explicitados), 612/25 (projeto de síntese opcional, sessão própria, critérios preservados e referência ao cenário da aula). IDs e quantidade preservados. 612/25 não deve entrar como questão breve embaralhada porque exige consulta ao cenário R1–R11 e elaboração extensa. A decisão de torná-lo opcional é editorial e evita bloquear avanço por uma entrega cumulativa extensa após os demais essenciais. Modelagem: 244 exercícios, 159 essenciais, 85 opcionais. Biblioteca: 1.878 exercícios, 461 essenciais, 1.417 opcionais segundo inventário consolidado. Sem alteração em Lógica ou Java. Os demais essenciais de Modelagem permanecem por cobrir competências distintas; não há medição empírica de duração nem revisão individual de toda solução. A avaliação da carga real permanece tarefa de teste com estudante; não afirmar equivalência entre uma resposta curta e projeto. Não alterar progresso já registrado automaticamente. O banco novo seguirá [contrato editorial de revisão](banco-revisao.md), separado do manifesto público até integração acordada.


## Banco transversal — lote piloto 001

24 exercícios autorais opcionais, quatro por foco principal nas seis disciplinas; 10 interdisciplinares; 29/45 módulos diretamente referenciados. Elegibilidade de novos exercícios por etapa: {"1":6,"2":3,"3":4,"4":5,"5":1,"6":3,"7":2}. Todos em formato text, incluindo recuperação direta, rastreamento e aplicação; nenhum exige execução. A escolha pelo formato aberto no piloto privilegia recuperação sem alternativas; lotes posteriores podem incluir quiz. Verificados programaticamente em memória IDs, foco e referências/etapas; cálculos e respostas elaborados por análise editorial, sem execução de Java/Portugol/Word. Criado validador Python e adicionado à CI, ainda sem resultado confirmado neste registro. Ajuste restrito de allowlist e testes do gate. Nenhum módulo existente ou manifesto alterado. Cobertura parcial do piloto, expansão necessária. O campo primary_discipline foi acrescentado ao contrato editorial para comprovar equilíbrio de foco. Não é contrato de runtime.


## Banco transversal — lote 002

27 novos exercícios autorais, rev-0025 a rev-0051, com foco nas 16 aulas ainda não referenciadas e reforço de etapas avançadas. Cobertura direta acumulada 45/45; total 51 questões, 21 interdisciplinares. Distribuição de foco do lote: {"arquitetura":4,"portugol":4,"java":6,"sistemas_operacionais":3,"ti":4,"modelagem_dados":6}; novas elegibilidades por etapa: {"1":3,"2":4,"3":5,"4":3,"5":4,"6":5,"7":3}; acumulado por etapa de liberação: {"1":9,"2":7,"3":9,"4":8,"5":5,"6":8,"7":5}. Conferência em memória de referências, IDs, enunciados exatos e cobertura. Formato aberto, sem requisito de ambiente. Objetivos e títulos de exercícios das 16 aulas ausentes consultados; não houve comparação semântica exaustiva com todo o banco anterior nem execução de programas. CI do lote 001 aprovada (46184269622 e 46184269563). Nenhuma alteração no manifesto ou no runtime. Cobertura direta de todos os módulos não equivale à cobertura de todos os objetivos; próximos lotes devem aprofundar lacunas e diversificar formatos.


## Banco transversal — lote 003

33 novos exercícios (rev-0052 a rev-0084), 12 quizzes e 21 textos, foco {"arquitetura":6,"portugol":6,"java":6,"sistemas_operacionais":3,"ti":6,"modelagem_dados":6}, dificuldade {"1":5,"2":18,"3":10}. Ênfase em condições, fronteiras, atalhos contextualizados, diagnóstico, estado, integridade e notações. 2 integrações reais. Total 84, 23 interdisciplinares. Novas elegibilidades {"1":3,"2":6,"3":8,"4":3,"5":5,"6":5,"7":3}; total por etapa de liberação {"1":12,"2":13,"3":17,"4":11,"5":10,"6":13,"7":8}. Conferidos em memória IDs, referências, alternativas e unicidade exata de enunciados dos três lotes; respostas elaboradas por análise editorial sem execução de aplicativos. CI lote 002 aprovada (46185355843). Alguns exercícios retomam competências já presentes de propósito (recuperação em outro formato), sem alegar novidade semântica absoluta; comparação com todos os 1.878 exercícios não exaustiva. Sem mudança de módulos, manifesto ou runtime. Próximo lote deve reforçar cobertura por objetivo e ampliar variedade de pares de disciplinas, especialmente revisões cumulativas avançadas.


## Frente futura: Multidisciplinas

A estudante confirmou desenvolvimento paralelo à Pythoteca-2. Registrar como ensino das interseções entre disciplinas, distinto da revisão generalizada. Planejamento em [intercambio.md](intercambio.md). Manter expansão transversal atual e fechamento do percurso; depois desenhar trilhas próprias sem presumir integração no runtime. Nenhum exercício ou módulo alterado neste registro.


## Banco transversal — lote 004

33 questões autorais abertas integradas (rev-0085 a rev-0117), 5 envolvendo três disciplinas; foco {"arquitetura":6,"portugol":6,"java":6,"sistemas_operacionais":4,"ti":5,"modelagem_dados":6}. Acervo transversal 117, 56 interdisciplinares, 15/15 pares possíveis presentes (contando pares internos de questões triplas, não exigindo trilha por par). Novas elegibilidades {"1":3,"2":5,"3":3,"4":8,"5":3,"6":5,"7":6}; acumulado por etapa de liberação {"1":15,"2":18,"3":20,"4":19,"5":13,"6":18,"7":14}. CI dos commits 46d0f74 e 1d86f56 aprovadas (46185841074, 46186038335). Conferência em memória de IDs, enunciados exatos, referências, distribuição e integração. Respostas elaboradas por análise editorial, sem execução nem comparação semântica integral com módulos; não substituir futuras Multidisciplinas. Corrigida descrição do maior bloco do percurso: quatro aulas Java consecutivas 304–307, não três; ordem inalterada. Sem mudanças de módulos ou runtime. Próximo trabalho: avaliar densidade de objetivos e sessões cumulativas, ampliar banco onde necessário e consolidar percurso.


## Densidade de cobertura e distribuição

Diagnóstico dos 117 exercícios e matriz das 45 aulas publicados em [distribuicao-revisoes.md](distribuicao-revisoes.md). CI do lote 004 aprovada (46186261732). Prioridades definidas por objetivos e oportunidades de recuperação imediata, não por contagem isolada. Política editorial de sessões breves, cumulativas e opcionais; intervalos sugeridos, sem alegar agendamento implementado. Próximo lote de reforço antes da conclusão oficial. Nenhum exercício ou manifesto alterado nesta etapa.


## Banco transversal — lote 005

32 questões autorais de reforço, rev-0118 a rev-0149; 12 quizzes, 20 textos. CI da matriz anterior aprovada (46186621003). Reconsultados capítulos dos módulos prioritários, sem reabrir apostilas. Verificações em memória de referências, IDs, opções, enunciados exatos e oportunidade imediata. Acumulado 149, 57 integrados, elegibilidade por etapa [19,23,26,22,21,22,16]. Matriz atualizada em distribuicao-revisoes.md. Sem execução de código, sem comparação semântica integral com 1.878 questões. Nenhum módulo/manifesto/runtime alterado. Próxima etapa: verificar CI e viabilidade de sessões, consolidar conclusão oficial do percurso e preparar transição às Multidisciplinas.


## Encerramento editorial

Simulação e conclusão oficial registradas em 28/11/2026. Próxima frente: Multidisciplinas, conforme intercambio.md. Nenhuma alteração de módulos, manifesto, exercícios ou aplicativo nesta rodada.
