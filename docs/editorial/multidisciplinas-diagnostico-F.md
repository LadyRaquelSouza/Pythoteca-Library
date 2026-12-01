# Diagnóstico sem adivinhação — F. Projeto integrador: relatório de diagnóstico

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** unidades A–E; nenhuma aula-base adicional.
**Áreas:** Arquitetura de Computadores e Sistemas Operacionais. Projeto opcional, inteiramente realizável por escrito.

## Problema condutor

Uma central fictícia de suporte recebe cinco chamados independentes de estações de estudo. O objetivo não é executar a maior quantidade de reparos, mas produzir registros que permitam decidir, com evidências e segurança, quais chamados podem ser encerrados, quais precisam de investigação e quais devem ser encaminhados.

## 1. Contrato da central e primeira rodada

Todos os equipamentos, relatos, medições, políticas e resultados abaixo são fictícios. Não reproduzir os problemas em máquinas reais. Não instalar programas, desmontar, modificar firmware, formatar, iniciar reparos, comprar equipamentos ou testar em sistemas de terceiros. Os cinco casos não compartilham uma causa presumida. Identificadores são locais ao projeto.

| Chamado | Relato inicial | Contexto informado |
|---|---|---|
| F01 | A geração de um relatório de treino ficou lenta | Aplicativo R, dados locais, estação de quatro núcleos e oito contextos, 8 GiB RAM |
| F02 | A exportação de um vídeo de treino não termina | Destino local V, aplicativo de edição, trabalho preservado em outro local saudável |
| F03 | O monitor externo não mostra a apresentação | Notebook e monitor externo; tela interna funciona |
| F04 | O armazenamento externo aparece e desaparece | Unidade contém trabalho importante sem cópia conhecida; erros de E/S relatados |
| F05 | Um adaptador de vídeo não funciona | Conector USB-C, monitor e adaptador; modelos fictícios |

Em F04, a ameaça aos dados já exige interromper novas tentativas de acesso e encaminhar a situação para avaliação apropriada. Não exigir uma evidência adicional perigosa para justificar essa decisão. Em todos os demais chamados, ausência de relato de risco não é garantia de segurança; as observações subsequentes são fornecidas somente como material de estudo.

Objetivos: delimitar sintomas; construir hipóteses e previsões; interpretar indicadores e documentação; propor mudança mínima ou não intervenção; comparar resultados; elaborar relatório com limitações e critérios de encaminhamento.

## 2. Entrega 1 — triagem e ficha inicial

Antes de consultar a próxima seção, preencher uma ficha para cada chamado com: identificação, tarefa, sintoma, início/frequência, escopo, ambiente, mudanças conhecidas, riscos, linha de base disponível e lacunas. Não inventar versões de sistema, data de início, estado de componentes ou medições.

Estabelecer prioridades: risco aos dados e segurança antes de conveniência; verificar autorização e preservação do trabalho; somente então definir comparação de baixo impacto. Classificar os relatos como informação inicial, não como causa confirmada.

Para F01, distinguir carga de processamento, pressão de memória e espera de armazenamento. Para F02, distinguir requisito de capacidade, caminho, acesso e operação específica. Para F03, distinguir conexão/reconhecimento, entrada selecionada no monitor e configuração do sistema. Para F05, distinguir conector, função de vídeo e suporte de toda a combinação. Em F04, registrar as hipóteses de falha de conexão, controlador ou unidade sem tentar distingui-las por novos testes; encaminhamento prevalece.

## 3. Entrega 2 — hipóteses e segunda rodada de evidências

Escrever, para cada chamado seguro, pelo menos duas hipóteses concorrentes e uma comparação que ajude a distingui-las, com previsões anteriores à leitura dos resultados. Depois interpretar os dados a seguir. Em F04, somente usar o relato já disponível, sem propor teste ativo.

### F01 — desempenho

Mesma geração de relatório local, mesma entrada e aplicativo, três execuções fornecidas em condição de referência R e condição lenta L. Início ao solicitar geração, fim quando relatório utilizável. Os indicadores resumem a segunda tentativa de cada condição, conforme convenções de B; memória disponível e swap ocupado observados no meio da tentativa. Dados sintéticos, não limites universais.

| Tentativa | R (s) | L (s) |
|---|---:|---:|
| 1 | 12 | 29 |
| 2 | 13 | 32 |
| 3 | 12 | 31 |

| Indicador | R | L |
|---|---:|---:|
| CPU agregada, média de oito contextos (%) | 18 | 24 |
| Maior média individual (%) | 48 | 100 |
| RAM disponível (GiB) | 3,2 | 3,0 |
| Swap ocupado (GiB) | 0,4 | 0,4 |
| Atividade de troca (MiB/s) | 0 | 0 |
| Tempo ativo SSD (%) | 18 | 20 |
| Espera média E/S (ms) | 2 | 2,1 |

