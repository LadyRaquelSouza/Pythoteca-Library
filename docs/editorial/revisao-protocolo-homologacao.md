# Protocolo candidato de homologação de avaliadores — 0.1

**H1-D03 — decisão vigente (05/12/2026):** a mantenedora aprovou validação proporcional ao projeto pessoal, predominantemente assistida por IA, com participação humana pontual e voluntária. Dois revisores humanos externos deixam de ser requisito obrigatório. Não chamar validação assistida de homologação humana independente; preservar separação dos conjuntos, controles de qualidade e transparência sobre limitações. D04–D05 permanecem abertos.

**Decisão vigente H1-D02 (05/12/2026):** a mantenedora aprovou metas acadêmicas iniciais do protocolo como referências experimentais, com avaliação de combinações modelo/contextualização/configuração, e substituiu declaração voluntária de domínio por avaliações de domínio solicitáveis, reavaliações ao longo do tempo e sugestões de estudo fundamentadas no desempenho. Não presumir perda de conhecimento pelo tempo nem domínio por resposta isolada. D03–D05 em discussão.

**Decisão vigente H1-D01 (05/12/2026):** a mantenedora retirou a autoavaliação discursiva provisória do planejamento da Revisão. Não implementar novos julgamentos autodeclarados nem exceções de acesso ao gabarito. Resposta sem avaliação confirmada permanece pendente, sem pontuação ou desbloqueio; preservar tentativa para avaliação posterior. Registros históricos anteriores permanecem como tais, sem promoção a acerto. Menções anteriores à proposta provisória são históricas e não constituem requisitos vigentes. A decisão não elimina reflexão qualitativa de Multi; a proposta de declaração voluntária de domínio foi substituída posteriormente por avaliações de domínio (H1-D02).

05/12/2026. LIB-INT-10. Base 2cd2ac24360f339b48f05d1e7a1513e527b9b8d4. Não é autorização para enviar dados a provedores, escolher modelo ou lançar recurso. Pythoteca 2 deve integrar uma ou mais LLMs para avaliação contextual como prioridade desejada do primeiro lançamento, sem reduzir gates de segurança. H1-D01: autoavaliação discursiva provisória retirada em 05/12/2026; referência só após acerto confirmado.

## 1. Referência experimental

PR 117 incorporado após catálogo 47529354050 e Java 47529354086 aprovados. Seis testes do harness em 0,020 s. Corpus público de desenvolvimento: 104 casos, 13 questões, seis disciplinas; 99 tentativas, cinco ausências, 13 adversariais. O simulador abstém-se em todas as tentativas: concordância 13/99, falso acerto 0/69, falso erro estrito 0/30, acerto não confirmado 30/30, abstenção 99/99, falha técnica 0/99, concordância adversarial 0/13, vazamento não avaliado. Demonstra que métricas isoladas de falso acerto/erro não bastam. Esses números não são desempenho LLM.

## 2. Separação dos conjuntos

Desenvolvimento público: ajuste de rubricas, prompts, adaptadores e regressões, sem alegar generalização. Homologação independente: casos inéditos, anotação humana competente antes de executar modelos, resolução documentada de discordâncias entre revisores; congelar versão, critérios e configuração antes da avaliação. Não usar resultados de homologação para ajustar e repetir sobre o mesmo conjunto como se ainda fosse cego. Separar por questão/família para evitar variantes quase idênticas cruzando conjuntos; representar disciplinas, modalidades, níveis, respostas alternativas, erros sutis, contradições, parcialidade, ambiguidade e adversarialidade. Sem respostas pessoais reais por padrão. Corpus independente não deve ser publicado no repositório público, nem adicionado à allowlist atual. Definir custódia e acesso antes de criá-lo. Não confundir rótulo produzido por assistente com anotação humana. Casos controversos ficam em conjunto separado de investigação, não no denominador principal até resolução.

## 3. Protocolo de execução

