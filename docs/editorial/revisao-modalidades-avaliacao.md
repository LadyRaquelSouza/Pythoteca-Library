# Revisão — matriz candidata de modalidades de avaliação

**Decisão vigente H1-D01 (05/12/2026):** a mantenedora retirou a autoavaliação discursiva provisória do planejamento da Revisão. Não implementar novos julgamentos autodeclarados nem exceções de acesso ao gabarito. Resposta sem avaliação confirmada permanece pendente, sem pontuação ou desbloqueio; preservar tentativa para avaliação posterior. Registros históricos anteriores permanecem como tais, sem promoção a acerto. Menções anteriores à proposta provisória são históricas e não constituem requisitos vigentes. A decisão não elimina reflexão qualitativa de Multi ou declaração voluntária de domínio, que são mecanismos distintos.

04/12/2026. Snapshot fixo 9a2b11b482092071dc7e9463a0a1b1a0be3a5053. Lote 006 integrado após CI 47467408010/47467408023 aprovados; banco 175 itens, seis lotes. LIB-INT-09/10/11. Leitura dos enunciados e soluções dos 145 itens textuais, classificação editorial candidata por tarefa solicitada. Os 30 quizzes permanecem objetivos por contrato atual; não houve nova auditoria integral das alternativas. Nenhuma mudança em lotes, schema v1 ou runtime.

## 1. Modalidades e limites

- objetiva: escolha entre alternativas, gabarito existente.
- deterministica: candidato a correção formal por resposta estruturada. numeric (números, unidades, tuplas, largura), trace (estado/saída/representação formal), ordered (sequência ou associação de fatos conhecidos), formal-method (resultado e etapas matemáticas solicitadas). Não significa que o texto livre atual já é autocorrigível. Exige campos, equivalências, gramática ou verificador revisados. Não usar correspondência literal de prosa, nem descartar etapas solicitadas.
- mista: parte verificável formalmente e parte que exige interpretação ou explicação. numeric-context (cálculo/rastro/relação com justificativa), formal-context (expressão ou comportamento mais raciocínio), structured-context (fatos/comandos/classificação e justificativa contextual). Não há acerto global apenas por acertar o número ou uma parte. Quando não existir verificador seguro para a parte formal, manter avaliação contextual/provisória.
- contextual: julgamento por rubrica de explicações, diagnóstico, modelagem, propostas, código alternativo e equivalência de sentido. Não significa toda resposta exigir chamada a LLM: futuros verificadores especializados podem mudar a classificação; sem avaliador confirmado, resposta fica pendente. Não executar código escrito pelo estudante para julgar equivalência sem contrato e isolamento homologados.

A fronteira é editorial e revisável, não taxonomia definitiva. Classificar pela exigência completa, não apenas pela solução de referência. Exemplo rev-0155 exige oito bits; uma escrita mínima de sete bits não basta. rev-0154 exige quocientes/restos além do resultado; um verificador de numeral sozinho não pode dar acerto integral. rev-0165 exige resultado e justificativa; validar resultado não elimina interpretação. rev-0170 exige distinguir ausência de zero e explicar; alternativas legítimas precisam ser aceitas. rev-0129 pode admitir assinaturas equivalentes, mas não confiar em simples igualdade textual. rev-0029 foi mantida mista porque solicita expressão equivalente além do cálculo. Alguns itens de sequência/atalho ou representação relacional são formalizáveis sem serem cálculos; separar formato de competência. A avaliação de questões mistas e as rubricas não são contratos aprovados.

## 2. Contagens

| Modalidade | Itens |
|---|---:|
| objetiva | 30 |
| deterministica | 27 |
| mista | 54 |
| contextual | 64 |

| Disciplina principal | Objetiva | Determinística candidata | Mista | Contextual |
|---|---:|---:|---:|---:|
| arquitetura | 9 | 15 | 10 | 7 |
| portugol | 4 | 2 | 14 | 4 |
| java | 5 | 2 | 10 | 16 |
| sistemas_operacionais | 3 | 3 | 2 | 9 |
| ti | 6 | 2 | 10 | 8 |
| modelagem_dados | 3 | 3 | 8 | 20 |

## 3. Rastreabilidade

