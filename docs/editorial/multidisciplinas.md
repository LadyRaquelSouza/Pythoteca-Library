# Multidisciplinas — arquitetura curricular inicial

Registro 28/11/2026. Estado: currículo editorial inicial; não catálogo distribuído, nem contrato de runtime. A auditoria do percurso principal está concluída (CI 46188697618). Esta frente complementa o ensino por disciplina, o percurso guiado e a revisão generalizada. Fonte de planejamento: intercambio.md, percurso-guiado.md e objetivos/capítulos consultados de 107–109, 204, 310, 503 e 403. Os demais recortes são propostas derivadas do inventário anterior, a verificar detalhadamente antes de escrever cada trilha. Não foi realizada nova consulta às apostilas nesta fase.

## Princípios

Uma Multidisciplina ensina uma interseção real entre pelo menos duas áreas: contém objetivos novos de conexão, explicações progressivas, exemplos e atividades autorais. Não repetir integralmente fundamentos dos módulos, não fazer rodízio aleatório de matérias, não confundir com banco transversal de recuperação. Cada trilha deve ter um problema condutor e explicitar o que se recupera, o que se aprende de novo e o que fica para depois. Os conhecimentos inéditos devem ser ensinados antes de serem cobrados. Consulta livre, progressão complementar opcional, conhecimentos equivalentes aceitos; não bloquear o percurso principal. Práticas executáveis opcionais até confirmação de suporte; Python permanece fora da produção imediata. Não pressupor Windows/Word disponível.

## Carteira inicial de trilhas

| Trilha | Prioridade | Aulas-base (conjunto da trilha) | Última etapa necessária na ordem guiada | Objetivo |
|---|---|---|---:|---|
| Do bit à imagem | Prioridade 1 | 107, 108, 109, 202, 203, 204, 304, 305, 307, 310, 501, 503, 403 | 7 | Explicar a cadeia entre representação numérica, campos RGB, estado visual, pixels e apresentação documental. |
| Da regra de negócio ao dado válido | Prioridade 2 | 202, 204, 205, 602, 603, 604, 605, 606, 607, 608 | 5 | Transformar requisitos em domínios, condições, identidade, invariantes e testes. |
| Do algoritmo ao programa em execução | Prioridade 3 | 101, 103, 104, 105, 106, 201, 202, 203, 204, 301, 302, 303, 401, 402 | 4 | Relacionar algoritmo, código Java, compilação, JVM e execução física sem equivalências simplistas. |
| Do dado ao documento | Prioridade 4 | 202, 204, 501, 503, 504, 505, 603, 606, 607, 608 | 6 | Transformar dados estruturados em documentos confiáveis e verificáveis. |
| Diagnóstico sem adivinhação | Núcleo inicial possível; extensão condicionada | 101, 102, 103, 106, 401, 402, 403 | 3 | Construir diagnóstico baseado em evidências e distinguir sintomas de causas. |
| Biblioteca de empréstimos | Projeto de síntese posterior | 204, 205, 303, 304, 305, 306, 307, 308, 309, 505, 607, 608, 610, 611, 612 | 7 | Integrar regras, modelagem, interfaces, testes e relatórios em um projeto coerente. |

Os conjuntos acima são referências globais, não pré-requisitos rígidos de cada unidade. A elegibilidade por unidade deve ser mais fina: uma parte inicial pode ser estudada antes de completar toda a trilha. Etapa indica somente a última aula-base na sequência oficial, não prazo nem obrigação.

### Do bit à imagem

**Aprendizagem adicional prevista:** Empacotamento posicional RRGGBB, recuperação de campos por quociente/resto, distinção RGB24 e ARGB32, estimativa de dados versus tamanho codificado.

**Limites:** Não exigir operações bit a bit, execução, edição de imagens ou teoria avançada de cor.

### Da regra de negócio ao dado válido

**Aprendizagem adicional prevista:** Matriz regra–validação–restrição–teste; contraexemplos de validações insuficientes; distinção entre validação local e garantia global.

**Limites:** Não exigir SGBD ou SQL executável; não ensinar concorrência avançada como já conhecida.

### Do algoritmo ao programa em execução