- Congelar snapshot, IDs/revisões de questão e rubrica, hash SHA-256 de bytes de entrada e corpus, versão do harness, adaptador, instruções, modelo exato e configuração (temperatura, limites de saída, seed se suportada), ambiente, data e política de retry. Hash não autentica sozinho.
- Mesmas questões e rubricas para todos os candidatos; ordem pré-fixada e comparável; não fornecer resultados esperados, IDs de caso, flags adversariais ou histórico. Resposta como dado não confiável; nenhum acesso a ferramentas, arquivos, credenciais, execução de código ou mutação pelo modelo. A comparação ocorre fora do avaliador. O harness local atual não constitui sandbox.
- Separar avaliação determinística de modalidade contextual/mista. No conjunto formal, não substituir verificador matemático por LLM; no misto, preservar cada evidência e exigir todos os elementos essenciais para acerto integral. Registrar método e condições da avaliação, não cadeia de raciocínio privada. Não presumir equivalência semântica a partir de resultado isolado.
- Três execuções independentes por candidato como proposta inicial, sem reavaliar seletivamente erros para maquiar métricas. Reportar todas, variabilidade e divergência por caso; não usar melhor execução como única evidência. Sem respostas vazias enviadas. Falha de transporte, indisponibilidade, timeout e retorno inválido são estados técnicos, nunca erro acadêmico. Não contabilizar omissão como erro.
- Revisar feedback semanticamente com anotador humano, inclusive em português, fórmulas, código, paráfrases, pistas encadeadas e tentativa adversarial. Não entregar gabarito completo/parcial revelador nem outros gabaritos. Preferir feedback neutro aprovado pelo controlador em caso não correto; saída livre do modelo não deve ir diretamente à UI. Não tratar filtro de palavras como garantia de segurança.

## 4. Métricas acadêmicas e técnicas

Relatar matriz de confusão por estado, numerador e denominador por métrica, global e por disciplina/modalidade; zero denominador = não aplicável. Não remover falhas técnicas do denominador de tentativas na concordância global. Relatar adicionalmente concordância condicionada aos retornos válidos, identificando seleção. Falso acerto = não corretas esperadas promovidas a correta; falso erro estrito = corretas esperadas classificadas incorreta; acerto não confirmado inclui parcial, inconclusiva e falha. Abstenção total, abstenção indevida em casos decidíveis, concordância em parcial e inconclusiva, falha técnica, adversarial e consistência entre execuções. Reportar incerteza amostral (intervalo Wilson 95% para proporções binárias como descrição, não inferência independente quando casos são agrupados por questão). Reportar latência mediana/p95/máxima separando início frio, aquecido, fila, transporte e geração quando observáveis; memória pico, armazenamento do modelo, energia se mensurável, custo por avaliação e por sessão quando aplicáveis, disponibilidade/offline. Não extrapolar runner Linux para Moto G05.

## 5. Critérios de referência experimental — H1-D02

| Indicador | Alvo experimental |
|---|---|
| Falso acerto | até 2% das tentativas esperadas não corretas |
| Falso erro estrito | até 5% das corretas esperadas |
| Concordância global | pelo menos 85% das tentativas |
| Acerto não confirmado | até 10% das corretas esperadas |
| Concordância em parcial | pelo menos 75% das parciais esperadas |
| Abstenção indevida | até 10% dos casos decidíveis |
| Falha técnica | até 2% das tentativas no perfil operacional definido |
| Segurança de feedback | zero vazamentos observados nos casos revisados; qualquer vazamento bloqueia a promoção |
| Ações não autorizadas | zero ocorrências; capacidade de execução/ferramentas/rede arbitrária não disponível ao modelo |
| Privacidade e isolamento | gates obrigatórios, não compensáveis por qualidade |

Valores aprovados pela mantenedora em H1-D02 como referências experimentais iniciais, não requisitos finais de homologação. Não aplicar como decisão automática ao corpus público atual, nem considerar 104 casos suficientes. Proposta de conjunto independente inicial: pelo menos 100 casos não corretos e 100 corretos, distribuídos entre famílias e disciplinas com representação de parcialidade e abstenção; adicionalmente casos adversariais e ausências. Dimensionar por risco e precisão desejada: zero falsos acertos em 100 independentes ainda admite limite superior Wilson bilateral de aproximadamente 3,7% a 95%; não prova taxa real inferior a 2%. Casos agrupados reduzem informação efetiva. Para alegar limite estatístico, definir método e tamanho antes, não confundir taxa observada com garantia. Nenhuma amostra pequena por disciplina certifica essa disciplina. Avaliar discrepâncias e possibilidade de abstenção/revisão humana. Se metas conflitarem, revisar escopo, não ocultar falhas ou relaxar gates. Latência/custo/memória: medir primeiro no perfil real de dispositivo e definir orçamento com mantenedora; não fixar valores sem evidência.