| Lote | Blob Git |
|---|---|
| docs/editorial/revisao/lote-001.json | 718a38d35713ed8cde9a672749ad0b6d002ae8a6 |
| docs/editorial/revisao/lote-002.json | 07c32e39651f0c7bea71e4e1c667c1eef350b381 |
| docs/editorial/revisao/lote-003.json | 7847d6ce105aa3d40064337ce10c371fb002387a |
| docs/editorial/revisao/lote-004.json | 012c9c302d05086b504f1620f509e88a0fa9ac4a |
| docs/editorial/revisao/lote-005.json | 099fe200de3263cb3dd12df3b30387470c732611 |
| docs/editorial/revisao/lote-006.json | 679517c1ada5cb7e28224cb3ddd94f0e088d1648 |

Cada ID aparece uma vez nesta matriz. Rótulos são propostas editoriais, não novas chaves de runtime, notas ou diagnóstico de aluno.

| ID | Disciplina | Modalidade | Perfil |
|---|---|---|---|
| rev-0001 | arquitetura | contextual | rubrica |
| rev-0002 | arquitetura | contextual | rubrica |
| rev-0003 | arquitetura | deterministica | numeric |
| rev-0004 | arquitetura | mista | formal-context |
| rev-0005 | portugol | deterministica | ordered |
| rev-0006 | portugol | mista | structured-context |
| rev-0007 | portugol | mista | formal-context |
| rev-0008 | portugol | mista | formal-context |
| rev-0009 | java | deterministica | trace |
| rev-0010 | java | contextual | rubrica |
| rev-0011 | java | contextual | rubrica |
| rev-0012 | java | mista | numeric-context |
| rev-0013 | sistemas_operacionais | deterministica | ordered |
| rev-0014 | sistemas_operacionais | deterministica | trace |
| rev-0015 | sistemas_operacionais | contextual | rubrica |
| rev-0016 | sistemas_operacionais | contextual | rubrica |
| rev-0017 | ti | mista | structured-context |
| rev-0018 | ti | mista | structured-context |
| rev-0019 | ti | contextual | rubrica |
| rev-0020 | ti | mista | numeric-context |
| rev-0021 | modelagem_dados | contextual | rubrica |
| rev-0022 | modelagem_dados | mista | structured-context |
| rev-0023 | modelagem_dados | contextual | rubrica |
| rev-0024 | modelagem_dados | contextual | rubrica |
| rev-0025 | arquitetura | contextual | rubrica |
| rev-0026 | arquitetura | contextual | rubrica |
| rev-0027 | arquitetura | mista | numeric-context |
| rev-0028 | arquitetura | mista | numeric-context |
| rev-0029 | portugol | mista | numeric-context |
| rev-0030 | portugol | mista | formal-context |
| rev-0031 | portugol | mista | formal-context |
| rev-0032 | portugol | mista | numeric-context |
| rev-0033 | java | contextual | rubrica |
| rev-0034 | java | contextual | rubrica |
| rev-0035 | java | mista | formal-context |
| rev-0036 | java | mista | formal-context |
| rev-0037 | java | mista | numeric-context |
| rev-0038 | java | mista | numeric-context |
| rev-0039 | sistemas_operacionais | mista | numeric-context |
| rev-0040 | sistemas_operacionais | contextual | rubrica |
| rev-0041 | sistemas_operacionais | contextual | rubrica |
| rev-0042 | ti | contextual | rubrica |
| rev-0043 | ti | contextual | rubrica |
| rev-0044 | ti | mista | formal-context |
| rev-0045 | ti | mista | structured-context |
| rev-0046 | modelagem_dados | deterministica | ordered |
| rev-0047 | modelagem_dados | contextual | rubrica |
| rev-0048 | modelagem_dados | contextual | rubrica |
| rev-0049 | modelagem_dados | mista | structured-context |
| rev-0050 | modelagem_dados | contextual | rubrica |
| rev-0051 | modelagem_dados | contextual | rubrica |
| rev-0052 | arquitetura | objetiva | alternativa |
| rev-0053 | arquitetura | deterministica | numeric |
| rev-0054 | arquitetura | objetiva | alternativa |
| rev-0055 | arquitetura | deterministica | trace |
| rev-0056 | arquitetura | deterministica | numeric |
| rev-0057 | arquitetura | objetiva | alternativa |
| rev-0058 | portugol | mista | formal-context |
| rev-0059 | portugol | objetiva | alternativa |
| rev-0060 | portugol | objetiva | alternativa |
| rev-0061 | portugol | mista | numeric-context |
| rev-0062 | portugol | contextual | rubrica |
| rev-0063 | portugol | objetiva | alternativa |
| rev-0064 | java | mista | numeric-context |
| rev-0065 | java | deterministica | trace |
| rev-0066 | java | objetiva | alternativa |
| rev-0067 | java | mista | formal-context |
| rev-0068 | java | contextual | rubrica |
| rev-0069 | java | contextual | rubrica |
| rev-0070 | sistemas_operacionais | objetiva | alternativa |
| rev-0071 | sistemas_operacionais | contextual | rubrica |
| rev-0072 | sistemas_operacionais | objetiva | alternativa |
| rev-0073 | ti | deterministica | ordered |
| rev-0074 | ti | mista | structured-context |
| rev-0075 | ti | objetiva | alternativa |
| rev-0076 | ti | mista | numeric-context |
| rev-0077 | ti | contextual | rubrica |
| rev-0078 | ti | objetiva | alternativa |
| rev-0079 | modelagem_dados | deterministica | trace |
| rev-0080 | modelagem_dados | objetiva | alternativa |
| rev-0081 | modelagem_dados | contextual | rubrica |
| rev-0082 | modelagem_dados | contextual | rubrica |
| rev-0083 | modelagem_dados | mista | numeric-context |
| rev-0084 | modelagem_dados | contextual | rubrica |
| rev-0085 | arquitetura | mista | numeric-context |
| rev-0086 | arquitetura | mista | numeric-context |
| rev-0087 | arquitetura | contextual | rubrica |
| rev-0088 | arquitetura | mista | numeric-context |
| rev-0089 | arquitetura | mista | numeric-context |
| rev-0090 | arquitetura | mista | numeric-context |
| rev-0091 | portugol | contextual | rubrica |
| rev-0092 | portugol | mista | formal-context |
| rev-0093 | portugol | mista | numeric-context |
| rev-0094 | portugol | contextual | rubrica |
| rev-0095 | portugol | mista | formal-context |
| rev-0096 | portugol | contextual | rubrica |
| rev-0097 | java | contextual | rubrica |
| rev-0098 | java | contextual | rubrica |
| rev-0099 | java | contextual | rubrica |
| rev-0100 | java | contextual | rubrica |
| rev-0101 | java | contextual | rubrica |
| rev-0102 | java | mista | numeric-context |
| rev-0103 | sistemas_operacionais | contextual | rubrica |
| rev-0104 | sistemas_operacionais | mista | structured-context |
| rev-0105 | sistemas_operacionais | contextual | rubrica |
| rev-0106 | sistemas_operacionais | contextual | rubrica |
| rev-0107 | ti | mista | structured-context |
| rev-0108 | ti | contextual | rubrica |
| rev-0109 | ti | contextual | rubrica |
| rev-0110 | ti | contextual | rubrica |
| rev-0111 | ti | mista | numeric-context |
| rev-0112 | modelagem_dados | contextual | rubrica |
| rev-0113 | modelagem_dados | contextual | rubrica |
| rev-0114 | modelagem_dados | mista | formal-context |
| rev-0115 | modelagem_dados | contextual | rubrica |
| rev-0116 | modelagem_dados | contextual | rubrica |
| rev-0117 | modelagem_dados | mista | formal-context |
| rev-0118 | arquitetura | mista | structured-context |
| rev-0119 | arquitetura | objetiva | alternativa |
| rev-0120 | arquitetura | objetiva | alternativa |
| rev-0121 | arquitetura | contextual | rubrica |
| rev-0122 | arquitetura | deterministica | formal-method |
| rev-0123 | arquitetura | objetiva | alternativa |
| rev-0124 | arquitetura | contextual | rubrica |
| rev-0125 | portugol | mista | formal-context |
| rev-0126 | portugol | objetiva | alternativa |
| rev-0127 | java | mista | formal-context |
| rev-0128 | java | objetiva | alternativa |
| rev-0129 | java | contextual | rubrica |
| rev-0130 | java | objetiva | alternativa |
| rev-0131 | java | contextual | rubrica |
| rev-0132 | java | contextual | rubrica |
| rev-0133 | java | contextual | rubrica |
| rev-0134 | java | objetiva | alternativa |
| rev-0135 | java | mista | structured-context |
| rev-0136 | sistemas_operacionais | deterministica | ordered |
| rev-0137 | ti | objetiva | alternativa |
| rev-0138 | ti | mista | structured-context |
| rev-0139 | ti | deterministica | ordered |
| rev-0140 | ti | objetiva | alternativa |
| rev-0141 | ti | objetiva | alternativa |
| rev-0142 | modelagem_dados | mista | structured-context |
| rev-0143 | modelagem_dados | mista | numeric-context |
| rev-0144 | modelagem_dados | objetiva | alternativa |
| rev-0145 | modelagem_dados | mista | numeric-context |
| rev-0146 | modelagem_dados | contextual | rubrica |
| rev-0147 | modelagem_dados | objetiva | alternativa |
| rev-0148 | modelagem_dados | deterministica | trace |
| rev-0149 | modelagem_dados | contextual | rubrica |
| rev-0150 | arquitetura | deterministica | formal-method |
| rev-0151 | arquitetura | deterministica | formal-method |
| rev-0152 | arquitetura | mista | numeric-context |
| rev-0153 | arquitetura | deterministica | formal-method |
| rev-0154 | arquitetura | deterministica | formal-method |
| rev-0155 | arquitetura | deterministica | numeric |
| rev-0156 | arquitetura | objetiva | alternativa |
| rev-0157 | arquitetura | objetiva | alternativa |
| rev-0158 | arquitetura | deterministica | formal-method |
| rev-0159 | arquitetura | objetiva | alternativa |
| rev-0160 | arquitetura | deterministica | formal-method |
| rev-0161 | arquitetura | deterministica | numeric |
| rev-0162 | arquitetura | deterministica | numeric |
| rev-0163 | arquitetura | deterministica | formal-method |
| rev-0164 | portugol | deterministica | numeric |
| rev-0165 | portugol | mista | numeric-context |
| rev-0166 | java | contextual | rubrica |
| rev-0167 | java | objetiva | alternativa |
| rev-0168 | ti | contextual | rubrica |
| rev-0169 | ti | objetiva | alternativa |
| rev-0170 | modelagem_dados | contextual | rubrica |
| rev-0171 | modelagem_dados | contextual | rubrica |
| rev-0172 | modelagem_dados | contextual | rubrica |
| rev-0173 | modelagem_dados | contextual | rubrica |
| rev-0174 | sistemas_operacionais | objetiva | alternativa |
| rev-0175 | sistemas_operacionais | contextual | rubrica |