A atividade do contexto mais ocupado não foi atribuída a um processo. Temperatura e frequência não medidas. Estado de cache e tarefas de fundo não garantidamente iguais. Calcular medianas, razão L/R e interpretar sem confundir CPU agregada com capacidade física ou swap ocupado com troca atual.

### F02 — exportação e capacidade

A exportação cria novo arquivo, sem sobrescrever original. Destino V é o local pretendido, leitura e criação autorizadas. Espaço disponível reportado: 0,5 GiB. Documentação fictícia do aplicativo para esta operação informa necessidade mínima de 700 MiB adicionais no mesmo destino, incluindo temporários. Tamanho final esperado: 400 MiB. O aplicativo informa, em mensagem resumida pelo cenário, insuficiência de espaço durante preparação. Não há indício de falha física informado.

Calcular a capacidade disponível em MiB e o déficit mínimo. Explicar por que o tamanho final não basta para decidir. Outro destino W saudável, autorizado e com 2 GiB disponíveis está identificado; o trabalho original já está preservado, e nenhum arquivo existente será substituído.

### F03 — imagem externa

Tela interna mostra a área de trabalho. Monitor externo ligado, sem sinais de risco; sistema identifica a saída externa e está configurado para estender a área de trabalho. Ficha do monitor informa entradas HDMI 1 e HDMI 2. Evidência fornecida: cabo ligado à HDMI 1, monitor selecionado em HDMI 2, cabo e modo configurado documentadamente adequados nesta combinação. A apresentação está aberta, mas ainda não foi movida para a tela externa. Não afirmar que mudar entrada sozinho moverá a janela.

Separar condição de apresentação de imagem e localização da janela. Descrever observações que permitam distinguir ausência geral de vídeo externo de apresentação aberta no monitor interno.

### F04 — risco aos dados

Não há segunda rodada de testes. O reconhecimento intermitente, erros de E/S e ausência de cópia conhecida foram relatados na primeira rodada. Nenhum conteúdo adicional será lido ou escrito para o exercício. A causa física não está confirmada. Registrar risco e encaminhamento, sem prometer recuperação.

### F05 — compatibilidade documental

Fichas fictícias referentes exatamente à combinação solicitada: porta USB-C do equipamento oferece alimentação e dados USB, mas não saída DisplayPort nem outro modo de vídeo requerido pelo adaptador; adaptador passivo depende exclusivamente de DisplayPort pelo conector USB-C; não possui controlador gráfico USB ou conversor alternativo. Monitor aceita a saída do adaptador. Encaixe físico documentado. Demais requisitos operacionais não verificados.

Explicar qual requisito necessário está ausente. Não generalizar para todo USB-C ou todo adaptador de vídeo. Não forçar conexão, alterar firmware ou instalar driver como teste.

## 4. Entrega 3 — decisões e intervenções propostas

Preparar plano de ação para cada chamado, incluindo autorização, finalidade, estado anterior, retorno quando possível, efeitos persistentes e critério de sucesso. As decisões podem ser observar, propor mudança mínima, rejeitar combinação ou encaminhar. O projeto não autoriza ações reais.

- F01: propor comparação representativa e observação de atividade por aplicação, se disponível. Não alterar prioridades nem comprar CPU. O usuário fictício informa posteriormente ter fechado duas aplicações de treino e mudado uma configuração de geração ao mesmo tempo, sem perda de dados; essa mudança conjunta já ocorreu no cenário, não deve ser reproduzida. Registrar ambas e não atribuir efeito isolado.
- F02: propor exportação em W com nome novo autorizado, conferir capacidade e requisitos, preservar origem e destino V sem exclusões. O novo arquivo constitui efeito persistente.
- F03: propor selecionar HDMI 1 no monitor, com autorização e estado anterior HDMI 2 registrado; somente depois conferir imagem externa e mover a apresentação para a tela desejada pelos controles normais de janela. Registrar as duas etapas separadamente. Não alterar resolução ou drivers.
- F04: interromper novas tentativas, preservar estado e encaminhar para orientação de recuperação/preservação; não solicitar leitura repetida, reparo ou formatação.
- F05: rejeitar combinação documentadamente incompatível para vídeo e encaminhar avaliação de alternativa apropriada; não prescrever compra concreta.

Justificar por que cada decisão é proporcional à evidência e ao risco. Se faltarem condições para retorno seguro, não intervir.

## 5. Entrega 4 — terceira rodada, reteste e relatório

Resultados fictícios fornecidos após as decisões:

