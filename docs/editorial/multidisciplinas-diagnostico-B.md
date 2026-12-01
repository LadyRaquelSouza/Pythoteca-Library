# Diagnóstico sem adivinhação — B. Desempenho: CPU, memória e espera

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas103 (CPU, hierarquia de memória, RAM, armazenamento e diagnóstico), 106 (latência, vazão e gargalos), 401 (janelas e multitarefa); unidade A.
**Áreas:** Arquitetura de Computadores e Sistemas Operacionais. Atividades por escrito; nenhuma medição ou alteração real obrigatória.

## Problema condutor

Chamado fictício C01: na estação E01, abrir o mesmo conjunto de documentos locais demora mais quando várias aplicações estão abertas. Uma pessoa sugere comprar um processador; outra recomenda memória. Como avaliar essas hipóteses antes de gastar dinheiro ou alterar o equipamento?

## Objetivos

- Distinguir duração de tarefa, utilização, capacidade disponível, atividade e espera.
- Interpretar utilização agregada e por contexto de hardware sem confundi-la com desempenho.
- Diferenciar memória ocupada, memória disponível, swap alocado e transferências de páginas.
- Relacionar vazão e latência à atividade de armazenamento sem presumir defeito.
- Comparar medições simultâneas em condições declaradas e justificar hipóteses concorrentes.
- Propor decisões e retestes seguros, inclusive quando ainda não há evidência para upgrade.

## 1. Recuperação acadêmica e pergunta de desempenho

A aula103 explica que CPU, memória e armazenamento cooperam. A aula106 distingue taxa de transferência de latência e mostra que caminhos de comunicação podem limitar uma tarefa. A aula401 ensina que minimizar não encerra necessariamente uma aplicação; janelas visíveis não são inventário completo de atividade.

No gabarito acadêmico recuperado em 103 (apresentação A01, slide 29), lentidão com vários programas abertos destaca RAM e admite CPU em alguns casos; falta de espaço aponta para HD ou SSD; alterações não salvas dependem da memória volátil. Preservar esse conhecimento para o curso. O complemento desta unidade é investigar qual hipótese as evidências de um chamado concreto sustentam, sem transformar o gabarito em diagnóstico universal.

Desempenho é relativo à tarefa e ao objetivo. Uma tarefa interativa pode exigir resposta rápida; uma cópia grande pode exigir alta vazão. Gargalo é recurso ou condição que limita o trabalho naquela situação, não necessariamente uma peça defeituosa. Aplicação aguardando dados, concorrência, sincronização e outros fatores também podem limitar o progresso. Não se presume uma única causa.

## 2. CPU: o que a porcentagem representa?

Utilização de CPU é um indicador de atividade durante um intervalo, conforme a convenção da ferramenta. Não representa diretamente quantidade de instruções concluídas, velocidade da máquina ou porcentagem de vida útil consumida. Frequência, arquitetura, trabalho e paralelismo influenciam o resultado. Uma CPU ocupada durante tarefa exigente pode estar funcionando normalmente.

E01 possui quatro núcleos físicos e oito contextos de hardware, conforme planejamento fictício. Para o exercício, definir utilização agregada como média aritmética das oito porcentagens de atividade, medidas no mesmo intervalo. Não é definição universal de ferramenta. Uma thread de software não é um contexto de hardware; o sistema pode distribuir ou migrar trabalho entre contextos. Contextos de um núcleo podem compartilhar recursos.

| Contexto lógico | Utilização média fictícia (%) |
|---|---:|
| L0 | 100 |
| L1 | 0 |
| L2 | 0 |
| L3 | 0 |
| L4 | 0 |
| L5 | 0 |
| L6 | 0 |
| L7 | 0 |

Média = 100 / 8 = 12,5%. Uma atividade que depende de uma sequência de execução ocupada pode ficar limitada mesmo que a média agregada seja baixa. Este exemplo não demonstra que a tarefa real usa exatamente uma thread nem que oito contextos equivalem a oito núcleos independentes. Para atribuir a limitação à tarefa, relacionar atividade por contexto e por aplicação, duração e comportamento durante o atraso; considerar migração e outras causas.

Não somar percentuais de ferramentas com escalas distintas. Uma ferramenta pode normalizar por capacidade lógica total; outra pode expressar atividade em múltiplos de um contexto. Conferir unidade e definição antes de comparar.

## 3. RAM: ocupação não é pressão

A aula103 distingue RAM de armazenamento e explica que memória virtual não transforma SSD em RAM física. Cache pode utilizar memória que o sistema consegue reaproveitar. A quantidade ocupada, sozinha, não informa a dificuldade de atender novas necessidades.