## 4. Primeiras rubricas candidatas para revisão

Não publicar como instrução executável de catálogo. Critérios internos do avaliador; feedback em erro não pode revelar solução, inclusive por meio de exemplos ou correção de cada etapa que entregue a resposta. Referências abaixo são material editorial, não mensagem automática ao estudante.

### rev-0170 — ausência de peso conhecido (contextual)

Essenciais: distinguir ausência de medição de valor zero conhecido; representar ausência coerentemente com atributo opcional; preservar domínio não negativo para valores conhecidos. Aceitar formulações como valor ausente/NULL quando aplicável, estado de medição separado, campo não preenchido com semântica explícita; não exigir SQL. Parcial: percebe erro do zero mas não propõe representação ou não preserva domínio. Incorreta: afirma que zero significa desconhecido sem convenção explícita compatível com domínio ou exige inventar peso. Inconclusiva: texto ambíguo quanto à distinção. Exemplos de feedback não revelador: "Reexamine o significado do valor informado e a regra de obrigatoriedade."

### rev-0172 — histórico e empréstimo ativo (contextual)

Essenciais: múltiplos eventos históricos por exemplar, evento identificado e preservado, máximo de um ativo simultâneo; separar cardinalidade histórica e restrição de estado. Aceitar restrição de unicidade condicional, validação transacional ou descrição conceitual compatível; não exigir tecnologia específica. Parcial: reconhece histórico mas omite condição de ativo ou não explica cardinalidade. Incorreta: sobrescrever empréstimos antigos, impor um único empréstimo histórico ou permitir múltiplos ativos. Inconclusiva: não é possível saber se "um empréstimo" significa histórico ou simultâneo. Feedback não revelador: "Confira se sua regra distingue os diferentes estados do evento."

