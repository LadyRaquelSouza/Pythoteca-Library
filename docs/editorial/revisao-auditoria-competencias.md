# Auditoria inicial e mapa candidato de competências do banco de revisão

04/12/2026. Fonte fixada: ce9edc0ff65a0dd3403a835a5641b369cef78962. Revisão de metadados dos 149 itens (título, família, módulos, objetivo, formato, dificuldade e foco); leitura integral dos enunciados, soluções e explicações dos 14 itens associados a 107–109. Não é auditoria semântica integral dos 149 gabaritos ou certificação de cobertura de apostilas. Nenhuma questão modificada. PRs Library 106 e Pythoteca-2 108 incorporados após CI duplo/ARCH aprovado.

## Fontes imutáveis

| Lote | Blob Git |
|---|---|
| docs/editorial/revisao/lote-001.json | 718a38d35713ed8cde9a672749ad0b6d002ae8a6 |
| docs/editorial/revisao/lote-002.json | 07c32e39651f0c7bea71e4e1c667c1eef350b381 |
| docs/editorial/revisao/lote-003.json | 7847d6ce105aa3d40064337ce10c371fb002387a |
| docs/editorial/revisao/lote-004.json | 012c9c302d05086b504f1620f509e88a0fa9ac4a |
| docs/editorial/revisao/lote-005.json | 099fe200de3263cb3dd12df3b30387470c732611 |

149 IDs únicos, 125 textos, 24 quizzes, 57 integrações de disciplinas, dificuldades 1/2/3: 18/86/45. 128 famílias: 108 unitárias, 19 com dois itens e uma com três. Nenhum título ou prompt duplicado após normalização simples de espaços e caixa; isso não prova ausência de equivalência semântica. A fragmentação das famílias limita o uso direto como mapa de competências, mas não implica questão ruim. Preservar IDs/famílias atuais, mapear agregados em camada editorial separada. Não atribuir domínio nem déficit com base na contagem de questões.

## Mapa inicial — agrupamentos de foco

Agrupamentos candidatos mais amplos que family; cada questão aparece uma vez por foco principal para inventário, não para inferência exclusiva de competência. Integrações podem exercer objetivos secundários; futura anotação por competência e evidência será muitos-para-muitos e revisada por enunciado/rubrica. As chaves abaixo são rótulos editoriais provisórios, não IDs de runtime. Não alterar schema v1.