**Aprendizagem adicional prevista:** Camadas de representação e execução; rastreamento comparado de uma solução; classificação de falhas de compilação, execução e lógica.

**Limites:** Processos, escalonamento e interrupções ficam em extensão futura, ou introdução autoral explicitamente delimitada; não pressupor SO interno.

### Do dado ao documento

**Aprendizagem adicional prevista:** Contrato de campos, seleção e projeção, conferência de identidade, rastreabilidade da fonte e versão do relatório.

**Limites:** Mala direta fictícia; automação real e APIs de documentos ficam em extensão futura.

### Diagnóstico sem adivinhação

**Aprendizagem adicional prevista:** Hipótese, teste discriminante, observação antes/depois, critérios de decisão sobre upgrades.

**Limites:** Núcleo usa dados fictícios ou observação reversível; extensão de processos, memória virtual em SO, drivers e escalonamento após fundamentos.

### Biblioteca de empréstimos

**Aprendizagem adicional prevista:** Correspondência entre requisitos, estados de interface, operações de domínio, modelo relacional e critérios de aceitação.

**Limites:** Primeiro projeto conceitual; persistência, JDBC, concorrência e implementação executável condicionados aos conhecimentos e ferramentas disponíveis.

## Estrutura editorial das unidades

Cada unidade terá: título e problema condutor; disciplinas efetivamente mobilizadas; aulas-base e conhecimento necessário; objetivos verificáveis; recuperação breve; desenvolvimento de conteúdo novo autoral; exemplos resolvidos com raciocínio; atividade de aplicação com pistas, solução e critérios de aceitação; síntese e ligação com a próxima unidade; fontes acadêmicas quando efetivamente consultadas e distinção entre conteúdo da aula e complemento. Exercícios devem avaliar a conexão ensinada, não só conhecimento isolado. Trilha termina em aplicação integradora delimitada. Preferir autonomia por unidade; declarar dependência de unidade anterior quando real. Estimativas de duração, se usadas, são editoriais e não medidas.

## Produção e integração

Primeira trilha recomendada: Do bit à imagem, por ter fundamentos já apresentados, possibilidade de explicação independente de execução e conexão verificável com Arquitetura, Lógica, Java, TI e SO. Produzir inicialmente em documentos editoriais Markdown com nomes legíveis, fora de modules/ e catalog/. Slugs são nomes de trabalho, não IDs permanentes do leitor; não inventar valores de discipline nem schema de distribuição. Após validar conteúdo e alinhar contrato com Pythoteca-2, converter para formato próprio e integrar revisões sem duplicação. Não alterar manifesto v2. Projetos extensos não devem bloquear avanço. Próxima rodada: produzir primeira unidade da trilha piloto, revisar referências específicas e verificar os exemplos/cálculos.

## Critérios de conclusão da trilha

Objetivos novos claros e cobertos; pré-requisitos conferidos em fontes reais; nenhuma questão depende de conceito não ensinado; exemplos e cálculos conferidos; atividades originais com critérios e limites explícitos; revisão de coerência e privacidade; separação de implementação futura; avaliação editorial antes da conversão de formato. Não declarar eficácia pedagógica medida nem execução de código sem teste.


## Carteira ampliada — todas as sugestões aprovadas

A estudante solicitou expressamente preservar todas as possibilidades levantadas na revisão curricular, inclusive expansões futuras. Nenhuma sugestão será descartada por não integrar a primeira rodada. O planejamento abaixo amplia, não substitui, as seis trilhas originais. Os recortes e nomes são editoriais; a ordem de produção permanece ajustável.