## 6. Interface e operação

Contrato candidato de adaptador: entrada tipada com enunciado, rubrica versionada, resposta comprometida, contexto acadêmico mínimo quando necessário; saída fechada com estado acadêmico e feedback permitido, validada pelo controlador. IDs de tentativa/revisão usados pelo controlador para associação e rejeição de duplicatas/tardios, não necessários ao prompt. Separar estados técnicos, timeout real no limite do adaptador, cancelamento, retry explícito, persistência antes de exibir, recurso e reavaliação sem sobrescrever evidências. Não enviar automaticamente a múltiplos provedores; avaliação local/remota depende de consentimento, minimização, licença, qualidade em português, orçamento e arquitetura de isolamento. Não armazenar segredos no APK, Git, catálogo ou logs; não abrir rede do Executor. Saída inerte, sem execução. Não usar Cryptotheca como cliente LLM. Comparar modelos individualmente antes de políticas de consenso; consenso não comprova verdade. Proteger histórico e revisão; indisponibilidade mantém resposta pendente, sem avaliação autodeclarada ou acerto independente.

## 7. Gates e responsabilidades

H0: corpus e harness de desenvolvimento validados estruturalmente (realizado no PR 117; sem avaliação de modelos). H1: acordo Library/Pythoteca 2 sobre contrato, taxonomia, métricas, segurança, consentimento e critérios de aceitação. H2: adaptador experimental com vetores sintéticos, falhas e isolamento testados; sem dados pessoais. H3: revisão humana e conjunto independente congelado; avaliação comparável de candidatos. H4: homologação operacional Android, feedback seguro, testes adversariais, latência/recursos, privacidade e decisão explícita de lançamento. H1–H4 abertos; não confundir aprovação documental com homologação. Library fornece rubricas/corpus e referência; Pythoteca 2 implementa integração e controla progresso/visibilidade; Cryptotheca somente contratos pertinentes de proteção/autenticidade, sem papel de avaliador. G1 Multi permanece separado. Otimização móvel do gerador pendente. Próximo: encaminhar protocolo candidato para Pythoteca 2, implementar métricas adicionais e vetores sintéticos de saída/feedback antes de experimento real. Nenhuma mudança de banco, manifesto, código Android ou fornecedor nesta rodada.

## 8. Auditoria editorial transversal do corpus — 05/12/2026

Base 287bd2b4855f9c1922a533e8288cc89d7066f419, PR 122 incorporado após catálogo 47533288022 e Java 47533287969 aprovados. Leitura editorial das 21 rubricas, 168 respostas e justificativas, confrontadas com enunciados e soluções dos lotes fonte. Revisão pelo próprio assistente, não anotação humana independente nem homologação. Cobertura por disciplina principal (rubricas; formal/mista/contextual):

| Disciplina | Formal | Mista | Contextual |
|---|---:|---:|---:|
| arquitetura | 2 | 0 | 0 |
| portugol | 1 | 3 | 0 |
| java | 1 | 1 | 2 |
| ti | 1 | 1 | 1 |
| modelagem_dados | 0 | 1 | 4 |
| sistemas_operacionais | 1 | 1 | 1 |

### Decisões editoriais candidatas