| Indicador | Pergunta que ajuda a responder | Limite |
|---|---|---|
| RAM instalada (GiB) | Qual capacidade física de referência? | Não é quantidade disponível |
| RAM disponível (GiB) | Quanto o sistema estima poder disponibilizar segundo sua definição? | Não é necessariamente RAM totalmente vazia |
| Swap ocupado (GiB) | Quanto da área de troca está em uso segundo a ferramenta? | Não demonstra transferências intensas neste instante |
| Transferências de troca por segundo (MiB/s) | Há movimentação atual de dados envolvendo swap? | Não representa toda a atividade de memória ou armazenamento |

Neste material, swap ocupado é valor de ocupação reportado, e atividade de troca é soma ilustrativa de leituras e escritas entre RAM e área de troca em armazenamento, excluindo outros tipos de paginação. Não confundir com taxa de faltas de página: nem toda falta de página implica acesso ao disco. Sistemas podem usar compressão ou outros mecanismos de memória; não presumir que ferramentas exibem métricas equivalentes. Aprofundamento de mecanismos internos fica para SO.

Cenários independentes: RAM de 8 GiB com 0,4 GiB completamente livre, 3,0 GiB disponíveis por estimativa da ferramenta, 1 GiB de swap ocupado e atividade de troca medida de 0 MiB/s no intervalo. Não há evidência de troca intensa atual. Já disponibilidade de 0,2 GiB acompanhada de troca frequente, atrasos e espera no armazenamento apoia investigar pressão de memória. Esses valores são fictícios, não limiares de normalidade. Um valor arredondado a zero não garante inexistência de qualquer operação; observar intervalo e resolução do indicador.

## 4. Armazenamento: capacidade, atividade e espera

Recupere 103/106. Espaço livre mede capacidade restante; taxa de transferência mede volume por tempo; latência mede demora de uma operação. Tempo ativo de um dispositivo é, neste exercício, fração do intervalo com solicitações de E/S em andamento. Não equivale a porcentagem do espaço ocupado nem comprova defeito ou saturação de toda a capacidade do SSD.

Exemplo fictício: ler 300 MB de dados em 6 s corresponde a vazão média efetiva de 50 MB/s (decimal). Uma leitura de muitas solicitações pequenas pode ter vazão inferior a uma leitura sequencial grande, mesmo com dispositivo bastante ativo. Uma taxa alta não garante baixa latência para cada solicitação. Não deduzir número de solicitações por segundo sem conhecer seus tamanhos e condições.

A espera média por conclusão de solicitações inclui, na definição didática adotada, tempo decorrido da submissão à conclusão. Não é automaticamente tempo em que a CPU ficou parada nem parcela da duração da tarefa: operações podem ser concorrentes. Um SSD pode atender dados da aplicação e atividade de troca simultaneamente. Assim, pressão de RAM e espera de armazenamento podem coexistir e ter relação causal.

Se houver indícios de falha ou dados importantes ameaçados, aplicar triagem de A: evitar escritas e testes agressivos e escalonar. Não executar benchmark, estresse, reparo, desfragmentação ou formatação para cumprir a unidade.

## 5. C01: formular previsões e ler as evidências

E01 fictícia: 8 GiB de RAM, quatro núcleos e oito contextos, SSD com 70 GiB livres nas duas condições. Tarefa: abrir o mesmo conjunto de documentos de treino locais no mesmo editor já aberto, até todos estarem utilizáveis. Sem alterações de versão, configuração ou arquivos durante a comparação. Não é reprodução de uma falha real.

Condição R: poucas outras aplicações abertas. Condição M: várias outras aplicações abertas. Os registros foram fornecidos pelo cenário; não exigir abrir programas para provocar lentidão nem fechar trabalho não salvo. Prever antes de consultar os dados:

| Hipótese simplificada | Evidência que aumentaria seu apoio |
|---|---|
| H1: pressão de memória associada à carga adicional | Menor disponibilidade, maior atividade de troca, espera e duração maiores durante a tarefa |
| H2: limitação de processamento | Atividade elevada atribuível à tarefa em contextos relevantes, coincidindo com atraso, sem evidência predominante de espera |
| H3: espera por armazenamento independente de troca | Maior demora de E/S associada a acessos da tarefa ou de outros programas, sem aumento relevante de troca |
| H4: outra condição de software ou ambiente | Atrasos sem correspondência suficiente com os indicadores acima; evidências específicas adicionais |

Hipóteses não são mutuamente exclusivas. Nenhuma previsão isolada é condição necessária e suficiente para diagnóstico.

Evidências fictícias: três tentativas em cada condição, intercaladas. Duração medida desde solicitação até conjunto utilizável. Métricas de atividade resumem o intervalo de execução de cada tentativa; a tabela mostra médias temporais e estimativas fornecidas para a segunda tentativa de cada condição, e não médias das três tentativas. Memória disponível e swap ocupado são observações representativas no meio dessa tentativa. Espera média calculada sobre solicitações concluídas no intervalo. Não presumir que o estado do cache, carga de fundo ou temperatura permaneceu perfeitamente igual.