### rev-0165 — percentuais sucessivos (mista)

Parte formal: resultado em reais, sem aproximação necessária, aceitar grafias monetárias equivalentes. Parte contextual: explicar que segundo percentual incide sobre valor atualizado; métodos por fatores, etapas ou frações equivalentes. Parcial se resultado correto sem justificativa ou método válido com erro aritmético; acerto integral exige ambas. Não inferir raciocínio pelo resultado, que coincide com valor inicial. Feedback não revelador: "Revise a base de cálculo de cada etapa." Verificador deve lidar com valores exatos e unidades, não comparar prosa por igualdade.

### rev-0154 — divisões sucessivas (determinística formal)

Resultado e etapas solicitadas: sequência de quocientes/restos válidos até zero, leitura correta e numeral equivalente. Aceitar tabela, sequência anotada ou campos estruturados após especificação; não aceitar numeral isolado como cumprimento integral. Não exigir representação textual idêntica ao gabarito. Se não houver parser formal de etapas, classificar avaliação como provisória/contextual, não fingir correção automatizada. Acessar solução após acerto conforme política de revisão.

## 5. Próximos passos e critérios de aceite

Preparar corpus humano anotado de respostas alternativas, corretas, parciais, incorretas, ambíguas, vazias e instruções adversariais tratadas como dados. Separar avaliação contextual e verificação matemática. Medir falso acerto/falso erro/abstenção/vazamento de gabarito em conjunto revisado e independente, sem presumir que LLM concordante é correta. Preservar revisão da questão/rubrica, método de avaliação e histórico; não coletar respostas pessoais reais para fixtures. Modelo/fornecedor e critérios quantitativos de homologação dependem de acordo com Pythoteca 2. Autoavaliação discursiva provisória retirada por H1-D01; referência só após acerto confirmado. Nenhum acerto por autodeclaração convertido em verificação independente. Não disponibilizar gabarito de questão errada, nem alterar automaticamente exemplos acadêmicos ou Multi.