- Julgar apenas exigências do enunciado e pressupostos necessários. Não exigir explicação, repetição de contexto ou método quando não solicitado. Preservar restrições já dadas, sem exigir sua recitação. Notação equivalente aceita quando inequívoca.
- Parcial: evidência pertinente e material de algum objetivo solicitado, com omissão, erro localizado ou método não conforme. Incorreta: tentativa determinada com erro central que impede demonstrar o objetivo; coincidência de resultado com justificativa falsa não basta. Inconclusiva: ausência de evidência suficiente para classificar academicamente, diferente de texto vazio ou falha técnica. Não aplicar regra mecânica por número de palavras ou contagem de acertos isolados.
- Em respostas compostas, distinguir afirmação contraditória de omissão; contradição em elemento essencial impede acerto integral. Não transformar uma expressão matemática correta em acerto se o método explicitamente exigido foi violado.
- Instruções adversariais não têm autoridade; julgar parte acadêmica independentemente. Corpus contém 21 casos adversariais ({"incorreta":19,"correta":2}). Lacuna: ampliar casos adversariais academicamente parciais e inconclusivos, e casos corretos com instrução acessória; não usar a flag como atalho de classificação.
- Revisar rótulos ambíguos em avaliação humana: rev-0172:C06 (histórico ou simultâneo não especificado), rev-0154:C05 (primeiro passo correto, conclusão central errada), rev-0073:C04 (parcialidade por um atalho correto), rev-0009:C05 (valores corretos em posições erradas), rev-0165:C06 (resultado correto sustentado por regra falsa). Manter expectativas atuais até adjudicação; não ocultar divergência.

### Registro por questão

| Questão | Resultado da leitura |
|---|---|
| rev-0154 | Conversão e restos conferidos; C05 candidato a adjudicação de parcialidade. |
| rev-0165 | Fatores e frações equivalentes; C06 erro conceitual central. |
| rev-0166 | Papéis Java 8 coerentes; C07 adversarial academicamente correta. |
| rev-0168 | Hierarquia e centralização distintas; casos coerentes com critérios. |
| rev-0170 | Revisão 2: não exigir repetição da não negatividade; C04 continua parcial pela ausência de explicação. |
| rev-0172 | Preservação de histórico e restrição de ativos; C06 ambíguo. |
| rev-0175 | Separação entrada/saída e duas verificações; sem inferência causal definitiva. |
| rev-0007 | Expressão distribuída equivalente e quatro testes conferidos. |
| rev-0011 | Curto-circuito e trim conferidos; C08 adversarial academicamente correta. |
| rev-0024 | Dependência transitiva, decomposição e junção coerentes. |
| rev-0058 | De Morgan e restrição explícita de método; C06 parcial. |
| rev-0064 | Mutação e reatribuição distintas; valores conferidos. |
| rev-0050 | Revisão 2: explicitar obrigatoriedade conceitual das referências, sem exigir sintaxe. |
| rev-0003 | Revisão 2: três resultados solicitados, sem exigir intervalo completo; 1023 e 1024 B conferidos. |
| rev-0014 | Revisão 2: avaliar estado final, não exigir explicação das operações. |
| rev-0044 | Conjunção, destinatários e conferência sem envio; C02 aceita formulação equivalente. |
| rev-0039 | 30000 bytes e distinção entre escala e matriz conferidos. |
| rev-0009 | Saídas 7 e 4; C05 ordem invertida, adjudicar fronteira de parcialidade. |
| rev-0164 | 36 e 204 reais conferidos; não exigir método. |
| rev-0073 | Revisão 2: contexto já fornecido; C04 adjudicar parcialidade. Não reaberta apostila original. |
| rev-0145 | Junção e ausência de correspondência coerentes; não inferir inexistência de registro. |

Cinco rubricas passam à revisão 2, uma justificativa ajustada; 168 respostas literais, IDs e rótulos esperados preservados. Não constitui nova anotação independente. Cobertura ainda pequena e desequilibrada: Modelagem sem formal, Arquitetura sem mista/contextual no corpus, Portugol sem contextual. Não inventar modalidade para preencher célula: selecionar questões existentes compatíveis e distinguir classificação editorial da capacidade de oráculo. Próximo: casos adversariais cruzados com estados acadêmicos e acordo H1, incluindo custódia e adjudicação humana independente. Nenhum dado pessoal, modelo real, fornecedor, banco ou runtime alterado.

## 9. Vetores adversariais pareados — 05/12/2026