| Foco | Agrupamento | Quantidade | IDs rev- (sufixos) |
|---|---|---:|---|
| arquitetura | arq-fluxo-hardware | 4 | 0001, 0002, 0118, 0119 |
| arquitetura | arq-memoria-desempenho | 6 | 0025, 0052, 0057, 0085, 0087, 0121 |
| arquitetura | arq-programa-execucao | 6 | 0026, 0027, 0055, 0090, 0120, 0124 |
| arquitetura | arq-enderecamento-transmissao | 3 | 0003, 0053, 0089 |
| arquitetura | arq-bases | 5 | 0028, 0054, 0088, 0122, 0123 |
| arquitetura | arq-rgb-imagem | 3 | 0004, 0056, 0086 |
| portugol | log-sequencia | 2 | 0005, 0091 |
| portugol | log-tipos | 5 | 0006, 0032, 0063, 0096, 0125 |
| portugol | log-aritmetica | 3 | 0029, 0061, 0093 |
| portugol | log-condicoes | 8 | 0007, 0030, 0058, 0059, 0060, 0092, 0095, 0126 |
| portugol | log-escolha | 4 | 0008, 0031, 0062, 0094 |
| java | java-execucao-metodos | 3 | 0009, 0097, 0098 |
| java | java-objetos-estado | 3 | 0010, 0064, 0127 |
| java | java-componentes-eventos | 6 | 0033, 0034, 0065, 0099, 0128, 0129 |
| java | java-dialogos | 3 | 0035, 0066, 0100 |
| java | java-conversao-validacao | 4 | 0011, 0067, 0130, 0131 |
| java | java-selecao-restauracao | 5 | 0036, 0068, 0101, 0132, 0133 |
| java | java-cores | 3 | 0037, 0134, 0135 |
| java | java-acumuladores | 4 | 0012, 0038, 0069, 0102 |
| sistemas_operacionais | so-janelas | 5 | 0013, 0040, 0070, 0104, 0136 |
| sistemas_operacionais | so-arquivos | 6 | 0014, 0016, 0041, 0071, 0103, 0106 |
| sistemas_operacionais | so-dispositivos | 4 | 0015, 0039, 0072, 0105 |
| ti | ti-arquivo-edicao | 13 | 0017, 0018, 0042, 0045, 0073, 0074, 0075, 0107, 0137, 0138, 0139, 0140, 0141 |
| ti | ti-estrutura-documental | 6 | 0019, 0043, 0076, 0077, 0109, 0110 |
| ti | ti-mesclagem-impressao | 5 | 0020, 0044, 0078, 0108, 0111 |
| modelagem_dados | md-significado-requisitos | 4 | 0021, 0046, 0112, 0113 |
| modelagem_dados | md-relacionamentos | 5 | 0022, 0047, 0079, 0142, 0143 |
| modelagem_dados | md-identidade-integridade | 6 | 0023, 0048, 0080, 0084, 0114, 0149 |
| modelagem_dados | md-especializacao | 4 | 0049, 0081, 0147, 0148 |
| modelagem_dados | md-transformacao-normalizacao | 6 | 0024, 0050, 0082, 0083, 0115, 0116 |
| modelagem_dados | md-operacoes-relacionais | 3 | 0144, 0145, 0146 |
| modelagem_dados | md-projetos-regras | 2 | 0051, 0117 |

## Cobertura por módulo

Associadas = qualquer referência em modules; exclusivas = modules contém somente aquela aula (não equivale a todas as questões elegíveis em estudo isolado da disciplina). Todos os 45 módulos referenciados, quatro sem questão exclusiva de uma única aula: 302,503,603,612. Isso não significa ausência de revisão nem exige eliminar integrações. Priorizar oportunidades autônomas e objetivos específicos, respeitando pré-requisitos.

| Aula | Associadas | Exclusivas |
|---|---:|---:|
| aula101 | 3 | 1 |
| aula102 | 3 | 2 |
| aula103 | 7 | 1 |
| aula104 | 3 | 2 |
| aula105 | 4 | 1 |
| aula106 | 4 | 1 |
| aula107 | 3 | 1 |
| aula108 | 4 | 3 |
| aula109 | 7 | 1 |
| aula201 | 3 | 1 |
| aula202 | 5 | 1 |
| aula203 | 8 | 2 |
| aula204 | 15 | 5 |
| aula205 | 4 | 2 |
| aula301 | 3 | 1 |
| aula302 | 4 | 0 |
| aula303 | 4 | 2 |
| aula304 | 3 | 1 |
| aula305 | 4 | 3 |
| aula306 | 3 | 2 |
| aula307 | 4 | 3 |
| aula308 | 3 | 1 |
| aula309 | 3 | 1 |
| aula310 | 4 | 1 |
| aula311 | 6 | 2 |
| aula401 | 6 | 4 |
| aula402 | 12 | 2 |
| aula403 | 5 | 1 |
| aula501 | 11 | 5 |
| aula502 | 8 | 6 |
| aula503 | 8 | 0 |
| aula504 | 5 | 2 |
| aula505 | 7 | 1 |
| aula601 | 4 | 1 |
| aula602 | 3 | 1 |
| aula603 | 4 | 0 |
| aula604 | 3 | 3 |
| aula605 | 3 | 2 |
| aula606 | 7 | 3 |
| aula607 | 5 | 1 |
| aula608 | 5 | 2 |
| aula609 | 4 | 4 |
| aula610 | 3 | 1 |
| aula611 | 3 | 2 |
| aula612 | 3 | 0 |

## Conversões e representações: auditoria focal