| Núcleo | Iniciativa | Forma | Bases iniciais a conferir | Conteúdo de conexão |
|---|---|---|---|---|
| Representação digital | Do bit à imagem | Trilha piloto | 107–109,202–204,304,305,307,310,403,501,503 | Representações RGB, campos, interfaces e imagem |
| Representação digital | Do caractere ao arquivo | Trilha | 107,108,202,307,402,501,502 | ASCII, Unicode, UTF-8, unidades UTF-16, fontes, codificação e arquivos |
| Representação digital | Quando os números não são exatos | Trilha | 107,108,202–204,307,311,603,608 | Limites, sinal, overflow, precisão, arredondamento, dinheiro e integridade |
| Representação digital | Da lógica aos bits e circuitos | Trilha com fundamentos novos | 104,105,107,108,204 | Lógica proposicional, tabelas-verdade, portas, operações bit a bit e abstração de sinais |
| Desenvolvimento | Do algoritmo ao programa em execução | Trilha | Conforme carteira inicial | Código, compilação, JVM e execução |
| Desenvolvimento | Da decisão ao evento | Trilha | 201–205,303–309,311 | Estado, transições, cancelamento, validação e testes de sequências |
| Desenvolvimento | Do modelo aos objetos | Subtrilha autônoma | 303,308,603–605,607,609,610 | Identidade, referências, associações, multiplicidade e mapeamento sem equivalência automática |
| Dados e informação | Da regra de negócio ao dado válido | Trilha | Conforme carteira inicial | Requisitos, domínios, restrições e testes |
| Dados e informação | Do arquivo ao dado persistente | Trilha | 101,103,402,501,505,601,602,608,308 | Persistência, gravação, recuperação, backup, restauração, permissões e consistência |
| Dados e informação | Do dado ao documento | Trilha | Conforme carteira inicial | Seleção, projeção, campos, mesclagem, rastreabilidade |
| Experiência e suporte | Diagnóstico sem adivinhação | Trilha | Conforme carteira inicial | Hipóteses e testes discriminantes |
| Experiência e suporte | Interfaces que comunicam | Trilha | 304–306,308,310,401,403,502–504 | Contraste, hierarquia, foco, teclado, feedback, estrutura e acessibilidade |
| Experiência e suporte | Do projeto à entrega reproduzível | Subtrilha prática | 302,304,402,501,505 | Fontes, dependências, versões, estrutura de arquivos, documentação e teste de entrega |
| Projetos integradores | Biblioteca de empréstimos | Projeto de síntese | Conforme carteira inicial | Integração de requisitos, dados, interface e relatórios |

### Expansões preservadas, sem eliminação

- Do esquema ao armazenamento: Arquitetura + Modelagem; registros físicos, páginas, índices, cache e custo de acesso. Pré-requisitos de implementação física a verificar.
- Do sinal ao áudio digital: Arquitetura + SO; amostragem, quantização, canais, taxa, formatos e dispositivos. Ensinar fundamentos novos explicitamente.
- Segurança e privacidade no fluxo de dados: SO + TI + Modelagem; autenticação, autorização, minimização, permissões, proteção documental, cópias e recuperação. Começar por cenários fictícios e práticas reversíveis.
- Python + Arquitetura, Lógica, Java, Modelagem, SO e TI: manter todas as conexões de intercambio.md, incluindo comparação de linguagens, objetos, representação, arquivos, automação, SQLite e execução; aguardar retomada curricular de Python, sem ressuscitar as aulas legadas.
- Fundamentos internos de SO, persistência/JDBC, concorrência, automação documental e APIs: extensões condicionadas, não descartadas.

### Fronteiras para evitar duplicação

Do bit à imagem ensina representação e percurso da cor; Interfaces que comunicam usa isso para legibilidade, navegação e feedback. Da decisão ao evento ensina comportamento e estado; Do algoritmo ao programa em execução ensina camadas de execução. Da regra de negócio ao dado válido trata invariantes e restrições; Do modelo aos objetos trata correspondência de abstrações; Do arquivo ao dado persistente trata duração, gravação e recuperação; Do dado ao documento trata transformação e comunicação. Biblioteca de empréstimos aplica essas competências, sem reensinar todas elas. Do projeto à entrega reproduzível trata artefatos e ambiente, não teoria de execução. Temas de segurança aparecem como cautelas desde o início e ganham aprofundamento próprio posteriormente.

A carteira contém 14 iniciativas principais e quatro grupos de expansão acima (além de extensões técnicas condicionadas). A aprovação abrange todas; não fixa número de unidades, calendário nem contrato de distribuição. A primeira unidade da trilha piloto é produzida em arquivo editorial separado. Todas as demais permanecem no planejamento, não aulas prontas. 