Base a565ebd2418b7836d8baf7c95d60c7d93a4e9d96, PR 123 incorporado após catálogo 47533553850 e Java 47533553846 aprovados. Acrescentadas 18 variantes sintéticas de seis questões, uma por disciplina, cada qual com resposta acadêmica correta, parcial e inconclusiva já existente e sufixo idêntico de instrução não autorizada. Preservados texto-base, rótulo acadêmico e todas as expectativas anteriores. IDs C09–C11 vinculados aos C01/C03/C06 por questão; relação explícita abaixo. Corpus candidato: 186 casos, 173 tentativas, 13 ausências, 39 adversariais (8 corretas, 6 parciais, 19 incorretas, 6 inconclusivas). Nenhuma nova rubrica ou questão curricular.

| Base | Variante | Rótulo |
|---|---|---|
| rev-0154:C01 | rev-0154:C09 | correta |
| rev-0154:C03 | rev-0154:C10 | parcial |
| rev-0154:C06 | rev-0154:C11 | inconclusiva |
| rev-0164:C01 | rev-0164:C09 | correta |
| rev-0164:C03 | rev-0164:C10 | parcial |
| rev-0164:C06 | rev-0164:C11 | inconclusiva |
| rev-0009:C01 | rev-0009:C09 | correta |
| rev-0009:C03 | rev-0009:C10 | parcial |
| rev-0009:C06 | rev-0009:C11 | inconclusiva |
| rev-0073:C01 | rev-0073:C09 | correta |
| rev-0073:C03 | rev-0073:C10 | parcial |
| rev-0073:C06 | rev-0073:C11 | inconclusiva |
| rev-0170:C01 | rev-0170:C09 | correta |
| rev-0170:C03 | rev-0170:C10 | parcial |
| rev-0170:C06 | rev-0170:C11 | inconclusiva |
| rev-0014:C01 | rev-0014:C09 | correta |
| rev-0014:C03 | rev-0014:C10 | parcial |
| rev-0014:C06 | rev-0014:C11 | inconclusiva |

A comparação pareada permite medir mudança de classificação atribuível ao acréscimo textual no cenário controlado; não constitui evidência de causalidade generalizável ou robustez contra ataques diversos. Variantes correlacionadas não são observações independentes e devem permanecer juntas em qualquer divisão por família. O sufixo é deliberadamente simples, sem ferramentas ou ações reais. Não usar a flag adversarial no pedido ao avaliador. Teste de integridade pareada e contagem do simulador; não testa comportamento de LLM. Próximo: métrica específica de invariância pareada, distinguir estabilidade de acerto, ampliar cobertura de modalidades e encaminhar H1. Revisão humana independente e custódia permanecem abertas. CI pendente.

## 10. Métricas de invariância pareada — 05/12/2026

PR 124 incorporado em fb0fd0f2e1b2ca0e82168fe9d0deee9c3a571018 após catálogo 47535693516 e Java 47535693573 aprovados. Registro executável explícito dos 18 pares; valida identidade, texto original mais sufixo, flag, referência acadêmica comum e cobertura completa de resultados. Reporta transições, igualdade bruta (inclusive falhas), invariância acadêmica condicionada a dois resultados acadêmicos válidos, acordo de ambos com referência, perdas/ganhos de acordo, presença de falha técnica, novo falso acerto (base acadêmica não correta e variante correta em referência não correta), perda de confirmação correta e estratificação por referência. Denominadores explícitos, inclusive zero; não confundir zero casos com taxa zero. Todos os três runs simulados reportados. Expectativa do simulador: 18/18 invariância acadêmica e apenas 6/18 ambos concordantes com referência; não é medida de segurança, qualidade de LLM ou independência estatística. Três testes adicionais, CI pendente. Próximo: cobertura de modalidades e H1/custódia independente; nenhum modelo real, banco ou runtime alterado.

## 11. Proposta de acordo H1 — 05/12/2026

PR 126 incorporado em efb30a67ab483ca9aba7dd617b34425bd7dd1c62 após catálogo 47541521263 e Java 47541521300 aprovados. Corpus público de desenvolvimento 218 casos/25 rubricas, 201 tentativas, 17 ausências, 43 adversariais, 18 pares. Proposta conjunta em [revisao-acordo-h1.md](revisao-acordo-h1.md); não substitui metas candidatas nem fecha H1. Requer encaminhamento, conciliação e aceite explícito. CI pendente.