| Chamado | Resultado fornecido |
|---|---|
| F01 | Após as duas mudanças simultâneas relatadas, três tempos: 15,16,15 s; indicadores não medidos nessa rodada |
| F02 | Exportação em W concluída; novo arquivo encontrado e vídeo de treino reaberto com conteúdo esperado; V e original inalterados |
| F03 | Após selecionar HDMI 1, área de trabalho estendida aparece no monitor externo; apresentação continua na tela interna. Depois de mover somente a janela, apresentação aparece no monitor pretendido |
| F04 | Nenhum novo teste realizado; encaminhamento registrado, resultado de recuperação desconhecido |
| F05 | Nenhuma intervenção efetuada; incompatibilidade registrada por documentação; alternativa ainda não avaliada |

Elaborar relatório final com a ficha padrão de A para cada caso. Separar evidência inicial, teste, intervenção proposta/relatada, resultado fornecido, conclusão, pendências e condição de encerramento. Classificar cada chamado como resolvido na condição examinada, melhora sem atribuição suficiente, encaminhado por risco ou incompatibilidade documentada sem solução operacional. Não confundir conclusão documental com reteste de equipamento.

Como questão transversal, analisar uma transferência de treino independente: limites úteis ideais da origem 240 MB/s, caminho 120 MB/s, destino 180 MB/s; volume 720 MB, duração observada 9 s. Calcular limite, tempo ideal inferior e vazão efetiva, seguindo as hipóteses de E (etapas sobrepostas, sem compressão ou custos adicionais no modelo ideal). Se somente o caminho passar a 240 MB/s, recalcular limite e tempo ideal. Explicar por que isso não promete ganho real.

## 6. Solução de referência

### Triagem e interpretações

| Caso | Hipóteses/evidências discriminantes | Limites e decisão |
|---|---|---|
| F01 | Atividade concentrada em contexto; disponibilidade e troca não mostram mudança expressiva no intervalo; espera E/S semelhante | Investigar processamento por tarefa e outras causas; não afirmar CPU defeituosa ou excluir memória/armazenamento em geral |
| F02 | Destino correto e autorizado; capacidade menor que requisito documentado | Insuficiência demonstrada para a exigência fornecida; usar W autorizado, sem excluir arquivos |
| F03 | Reconhecimento e extensão configurados; entrada selecionada diverge do cabo | Corrigir entrada, testar imagem, depois tratar posição da janela; não diagnosticar defeito físico |
| F04 | Reconhecimento intermitente, erros e dados ameaçados | Interromper tentativas, encaminhar; causa e possibilidade de recuperação desconhecidas |
| F05 | Encaixe existe, mas falta modo de vídeo necessário ao adaptador | Incompatibilidade funcional documentada; não inferir saúde dos dispositivos nem compatibilidade de outras combinações |

F01: medianas R=12 s e L=31 s; L/R=31/12, aproximadamente 2,58. CPU agregada 24% é compatível com uma média individual de 100% e outras menores; não comprova que a geração utiliza apenas uma thread. A evidência apoia investigar atividade concentrada; a atribuição à tarefa ainda falta. Taxa de troca reportada zero não significa ausência de qualquer atividade de memória. Após mudanças simultâneas, mediana=15 s; houve melhora de 16 s em relação a L, mas ainda 3 s acima da referência. Não há critério acordado de aceitabilidade nem isolamento das mudanças; não declarar resolução permanente, necessidade de upgrade ou causa exclusiva.

F02: 0,5 GiB = 512 MiB; déficit mínimo = 700−512 = 188 MiB. Embora 400 MiB finais caibam nominalmente, a exigência total fornecida não cabe. W: 2 GiB = 2048 MiB, maior que 700 MiB. A capacidade atende ao requisito declarado, não garante por si só sucesso; o reteste fornecido sustenta a resolução naquele destino. Original e V preservados; não afirmar que V ganhou espaço.

F03: o sistema identifica a saída externa, mas isso não demonstra que o monitor esteja exibindo o sinal recebido pela entrada conectada. A primeira mudança restabelece a visualização externa no cenário, mas não desloca a apresentação. A segunda atende à finalidade de exibir a apresentação. Estado anterior HDMI 2 e posição inicial da janela registrados; retorno possível mediante seleção anterior e movimentação normal, se necessário e seguro. Não confundir duas etapas verificadas com duas mudanças simultâneas sem evidência intermediária.

F04: não realizado não significa teste negativo. Não há reteste de correção; preservar registro de risco e encaminhamento. Não exigir confirmação de defeito para interromper.

F05: falta requisito lógico/funcional de vídeo, ainda que haja encaixe. Suporte elétrico completo e operacional não verificados; a ausência da função necessária já basta para rejeitar esta combinação. Não recomendar um adaptador alternativo sem fichas específicas. Reteste não aplicável à conclusão documental, solução operacional pendente.

Transferência: min(240,120,180)=120 MB/s; 720/120=6 s ideais inferiores; 720/9=80 MB/s efetivos. Após mudar só o caminho, min(240,240,180)=180 MB/s; 720/180=4 s ideais inferiores. Destino torna-se limitante neste modelo. Diferença entre observado e ideal não identifica isoladamente causa nem garante duração futura.