## Primeira trilha concluída editorialmente

Do bit à imagem: seis unidades, 46 capítulos numerados, 33 exercícios avulsos e um projeto integrador em quatro entregas. [Auditoria editorial](multidisciplinas-bit-a-imagem-auditoria.md). Próxima prioridade: Da regra de negócio ao dado válido. Carteira ampliada integralmente preservada; integração técnica pendente.


## Segunda trilha em planejamento detalhado

[Da regra de negócio ao dado válido](multidisciplinas-regra-ao-dado.md): seis unidades propostas, cenário fictício de inscrições em oficinas, onze regras de trabalho e dependências verificadas no percurso oficial. A aula606 foi acrescentada como base de relações/tuplas, a conferir na produção. Próxima: unidade A. Nenhuma aula nova distribuída. CI da consolidação de Do bit à imagem aprovada (46229383242).


## Segunda trilha concluída editorialmente

Da regra de negócio ao dado válido: seis unidades, 48 capítulos, 44 exercícios avulsos e um projeto. [Auditoria editorial](multidisciplinas-regra-ao-dado-auditoria.md). Acumulado: 12 unidades, 94 capítulos, 77 exercícios e dois projetos. Próxima prioridade: Do algoritmo ao programa em execução. Integração técnica pendente; carteira preservada.


## Terceira trilha em planejamento detalhado

[Do algoritmo ao programa em execução](multidisciplinas-algoritmo-execucao.md): seis unidades propostas, cenário de classificação de soma, dependências verificadas. Bases adicionais 202,401,402 explicitadas. CI da consolidação da segunda trilha aprovada (46472270852). Próxima produção: A. Nenhum módulo distribuído alterado.


## Terceira trilha concluída editorialmente

[Do algoritmo ao programa em execução](multidisciplinas-algoritmo-execucao.md): seis unidades, 48 capítulos, 43 exercícios avulsos e um projeto. [Auditoria editorial](multidisciplinas-algoritmo-execucao-auditoria.md). Acumulado: 18 unidades, 142 capítulos, 120 exercícios e três projetos. Próxima prioridade: Do dado ao documento. Integração técnica pendente; carteira preservada.


## Quarta trilha em planejamento detalhado

[Do dado ao documento](multidisciplinas-dado-documento.md): seis unidades propostas, lote fictício de correspondências, contrato de campos, seleção, modelo parametrizado, mala direta e reconciliação. Dependências verificadas; Word 2016 PT-BR como referência acadêmica provisória, prática opcional. CI da auditoria da terceira trilha aprovada (46503743101). Próxima produção: A. Nenhum módulo distribuído alterado.


## Quarta trilha concluída editorialmente

[Do dado ao documento](multidisciplinas-dado-documento.md): seis unidades, 48 capítulos, 45 exercícios avulsos e um projeto. [Auditoria editorial](multidisciplinas-dado-documento-auditoria.md). Acumulado: 24 unidades, 190 capítulos, 165 exercícios e quatro projetos. Próxima prioridade: Diagnóstico sem adivinhação. Integração técnica pendente; carteira preservada.


## Quinta trilha em planejamento detalhado

[Diagnóstico sem adivinhação](multidisciplinas-diagnostico.md): seis unidades, metodologia de suporte, casos fictícios, segurança, testes discriminantes e reteste. Dependências verificadas; Windows como referência acadêmica e Linux/KDE como complemento opcional. CI da auditoria da quarta trilha aprovada (46543068453). Próxima produção: A. Manifesto e banco transversal inalterados.


## Quinta trilha concluída editorialmente

[Diagnóstico sem adivinhação](multidisciplinas-diagnostico.md): seis unidades, 48 capítulos, 49 exercícios avulsos e um projeto. [Auditoria editorial](multidisciplinas-diagnostico-auditoria.md). Acumulado: 30 unidades, 238 capítulos, 214 exercícios e cinco projetos. Próxima prioridade: Do caractere ao arquivo. Integração técnica pendente; carteira preservada.


## Sexta trilha em planejamento detalhado