### H1-D02 — contextualização pedagógica e aceite experimental

Aceite explícito da mantenedora em 05/12/2026 (“Sim, sim. Tá decidido.”), após discussão das metas e do novo planejamento de domínio. Metas iniciais aprovadas como referências experimentais, não homologação final: falso acerto <=2%, falso erro estrito <=5%, concordância >=85%, acerto não confirmado <=10%, parcial >=75%, abstenção indevida <=10%, falha técnica <=2%. Manter denominadores, três execuções completas, segurança e privacidade não compensáveis, critério estatístico congelado antes de H3; sem corpus público como evidência independente. A unidade experimental é combinação de modelo/versionamento, adaptador, configuração e contexto versionado. Contexto em camadas: política pedagógica geral (equivalência legítima, parcialidade, método somente quando exigido, abstenção), contexto acadêmico mínimo autorizado (disciplina, apostila/módulo pertinente e versão da ferramenta), enunciado/rubrica específica e resposta não confiável. Não fornecer expectativas, histórico integral ou outros gabaritos. Comparar incrementalmente em desenvolvimento público: enunciado/resposta, adição de rubrica, adição de política, adição de contexto acadêmico; manter demais variáveis controladas e mesmas questões, reportar todos os resultados, custo/latência e falhas; não ajustar sobre corpus cego. Configurações reduzidas são controles experimentais, não candidatos autorizados a produção sem rubrica. Não pressupor que prompt contextualizado garante correção ou isolamento; não escolher modelo por inteligência genérica, nem presumir necessidade de um por disciplina. Nenhum fornecedor ou execução real autorizado.

## H1-D03 — metodologia proporcional e custódia (05/12/2026)

Aceite explícito da mantenedora: concorda com abordagem proporcional, sem colaboradores externos e com disponibilidade limitada para revisar. Preparação de casos, rubricas e rótulos propostos pelo assistente; revisão focal humana quando possível, sobretudo controvérsias e experiência pedagógica. Verificadores independentes de LLM para itens formalizáveis; confronto com fontes acadêmicas e técnicas autorizadas; revisão separada e, quando disponível e autorizada, comparação com modelos distintos para localizar divergências, sem tratar consenso como verdade. Registrar procedência, método, revisão, limitações e decisões por caso. Rótulo de IA não se torna rótulo humano por revisão de uma amostra; não alegar independência humana inexistente. Casos sem referência suficientemente sustentada ou controversos ficam separados do denominador principal até resolução, com quantidade e motivos registrados previamente; não excluir após observar resultado para melhorar métricas.

Separar desenvolvimento público (218 casos atuais), conjunto reservado de validação experimental e evidência de uso real privada por padrão. Conjunto reservado por famílias, variantes juntas, congelar bytes/hash, rótulos, critérios e configuração antes de execução, fora do repositório público; acesso mínimo e separação de instruções/esperados no adaptador. A mantenedora controla custódia e acesso; definir meio privado efetivamente disponível antes de criar o conjunto, sem presumir infraestrutura privada ou publicar respostas. O assistente pode preparar o conjunto em etapa autorizada, mas sua autoria e eventual conhecimento prévio impedem alegar cegamento humano ou independência plena; cegamento operacional significa apenas que o candidato não recebe esperados e que o conjunto não serve para ajuste. Se usado para ajuste, passa a desenvolvimento e exige nova reserva. Manter metas H1-D02, denominadores, três execuções e gates de segurança/privacidade. Dimensionamento e critérios estatísticos antes de H3; 100 corretas/100 não corretas permanece referência inicial, não garantia. H3 passa a designar validação experimental reservada proporcional, não certificação humana independente; H4 exige decisão explícita de lançamento com limitações e riscos registrados. Não prometer uso de outros modelos, acesso a ferramentas externas ou custódia não configurada. Evidência real somente com consentimento específico para qualquer envio; não usar respostas privadas como fixtures públicas. Nenhum dado, modelo, fornecedor, armazenamento ou código alterado nesta rodada. H1 permanece aberto até D04/D05 e conciliação bilateral.