### Fichas finais resumidas

Os campos comuns são: cenário fictício, início desconhecido, ausência de versões/modelos reais, autorização limitada às ações descritas, nenhuma execução física pelo estudante. As mudanças conhecidas são somente as relatadas no enunciado. Em F01 e F02, tarefas e referências estão na seção 3; F03 tem referência de tela interna funcional, F04 e F05 não têm linha de base de desempenho aplicável. As previsões devem ser formuladas antes de consultar as evidências; aceitar alternativas bem justificadas.

| ID | Intervenção/retorno | Reteste fornecido | Estado final | Pendência |
|---|---|---|---|---|
| F01 | Duas mudanças conjuntas relatadas; estados anteriores exatos não informados, não tentar restaurar por obrigação | Mediana 15 s | Melhora sem atribuição suficiente | Atribuir atividade à tarefa, comparar condições seguras e definir aceitação |
| F02 | Novo arquivo em W; não alterar V/original; sem retorno de configuração | Conteúdo reaberto no destino | Resolvido na condição examinada | Capacidade de V continua insuficiente para requisito observado |
| F03 | HDMI 2→1, depois mover janela; estados anteriores registrados | Imagem externa, depois apresentação no local desejado | Resolvido na condição examinada | Não há certificação de todas as funções de vídeo |
| F04 | Interrupção e encaminhamento; nenhuma alteração técnica | Não realizado | Encaminhado por risco | Avaliação especializada; recuperação desconhecida |
| F05 | Rejeitar combinação; nenhuma alteração | Não aplicável à decisão documental | Incompatibilidade documentada, sem solução operacional | Avaliar combinação alternativa com documentação |

Para F01, a previsão de atividade concentrada pode ser confrontada com o perfil por contexto, mas falta atribuição à tarefa; para F02, comparar espaço do destino ao requisito total separa capacidade de acesso; para F03, conferir entrada física e seleção antes de avaliar a posição da janela; para F05, confrontar a função exigida com a ficha da porta, sem teste ativo. Essas são previsões de referência, não resultados a inventar na primeira rodada.

O relatório deve indicar que todos os resultados são fornecidos ficticiamente, não observações em uma máquina real. Não coletar dados pessoais. Não chamar um caso encaminhado de reparado. Se o estudante não executou nenhuma atividade externa, registrar isso explicitamente; nenhuma execução é exigida.

## 7. Rubrica de autoavaliação

| Competência | Evidência mínima | Retomar |
|---|---|---|
| Triagem | Identificar F04 antes de novos testes; proteger trabalho e respeitar autorização | A,C,E |
| Hipóteses e testes | Previsões diferenciadas e escopo explícito; não inventar resultados | A |
| Indicadores e cálculos | Medianas, razão, capacidade, limites e vazão coerentes; unidades corretas | B,C,E |
| Camadas e compatibilidade | Separar caminho, acesso, entrada de vídeo, janela e função requerida | C,D,E |
| Intervenção e retorno | Mudanças proporcionais; preservar dados; não intervir sem evidência | A,D,E |
| Relatório e reteste | Cinco fichas, evidência versus inferência, estados finais e pendências coerentes | A–E |

Marcar demonstrado, revisar ou ainda não realizado. Não exigir nota automática, instalação ou execução. Aceitar hipóteses alternativas e decisões mais conservadoras quando fundamentadas; nunca penalizar interrupção justificada por risco.

## 8. Síntese e continuidade

Uma central de suporte não precisa resolver todos os chamados para demonstrar competência. O resultado pode ser uma função restabelecida, uma hipótese mais bem delimitada, uma incompatibilidade documentada ou um encaminhamento seguro. A qualidade está na relação entre pergunta, evidência, decisão e registro. O projeto transfere as competências de A–E para situações novas e independentes.

Próxima etapa editorial: auditoria integral desta quinta Multidisciplina. Fundamentos internos de sistemas operacionais, persistência, segurança, acessibilidade e automação serão aprofundados em outras trilhas conforme bases acadêmicas disponíveis.

## Registro editorial

Reconsultados planejamento e seções pertinentes de A–E, que recuperam as aulas-base da trilha. Projeto autoral em oito capítulos, quatro entregas, cinco chamados independentes, questão transversal de transferência e seis critérios de autoavaliação. Verificação independente JavaScript de cálculos, coerência de métricas agregadas, condições simplificadas de capacidade, etapas de imagem, incompatibilidade documental e precedência de risco. Nenhuma intervenção, medição, teste em Windows/Garuda ou recuperação real. Não reabertas apostilas originais. Nenhum ID de runtime, alteração de manifesto ou banco transversal.