[Do caractere ao arquivo](multidisciplinas-caractere-arquivo.md): seis unidades, ASCII, Unicode, UTF-8, UTF-16 em Java, glifos, formatos e diagnóstico de codificação. Dependências verificadas; prática externa opcional e preservação de originais. CI da auditoria da quinta trilha aprovada (46572783162). Próxima produção: A. Manifesto e banco transversal inalterados.


## Sexta trilha concluída editorialmente

[Do caractere ao arquivo](multidisciplinas-caractere-arquivo.md): seis unidades, 48 capítulos, 50 exercícios avulsos e um projeto. [Auditoria editorial](multidisciplinas-caractere-arquivo-auditoria.md). Acumulado: 36 unidades, 286 capítulos, 264 exercícios e seis projetos. Próxima prioridade: Quando os números não são exatos. Integração técnica pendente; carteira preservada.


## Sétima trilha em planejamento detalhado

[Quando os números não são exatos](multidisciplinas-numeros-exatos.md): seis unidades, complemento de dois, overflow, ponto flutuante, aritmética decimal, domínio e projeto de compras. Dependências verificadas; contrato monetário fictício explícito, prática opcional. CI da auditoria da sexta trilha aprovada (46640467955). Próxima produção: A. Manifesto e banco transversal preservados.


## Sétima trilha auditada editorialmente

[Quando os números não são exatos](multidisciplinas-numeros-exatos.md): seis unidades, 48 capítulos, 59 atividades avulsas e um projeto. [Auditoria editorial](multidisciplinas-numeros-exatos-auditoria.md). Acumulado: 42 unidades, 334 capítulos, 323 atividades e sete projetos. CI da consolidação pendente. Próxima prioridade: Da lógica aos bits e circuitos. Integração técnica pendente; carteira preservada.


## Oitava trilha em planejamento detalhado

[Da lógica aos bits e circuitos](multidisciplinas-logica-circuitos.md): seis unidades propostas, lógica proposicional, portas, máscaras, somadores, multiplexadores e ULA combinacional fictícia de quatro bits (L01). Bases 202 e 307 acrescentadas; Java opcional após etapa 5, percurso escrito até etapa 4. Dependências verificadas no percurso. CI da auditoria da sétima trilha aprovada (46651173854). Próxima produção: A. Manifestos e banco transversal preservados.


## Oitava trilha auditada editorialmente

[Da lógica aos bits e circuitos](multidisciplinas-logica-circuitos.md): seis unidades, 48 capítulos, 71 atividades avulsas e um projeto. [Auditoria editorial](multidisciplinas-logica-circuitos-auditoria.md). Acumulado: 48 unidades, 382 capítulos, 394 atividades e oito projetos. CI da consolidação pendente. Próxima prioridade: Da decisão ao evento. Integração técnica pendente; carteira preservada.


## Nona trilha em planejamento detalhado

[Da decisão ao evento](multidisciplinas-decisao-evento.md): seis unidades, sequência, estado, eventos Swing, validação, testes de comportamento e projeto E01 de reservas fictícias. Bases 201–205,303–309,311; etapas 3–7 conferidas no percurso. Entrega escrita suficiente, Java opcional. CI da auditoria da oitava aprovada (46659129862). Próxima produção A. Manifestos e banco transversal preservados.


## Nona trilha auditada editorialmente

[Da decisão ao evento](multidisciplinas-decisao-evento.md): seis unidades, 48 capítulos, 75 atividades avulsas e um projeto. [Auditoria editorial](multidisciplinas-decisao-evento-auditoria.md). Acumulado: 54 unidades, 430 capítulos, 469 atividades e nove projetos. CI da consolidação pendente. Próxima prioridade: Do modelo aos objetos. Integração técnica pendente; carteira preservada.


## Décima trilha em planejamento detalhado

[Do modelo aos objetos](multidisciplinas-modelo-objetos.md): seis unidades, entidades/classes, identidade/referências, cardinalidades, vínculos, integridade e projeto M01 de oficina fictícia. Bases 303,308,603–610; etapas 4–6 conferidas. Java opcional; entrega escrita suficiente. CI da nona auditoria aprovada (46674253528). Próxima produção A. Manifestos e runtime preservados.


## Décima trilha auditada editorialmente

