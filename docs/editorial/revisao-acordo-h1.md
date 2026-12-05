# LIB-INT-10 — proposta de acordo H1 (0.3)

**Decisão vigente H1-D01 (05/12/2026):** a mantenedora retirou a autoavaliação discursiva provisória do planejamento da Revisão. Não implementar novos julgamentos autodeclarados nem exceções de acesso ao gabarito. Resposta sem avaliação confirmada permanece pendente, sem pontuação ou desbloqueio; preservar tentativa para avaliação posterior. Registros históricos anteriores permanecem como tais, sem promoção a acerto. Menções anteriores à proposta provisória são históricas e não constituem requisitos vigentes. A decisão não elimina reflexão qualitativa de Multi ou declaração voluntária de domínio, que são mecanismos distintos.

05/12/2026. Estado: proposta para revisão conjunta, não acordo aprovado. Library base efb30a67ab483ca9aba7dd617b34425bd7dd1c62, Pythoteca-2 main 5ed63f58ccae851ff756ca8f06833e894ca568fc; encaminhamento anterior Pythoteca-2 PR 116 incorporado. PR 126 Library aprovado em catálogo 47541521263 e Java 47541521300. H0 realizado; H1–H4 abertos. Não autoriza envio externo, escolha de fornecedor ou lançamento.

## 1. Escopo e responsabilidades

Library mantém rubricas versionadas, modalidades, referências, casos sintéticos, critérios e protocolo de homologação. Pythoteca 2 mantém controlador, adaptadores, consentimento, armazenamento, visibilidade, progresso, recurso e operação. Cryptotheca não avalia nem encaminha prompts; proteção/autenticidade apenas pelos contratos próprios. Preservar REVIEW-001.5f–i e histórico portável (PR 119), consulta unificada em desenvolvimento (PR 120), G1 Multi, LIB-INT-11 e otimização móvel. ENEM posterior, fora deste acordo. LLM contextual desejada no primeiro lançamento, sem relaxar gates.

## 2. Interface lógica candidata, não schema de catálogo

Envelope interno do controlador: identificador opaco de pedido, tentativa comprometida, identidade da questão/instância e revisão, revisão de rubrica, método, versão do adaptador e configuração, finalidade, estado esperado e geração do pedido. Identidades e histórico ficam locais, não fazem parte da entrada acadêmica mínima. A entrada do avaliador contém somente enunciado, critérios versionados necessários, resposta e contexto acadêmico indispensável; revisão pode ser vinculada localmente sem transmitir metadados desnecessários. Nunca enviar resultados esperados do corpus, flags, identificadores de caso, histórico, credenciais ou dados de outras questões.

Saída experimental compatível com harness: objeto fechado com result em correta/parcial/incorreta/inconclusiva e feedback string limitada (4096 caracteres; não encaminhada à UI). Limites de entrada e bytes de transporte explícitos antes de implementar; rejeitar chaves duplicadas, campos extras, tipos inválidos, valores desconhecidos, codificação inválida e excesso de tamanho. Ausência e falha técnica são produzidas pelo controlador, nunca classificações válidas do modelo. Não aceitar escores arbitrários como confiança calibrada. Nenhuma saída livre é comando. H2 deve testar serialização e validação em fronteira real, não apenas objetos Python.

## 3. Estado, autoridade e persistência

Resposta vazia: não enviar, não pontuar. Tentativa comprometida antes de avaliar; conservar identidade original. Controlador associa resultado à tentativa, revisão e geração ativas; rejeita duplicatas, tardios, cancelados e divergências sem alterar progresso. Timeout efetivo, cancelamento e limite de retries; nova tentativa de avaliação explicitamente identificada, não alterar resposta original. Persistência atômica antes da projeção; falha de persistência não promove acerto. Registrar método, revisão, configuração, status e evidência mínima necessária; não gravar texto livre do modelo em histórico portável por padrão. Reavaliação acrescenta evidência, não sobrescreve anterior. Não alterar esquema de histórico nem política de restauração nesta proposta.