| Tentativa | R (s) | M (s) |
|---|---:|---:|
| 1 | 10 | 38 |
| 2 | 11 | 42 |
| 3 | 10 | 40 |

| Indicador da tentativa 2 | R | M |
|---|---:|---:|
| CPU agregada (%) | 24 | 28 |
| Maior média individual de contexto (%) | 52 | 64 |
| RAM disponível (GiB) | 3,1 | 0,2 |
| Swap ocupado (GiB) | 0,5 | 2,2 |
| Atividade de troca (MiB/s) | 0,1 | 18 |
| Tempo ativo SSD (%) | 22 | 92 |
| Espera média E/S (ms) | 1,5 | 24 |
| Espaço livre SSD (GiB, arredondado) | 70 | 70 |

Medianas de duração: R=10 s, M=40 s. A tarefa durou quatro vezes mais na mediana de M. A tentativa 2 apresenta disponibilidade menor e atividade de troca maior em M, junto com maior atividade e espera do SSD. H1 ganha apoio; H3 continua possível, mas não se pode atribuir toda a espera a armazenamento independente de troca. A observação enfraquece uma explicação exclusivamente baseada em CPU agregada saturada; não exclui picos, limitação de thread, carga de software, frequência ou outras condições. Não há atribuição de atividade por aplicativo, nem medição térmica, nem rastreamento de solicitações individuais.

O espaço livre semelhante não explica por si só a diferença de duração. Os valores de atividade de troca e espera são da segunda tentativa; não os atribuir às medianas das três tentativas nem presumir que representem todos os instantes. A estação pode ter armazenamento lento mesmo com espaço disponível. Não concluir que SSD está defeituoso ou que exatamente 18 MiB/s de troca causaram todo o atraso.

## 6. Decisão, reteste e uso opcional de ferramentas

A ação inicial é verificar se a tarefa pode ser organizada com menos carga concorrente, sem encerrar trabalho não salvo, interromper serviços, apagar dados ou provocar o estado problemático. Se houver uma aplicação de treino conhecida, sem gravações pendentes, que o usuário autorize fechar normalmente, a mudança pode ser registrada. Se não houver condição segura, manter apenas a comparação fornecida. Uma redução da carga pode alterar CPU, RAM, armazenamento e cache simultaneamente; melhora não prova mecanismo exclusivo.

Ficha complementar C01: origem do relato fictício; tarefa e intervalo definidos na seção 5; referência R mediana 10 s; M mediana 40 s; hipóteses H1–H4; evidências da tentativa 2; interpretação favorável a pressão de memória, sem causa exclusiva; sem intervenção real; sem reteste pós-correção; pendências: atribuição por aplicação, repetição em condição comparável e observação temporal durante o atraso.

Para recomendar upgrade de RAM, seria necessário demonstrar demanda representativa e recorrente, insuficiência de disponibilidade acompanhada de efeitos na tarefa, avaliar alternativas de organização e confirmar compatibilidade da plataforma e benefício esperado. Para recomendar CPU ou SSD, investigar sua contribuição à limitação e comparar requisitos da tarefa. Não há especificações completas da placa-mãe E01. Não indicar compra concreta neste exemplo.

Prática externa opcional: a aula103 menciona Gerenciador de Tarefas do Windows e Monitor do Sistema do KDE. Se já disponíveis, observar indicadores de leitura durante uma tarefa normal e segura, registrando definição, unidade, intervalo e ferramenta. Não fornecer comandos administrativos ou caminhos dependentes de versão; nem todos os indicadores da tabela didática aparecem em toda instalação. Se indisponível, registrar não medido. Não confundir porcentagens ou nomes de plataformas, não publicar capturas com nomes de arquivos, contas ou dados pessoais. Não alterar prioridades, matar processos, configurar swap ou instalar monitor para este exercício.

## 7. Atividades de aplicação

Dez atividades autorais opcionais. Salvo indicação, situações fictícias independentes.

### B1. Média que esconde atividade
Oito contextos apresentam médias 100,80,0,0,0,0,0,0%. Calcule a média agregada simplificada e explique o limite.
Pista: somar e dividir pelo número de contextos.
Solução: 180/8=22,5%. Atividade concentrada pode ficar escondida na média; não identifica a tarefa responsável nem equivale a porcentagem de desempenho físico.

### B2. CPU alta durante tarefa
Durante uma tarefa exigente, CPU agregada fica em 96%, tarefa termina corretamente e sem atraso em relação à referência. Isso prova defeito?
Pista: utilização descreve atividade, não falha.
Solução: não. A carga elevada pode ser esperada. Comparar objetivo, duração e condições; não trocar componente por porcentagem isolada.