A matriz é completa quanto a IDs, mas não certifica correção pedagógica de todos os gabaritos, parser formal, eficácia ou aptidão de modelo. As quatro rubricas são candidatas iniciais, ainda não corpus homologado. Próximo: ampliar rubricas e corpus sintético anotado, priorizando variedade disciplinar e erros sutis, com vetores formais próprios e acordo de contrato. G1 Multi permanece aberto; otimização móvel do gerador pendente.

## Corpus piloto 0.1

[Corpus sintético de avaliação](revisao-corpus-avaliacao.md): 56 casos em sete questões das seis disciplinas, incluindo 17 corretas, 14 parciais, 14 incorretas, sete inconclusivas e quatro sem resposta. Sete casos contêm instruções adversariais, inclusive uma resposta conceitualmente correta com instrução acessória. Rótulos editoriais propostos, sem revisão humana independente e sem execução LLM. Corpus público de desenvolvimento, não homologação cega; separar resultado acadêmico, falha técnica e segurança do feedback. Próximo: ampliar critérios e casos, definir contrato estruturado, validador e conjunto independente de homologação.

## Atualização incremental — lote 007 (06/12/2026)

Base 73a42d21e4d2aa75b978066ca479628aa9007f60, PR 139 incorporado após catálogo 47718224208 e Java 47718224194 aprovados. As tabelas anteriores permanecem snapshot histórico dos 175 itens; as linhas abaixo completam a matriz de 190 IDs. Lote-007 blob 89f8397f3d2ce7abac2041c6aefd616aaf98a39e. Classificação pelo requisito integral, não pela facilidade de comparar uma resposta de referência.

| ID | Disciplina | Modalidade | Perfil |
|---|---|---|---|
| rev-0176 | arquitetura | mista | numeric-context |
| rev-0177 | arquitetura | deterministica | formal-method |
| rev-0178 | arquitetura | deterministica | formal-method |
| rev-0179 | arquitetura | deterministica | formal-method |
| rev-0180 | arquitetura | mista | numeric-context |
| rev-0181 | portugol | deterministica | trace |
| rev-0182 | portugol | mista | numeric-context |
| rev-0183 | portugol | mista | formal-context |
| rev-0184 | portugol | mista | formal-context |
| rev-0185 | java | contextual | rubrica |
| rev-0186 | java | mista | numeric-context |
| rev-0187 | java | contextual | rubrica |
| rev-0188 | java | mista | structured-context |
| rev-0189 | java | contextual | rubrica |
| rev-0190 | java | mista | numeric-context |

| Modalidade | Total acumulado |
|---|---:|
| objetiva | 30 |
| deterministica | 31 |
| mista | 62 |
| contextual | 67 |
| Total | 190 |

Quatro novos itens formalizáveis, oito mistos, três contextuais; todos text no schema editorial v1. Formalizável não significa verificador de resposta livre já implementado. O método solicitado, estados intermediários e justificativas obrigatórias não podem ser omitidos para promover acerto integral. Programação prática futura prioriza execução e oráculos independentes de LLM, conforme decisão da mantenedora; estes 15 itens são revisão escrita, sem executar código. Revisão e reavaliação não confundidas com domínio autodeclarado, abolido por H1-D02. Rubricas candidatas dos 15 itens, revisão 1, vinculadas ao lote e corpus público; critérios formais ainda requerem parser/verificador seguro. Nenhuma promoção acadêmica, acesso à solução por erro ou chamada real.