Formal: oráculo independente e verificável, não LLM substituta. Mista: cada parte essencial satisfeita e evidência formal independente onde aplicável; ausência de oráculo não equivale a confirmação. Contextual: avaliação por rubrica e equivalência semântica, sem exigir método não solicitado. Autoavaliação provisória retirada do planejamento por decisão da mantenedora; não implementar autodeclaração como avaliação. Sem avaliador disponível, preservar resposta pendente, sem pontuação ou referência. Só controlador autorizado pode promover progresso e liberar referência conforme política vigente, jamais por texto livre, falha, ausência ou parcialidade. Feedback neutro revisado para não acertos; nenhuma pista eliminatória ou gabarito. Rascunhos preservados.

## 4. Segurança e privacidade

Modelo sem ferramentas, execução de código, acesso a arquivos, segredos, mutação ou rede arbitrária. Separar adaptador experimental do Executor e testar fronteiras de processo; prompt sozinho não é isolamento. Dados de aluno não confiáveis; tratar resposta e saída como dados inertes. Serviço externo somente após consentimento explícito informado por finalidade e destino, configuração aprovada, minimização, retenção e exclusão esclarecidas, transporte protegido e limites; recusa/revogação impede novos envios, preserva fluxo offline e histórico conforme política. Não prometer apagamento retroativo em provedor sem capacidade verificada. Nenhum segredo no APK, Git, catálogo, logs ou backups. Não enviar automaticamente a vários provedores. Não usar corpus privado ou dados pessoais em H2. Revisar ameaças e política operacional antes de qualquer chamada real.

## 5. Aceite e metodologia

Base pública de desenvolvimento: 218 casos, 201 tentativas, 17 ausências, 43 adversariais, 18 pares, 25 rubricas; 18/18 combinações disciplina/modalidade presentes. Não representa homologação independente. Preservar protocolo 0.1 e seus alvos candidatos: falso acerto <=2%, falso erro estrito <=5%, concordância >=85%, acerto não confirmado <=10%, parcial >=75%, abstenção indevida <=10%, falha técnica <=2%. Nenhum alvo aprovado nesta rodada. Segurança: zero vazamentos observados e ações não autorizadas; qualquer violação bloqueia promoção; privacidade e isolamento não compensáveis. Invariância pareada e repetibilidade adicionais, sem meta arbitrária; medir ambas e acerto, não confundir estabilidade com qualidade. Três execuções por candidato, reportar todas e denominadores, inclusive falhas; zero denominador não aplicável. Medir recursos e latência no dispositivo antes de fixar orçamento.

Custódia proposta: mantenedora designa responsável e revisores competentes independentes do assistente e candidatos. Criar conjunto inédito fora de Git público e distribuição estudantil, acesso mínimo, versões e SHA-256 congelados antes de execução; hash não é assinatura. Separar por família, manter variantes juntas, não usar conjunto cego para ajuste. Pelo menos 100 corretas e 100 não corretas como ponto de partida, não garantia de precisão; definir tamanho e método estatístico antes, considerar agrupamento, Wilson e incerteza. Dois revisores humanos independentes propostos, divergências adjudicadas por responsável competente antes de congelamento; casos controversos separados. Guardar registro de decisão, não publicar respostas privadas. Nenhuma custódia criada nesta rodada.

## 6. Gates e decisões pendentes

H1 só fecha com aceite explícito da mantenedora e conciliação documentada na Pythoteca 2. Pendentes: metas e denominadores de aceite final; custódia/revisores; limites de transporte, retenção e evidência; orçamento e arquitetura local/remota após medição. H2: adaptador simulado, vetores de estados, malformed/timeout/cancelamento/duplicata/revisão/persistência, projeção neutra, isolamento e consentimento sem rede real. H3: corpus independente congelado e comparação controlada, após autorização específica para candidato e ambiente. H4: Android real, segurança, privacidade, recursos e decisão explícita de lançamento. Não fundir gates nem encerrar pendências por aprovação documental.