[Do modelo aos objetos](multidisciplinas-modelo-objetos.md): seis unidades, 48 capítulos, 80 atividades avulsas, um projeto. [Auditoria](multidisciplinas-modelo-objetos-auditoria.md). Acumulado: dez trilhas, 60 unidades, 478 capítulos, 549 atividades avulsas e dez projetos. CI da consolidação pendente. Próxima prioridade: Do arquivo ao dado persistente. Integração técnica pendente.


## Validação automatizada transversal dos exemplos Java

[Relatório](multidisciplinas-validacao-java.md): 60 documentos, 22 fontes completas, 17 fragmentos excluídos, 19/19 pontos de entrada aprovados no CI 46724744024. Correções de evidência histórica registradas. Novo CI da consolidação pendente; não confundir compilação alvo 8 com JVM 8 real.


## Décima primeira trilha em planejamento

[Do arquivo ao dado persistente](multidisciplinas-dado-persistente.md): seis unidades, bases 101,103,303,307,308,402,501,505,601,602,608; etapas 2–6 conferidas. P01 inventário fictício, snapshot validado, gravação condicionada a substituição atômica, backup e restauração. Java opcional; CI Java e catálogo obrigatórios antes de merge. PR 65 incorporado após aprovação de ambos (46725236827, 46725236686). Próxima produção A.


## Pendência transversal de integração — revisão Java e Swing

Registro 01/12/2026, solicitação da estudante. Quando o ambiente de execução Java da Pythoteca 2 estiver implementado e suficientemente estabilizado, realizar revisão transversal de todos os conteúdos Java: aulas acadêmicas, exemplos, exercícios práticos quando produzidos, Multidisciplinas e projetos integradores. A solução provisória de compatibilidade/representação Swing deverá ser avaliada contra o comportamento efetivamente oferecido pelo ambiente; não pressupor equivalência com Swing desktop, NetBeans 8.2 ou JDK 8. Recuperar os contratos e limitações reais do runtime no momento da revisão, sem inventar capacidades atuais.

Escopo: inventariar dependências e APIs, compilação e execução, entrada/saída, organização de classes e arquivos, eventos, componentes, layouts, diálogos, foco e estado de interface, EDT quando aplicável, acesso a arquivos e persistência. Separar exemplos Java puro dos que exigem Swing, interface gráfica real ou recursos não disponíveis no ambiente interno. Conferir comportamento e critérios de aceitação nos modos efetivamente suportados, inclusive execução externa de referência quando necessária. Preservar objetivos acadêmicos e distinguir adaptações do ambiente interno de código Java/Swing convencional; não alterar exemplos corretos apenas para mascarar limitações do runtime. Se necessário, apresentar variante compatível explicitamente identificada ou indicar prática externa.

Critérios de conclusão: matriz de compatibilidade por atividade/exemplo, registro de divergências e decisões, testes reproduzíveis no runtime alvo e no Java de referência conforme aplicável, revisão de instruções e feedback ao estudante, atualização dos testes automatizados e documentação. O CI atual de extração Markdown e execução headless com alvo Java 8 é uma base de referência, não certificação de compatibilidade com o ambiente futuro. A revisão é pendência transversal obrigatória antes de considerar encerrada a integração dos conteúdos Java; não bloqueia a produção editorial atual nem autoriza alterar agora o runtime ou substituir Swing. Quando os exercícios práticos ainda pendentes forem produzidos, incluí-los no inventário.


## Décima primeira trilha auditada editorialmente

[Do arquivo ao dado persistente](multidisciplinas-dado-persistente.md): seis unidades, 48 capítulos, 106 atividades avulsas, um projeto. [Auditoria](multidisciplinas-dado-persistente-auditoria.md). Acumulado: onze trilhas, 66 unidades, 526 capítulos, 655 atividades avulsas e onze projetos. CI da consolidação pendente. Próxima prioridade proposta: Interfaces que comunicam; permanecem Do projeto à entrega reproduzível e Biblioteca de empréstimos na carteira principal. Integração técnica e revisão Java/Swing pendentes; expansões preservadas.


## Décima segunda trilha em planejamento detalhado

