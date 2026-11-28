# Multidisciplinas — arquitetura curricular inicial

Registro 28/11/2026. Estado: currículo editorial inicial; não catálogo distribuído, nem contrato de runtime. A auditoria do percurso principal está concluída (CI 46188697618). Esta frente complementa o ensino por disciplina, o percurso guiado e a revisão generalizada. Fonte de planejamento: intercambio.md, percurso-guiado.md e objetivos/capítulos consultados de 107–109, 204, 310, 503 e 403. Os demais recortes são propostas derivadas do inventário anterior, a verificar detalhadamente antes de escrever cada trilha. Não foi realizada nova consulta às apostilas nesta fase.

## Princípios

Uma Multidisciplina ensina uma interseção real entre pelo menos duas áreas: contém objetivos novos de conexão, explicações progressivas, exemplos e atividades autorais. Não repetir integralmente fundamentos dos módulos, não fazer rodízio aleatório de matérias, não confundir com banco transversal de recuperação. Cada trilha deve ter um problema condutor e explicitar o que se recupera, o que se aprende de novo e o que fica para depois. Os conhecimentos inéditos devem ser ensinados antes de serem cobrados. Consulta livre, progressão complementar opcional, conhecimentos equivalentes aceitos; não bloquear o percurso principal. Práticas executáveis opcionais até confirmação de suporte; Python permanece fora da produção imediata. Não pressupor Windows/Word disponível.

## Carteira inicial de trilhas

| Trilha | Prioridade | Aulas-base (conjunto da trilha) | Última etapa necessária na ordem guiada | Objetivo |
|---|---|---|---:|---|
| Do bit à imagem | Prioridade 1 | 107, 108, 109, 203, 204, 307, 310, 503, 403 | 7 | Explicar a cadeia entre representação numérica, campos RGB, estado visual, pixels e apresentação documental. |
| Da regra de negócio ao dado válido | Prioridade 2 | 202, 204, 205, 602, 603, 604, 605, 607, 608 | 5 | Transformar requisitos em domínios, condições, identidade, invariantes e testes. |
| Do algoritmo ao programa em execução | Prioridade 3 | 101, 103, 104, 105, 106, 201, 203, 204, 301, 302, 303 | 4 | Relacionar algoritmo, código Java, compilação, JVM e execução física sem equivalências simplistas. |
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