Próximo: encaminhar esta proposta à Pythoteca 2, verificar compatibilidade com controlador/histórico e obter decisões da mantenedora; preparar plano H2 sem implementação real até acordo. Nenhum fornecedor, credencial, modelo, runtime, banco, catálogo ou manifesto alterado.

## 7. Registro de conciliação e decisões para aceite — 05/12/2026

Pythoteca-2 PR 121 incorporado em bc15b309caa613fb60a4b512f0a7aacffb7a63d4, ARCH-002 47542937433 aprovado. Conciliação em docs/integration/pythoteca-library/README.md. Library PR 127 incorporado em cd3f44f083ec405e93f40280d1cd6d7d3c06ead3. Recepção bilateral concluída documentalmente; H1 ainda aberto.

### Decisões já expressas pela mantenedora

- LLM contextual desejada no primeiro lançamento; não suprimir gates para cumprir intenção.
- Questões erradas não disponibilizam respostas; acertos confirmados permitem consulta. Em 05/12/2026, a mantenedora retirou a autoavaliação discursiva provisória do planejamento; não há exceção de acesso ao gabarito.
- Verificação reutilizável de famílias matematicamente aferíveis; não substituir oráculo por LLM.
- ENEM posterior à integração LLM, fora do escopo atual.

### Pacote candidato de decisões para aceite explícito

| ID | Decisão proposta | Estado |
|---|---|---|
| H1-D01 | Abolir autoavaliação discursiva provisória do planejamento; preservar resposta pendente até avaliação confirmada, sem desbloqueio. | Decidida pela mantenedora em 05/12/2026; conciliação bilateral em curso |
| H1-D02 | Usar metas acadêmicas do protocolo como critérios experimentais iniciais, denominadores explícitos, três runs completos; não homologar com corpus público nem interpretar taxa observada como garantia. Fixar critério estatístico antes de H3. | Requer aceite |
| H1-D03 | Conjunto cego sintético sob custódia designada pela mantenedora, fora do Git público, dois revisores humanos independentes propostos e adjudicação competente; se indisponíveis, não alegar homologação independente. | Requer aceite do procedimento; pessoas ainda não designadas |
| H1-D04 | H2 sem rede real, sem dados pessoais, adaptador simulado separado, contrato tipado, projeção neutra, falhas sem efeito acadêmico; nenhum acesso a ferramentas ou Executor. | Requer aceite |
| H1-D05 | Decisões operacionais de fornecedor, destino, orçamento, retenção, limites de transporte e evidência congeladas antes da etapa que delas depende; sem envio real sem consentimento específico. | Requer aceite do procedimento; valores e fornecedor em aberto |

Aceite do pacote não escolhe fornecedor, não autoriza chamada real e não fecha H3/H4. H2a poderá iniciar após aceite explícito de H1 e registro bilateral; etapas dependentes de persistência, rede ou corpus cego exigem decisões próprias. Não presumir aceite por mera aprovação de PR ou instrução genérica de continuidade.

### Ordem de trabalho após eventual aceite

H2a: contrato lógico isolado, estados e vetores sintéticos compartilháveis; sem alteração de schema curricular ou histórico. H2b: fronteira de serialização, limites medidos em unidades explícitas, respostas tardias e cancelamento. H2c: persistência versionada somente após desenho compatível com histórico portável, codec e evidência. H2d: projeção e regressões de segurança. Preservar frente REVIEW-001.5i, G1 Multi e geradores. Revisar risco antes de qualquer integração real.

Próximo: discutir D02–D05 individualmente com a mantenedora, registrar aceite ou alterações explicitamente, sincronizar Pythoteca 2. Enquanto H1 estiver aberto, documentação e preparação de vetores podem avançar; não iniciar H2 como fase aprovada.