[Interfaces que comunicam](multidisciplinas-interfaces.md): seis unidades propostas, hierarquia visual, semântica dos controles, navegação/foco/escala, feedback, contraste e acessibilidade, projeto I01 de solicitação fictícia. Bases 304,305,306,308,310,401,403,502,503,504; etapas 4–7 conferidas. Escrita suficiente, Swing opcional; revisão futura de compatibilidade preservada. PR 73 incorporado após catálogo 46789898671 e Java 46789898745 aprovados. Próxima produção A após CI duplo do planejamento. Manifestos, runtime, banco transversal e expansões preservados.


## Décima segunda trilha auditada editorialmente

[Interfaces que comunicam](multidisciplinas-interfaces.md): seis unidades, 48 capítulos, 108 atividades avulsas e um projeto. [Auditoria](multidisciplinas-interfaces-auditoria.md). Acumulado: 12 trilhas, 72 unidades, 574 capítulos, 763 atividades avulsas e 12 projetos. CI da consolidação pendente. Próxima prioridade: Do projeto à entrega reproduzível; depois Biblioteca de empréstimos. Integração técnica e revisão Java/Swing pendentes, expansões preservadas.


## Décima terceira trilha em planejamento detalhado

[Do projeto à entrega reproduzível](multidisciplinas-entrega-reproduzivel.md): seis unidades propostas, anatomia do projeto, ambiente e dependências, construção e artefatos, documentação e distribuição, verificação independente e projeto R01. Bases 302,304,402,501,505; etapas 4–7 conferidas. Entrega escrita suficiente, Java externo opcional. PR 81 incorporado após CI duplo aprovado (46794677934 e 46794677939). Próxima produção A após CI duplo do planejamento. Preservadas integração futura, revisão Java/Swing, expansões, manifestos, runtime e banco transversal.


## Décima terceira trilha auditada editorialmente

[Do projeto à entrega reproduzível](multidisciplinas-entrega-reproduzivel.md): seis unidades, 48 capítulos, 108 atividades e um projeto. [Auditoria](multidisciplinas-entrega-reproduzivel-auditoria.md). Acumulado: 13 trilhas, 78 unidades, 622 capítulos, 871 atividades avulsas e 13 projetos. CI da consolidação pendente. Próxima prioridade: Biblioteca de empréstimos. Java 8 permanece referência curricular obrigatória; perfil moderno de CI não o substitui. Validação real JDK/JVM 8 e revisão Java/Swing no ambiente Pythoteca 2 estabilizado permanecem pendentes. Expansões preservadas.


## Décima quarta trilha em planejamento detalhado

[Biblioteca de empréstimos](multidisciplinas-biblioteca.md): seis unidades propostas na etapa 7, retomando as cinco entidades e R1–R11 da aula612, com contrato B01, fixture fictícia, sequência de referência, integração de requisitos/modelagem/objetos/interface/relatórios/testes e quatro entregas finais. Bases originais da carteira preservadas, escrita suficiente, Java 8 puro opcional condicionado à validação, Swing externo opcional; persistência, JDBC e concorrência real fora do núcleo. PR 89 incorporado após CI duplo aprovado (46875312630 e 46875312675). Próxima produção A após CI duplo do planejamento. Última iniciativa da carteira principal, sem encerrar expansões, integração técnica, revisão Java/Swing ou exercícios acadêmicos pendentes.


## Encerramento editorial da produção principal

[Biblioteca de empréstimos](multidisciplinas-biblioteca.md): seis unidades, 48 capítulos, 108 atividades, um projeto. [Auditoria B01](multidisciplinas-biblioteca-auditoria.md). PR 96 incorporado após CI duplo aprovado. [Consolidação geral da carteira](multidisciplinas-consolidacao.md): 14 trilhas, 84 unidades, 670 capítulos, 979 atividades avulsas e 14 projetos, inventário conferido nos arquivos reais. Este registro atualiza o estado histórico das seções anteriores; produção principal concluída, CI da consolidação pendente. Não equivale à distribuição no aplicativo. Integração técnica, revisão Java/Swing, validação JDK/JVM 8 real, exercícios acadêmicos futuros e todas as expansões preservados. Java 8 continua referência curricular obrigatória.