### B3. RAM ocupada e disponível
Em 8 GiB, a ferramenta informa 0,4 GiB completamente livre e 3,0 GiB disponíveis. Por que não usar apenas o primeiro número?
Pista: memória reaproveitável pode integrar disponibilidade.
Solução: disponibilidade estimada pode incluir memória recuperável, conforme ferramenta. Investigar demanda, troca e atraso; não declarar falta de RAM pela memória completamente livre.

### B4. Swap ocupado sem atividade
Há 2 GiB de swap ocupado e taxa medida de troca 0 MiB/s por 20 s. Qual conclusão é sustentada?
Pista: estoque e fluxo.
Solução: ocupação reportada de 2 GiB; nenhuma atividade detectada pela métrica no intervalo e resolução observados. Isso não prova troca intensa atual nem garante ausência futura de pressão.

### B5. Espaço e velocidade
Um SSD com 200 GiB livres responde lentamente a pequenas leituras. Outro tem 5 GiB livres e abre os arquivos de treino sem atraso. O que esses dados distinguem?
Pista: capacidade não é latência.
Solução: disponibilidade de espaço e duração de acesso são propriedades diferentes. Nenhum exemplo prova defeito ou segurança de gravar determinado volume; conferir requisitos, atividade e espera.

### B6. Vazão efetiva
Em uma leitura fictícia, 480 MB são lidos em 12 s. Calcule a taxa média decimal. Ela prova que a interface é limitada a esse valor?
Pista: volume dividido por tempo.
Solução: 40 MB/s. É vazão efetiva desta operação, não especificação de interface nem identificação do gargalo.

### B7. Comparar C01
Calcule medianas e razão M/R da seção 5. Quais três indicadores sustentam investigação de memória e espera?
Pista: disponibilidade, fluxo de troca e latência.
Solução: 10 s e 40 s, razão 4. Disponibilidade 3,1→0,2 GiB; troca 0,1→18 MiB/s; espera 1,5→24 ms. H1 ganha apoio, sem comprovar causa exclusiva.

### B8. Distinguir espera independente
Em cenário distinto, memória disponível permanece 3 GiB, troca medida fica em 0 MiB/s, e espera de E/S aumenta durante abertura de arquivos. Qual hipótese investigar e qual limite?
Pista: ausência de troca detectada não exclui toda limitação de memória.
Solução: investigar acessos de armazenamento e atribuição à tarefa ou concorrentes. Não há evidência de troca intensa nesse intervalo; não excluir outras causas ou concluir falha física.

### B9. Reteste sem confundir variáveis
Após fechar várias aplicações e mudar configuração gráfica, duração diminui. O que registrar antes de recomendar RAM?
Pista: intervenções simultâneas.
Solução: registrar mudanças, condições e melhora; não atribuir benefício a RAM isoladamente. Planejar comparação segura e representativa com menos variáveis, preservar trabalho e verificar evidências de pressão. Não reproduzir situação arriscada.

### B10. Informação insuficiente
Uma pessoa mostra captura com CPU 15%, RAM 95% e SSD 100% ativo, sem tarefa, duração, memória disponível ou atividade de troca. Qual diagnóstico e próximo passo?
Pista: uma captura isolada não estabelece relação temporal ou causa.
Solução: diagnóstico inconclusivo. Delimitar tarefa e risco; obter referência e indicadores definidos durante o sintoma, inclusive por contexto, memória disponível, troca e espera, quando disponíveis. Não prescrever upgrade ou reparo.

## 8. Síntese e continuidade

Utilização, capacidade, latência e vazão descrevem aspectos diferentes. O diagnóstico compara tarefa, intervalo, contexto e evidências simultâneas. Uma porcentagem isolada não demonstra gargalo nem defeito. A escolha de intervenção depende de segurança, repetição e adequação à tarefa.

C investigará arquivos, espaço, caminhos, permissões e reconhecimento; não depende de B, mas complementa a interpretação de armazenamento. D abordará periféricos e configurações. E reunirá compatibilidade e decisões de intervenção após B,C,D.

## Registro editorial

Reconsultados capítulos pertinentes de 103,106,401, planejamento e unidade A. Recuperação acadêmica: funções de CPU, memória, armazenamento, hierarquia, unidades, latência, taxa, multitarefa e gabarito de diagnóstico. Complemento autoral: convenções de métricas, caso C01, dados sintéticos, hipóteses, ficha, retestes e dez atividades. Verificação independente em JavaScript dos cálculos, coerência das médias agregadas com maior média de contexto, limites de capacidades e distinção entre ocupação e atividade. Nenhuma medição, intervenção, benchmark ou execução em Windows/Garuda. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