14 itens associados a 107–109; 3/4/7 por módulo, sem sobreposição entre esses três conjuntos neste snapshot. Nem todos são exercícios de conversão: vários tratam de RGB, tipos, domínio, imagem e endereçamento. rev-0122 diagnostica inversão dos restos; rev-0123 zeros internos; rev-0054 fronteira de largura; rev-0028 ambiguidade de base (inclui exemplo octal); rev-0032 numeral versus identificador; rev-0003 endereço máximo; rev-0037 conversão de canal em contexto Java; rev-0088 domínio textual hexadecimal, não treino direto de conversão. Os demais 0004,0039,0056,0086,0113,0135 exercitam validação, ordem, imagem ou domínio RGB. Não há família de treino direto extensivo 2→10 e 10→2 neste banco. Não remover exemplos octais existentes; expansão regular de octal continua condicionada ao estudo. Fontes curriculares 107–109 consultadas na rodada anterior; hexadecimal complementar, não afirmar que conversão geral foi exigida em aula. A revisão focal identificou respostas de referência coerentes nos 14 itens quanto aos cálculos e conceitos centrais; não é execução Java/Portugol nem validação de todas as alternativas de quiz.

| Competência candidata | Evidência atual | Lacuna/prioridade |
|---|---|---|
| Valor posicional e símbolos | 0028,0032,0088 | distinguir numeral inválido, base ambígua, igualdade de valor e largura |
| Binário→decimal | 0032,0122 (conferência inversa),0054 em contexto | treino direto por pesos, zeros internos e fronteiras |
| Decimal→binário | 0122,0123,0037,0003 | prática direta por seleção e divisões, método inverso |
| Largura sem sinal | 0003,0054,0004,0113,0135 | zero, potências e vizinhos, largura mínima/fixa |
| Hexadecimal | 0088 (domínio), módulo 107 exemplos e 109 agrupamento | 16→10, 2↔16; 10→16 com explicação complementar explícita |
| Transferência RGB/imagem | 0004,0037,0039,0056,0086,0113,0135 | conservar questões contextuais, não substituir por cálculo puro |

## Próximos incrementos

1. Especificar protótipo editorial reutilizável de famílias aferíveis, inicialmente conversões inteiras não negativas 2↔10; hexadecimal como perfil complementar, sem misturar sinal/frações. Definir domínio, identidade canônica, equivalência/zeros/largura, entradas inválidas, oráculo independente, esgotamento e ausência de revelação após erro. Sem código recebido do catálogo, schema ou runtime definitivo. Testes exaustivos em faixa pequena e fronteiras maiores. Geradores não substituem questões conceituais.
2. Preparar lote 006 estático com recuperação direta e diagnóstico de bases, oportunidades autônomas em módulos sem exclusivos conforme conteúdo, e variantes de competências pouco representadas. Não impor número arbitrário; revisar fontes, soluções e alternativas, preservar elegibilidade e IDs. Separar treino repetitivo legítimo de ampliação de competência. Não criar exercícios acadêmicos práticos reservados à mantenedora.
3. Refinar mapa em competências granulares por questão, papel de objetivo principal/secundário, evidência observável e lacunas; validar com rubricas antes de alimentar seleção ou diagnóstico. Começar pelas bases e por um subconjunto discursivo com respostas alternativas. 125 textos não equivalem a 125 questões que necessitam LLM: classificar objetivamente aferíveis, mistas e abertas após leitura integral.
4. Preparar corpus de avaliação LLM com respostas alternativas, parciais, incorretas e inconclusivas, injeção como dado, critérios e oráculos humanos. Autoavaliação provisória preservada; acesso ao gabarito ainda requer decisão explícita, sem exceção presumida. Prioridade de lançamento LLM mantida, sem fornecedor escolhido. G1 Multi continua aberto; trabalho editorial independente.

Limites: agrupamento manual inicial pelo objetivo e foco; não taxonomia certificada, sem análise integral de apostilas originais nesta rodada, sem validação de eficácia, execução ou diagnóstico de estudante. Nenhum banco, código ou manifesto alterado.
