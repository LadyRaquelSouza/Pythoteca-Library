# Diagnóstico sem adivinhação — D. Periféricos, imagem e áudio

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas102 (periféricos, portas e compatibilidade), 401 (sistema operacional, interface e janelas), 403 (escala, resolução, áudio e diagnóstico); unidade A. B e C não são pré-requisitos.
**Áreas:** Arquitetura de Computadores e Sistemas Operacionais. Windows 11 como referência acadêmica; equivalências funcionais em Linux/KDE são opcionais. Todas as atividades podem ser resolvidas por escrito.

## Problema condutor

Chamado fictício C03: na estação E01, o aplicativo X não reproduz som no fone USB pretendido. Outros aplicativos reproduzem som. A pessoa suspeita de defeito no fone ou driver. Como delimitar a falha e escolher uma intervenção fundamentada?

## Objetivos

- Relacionar conexão física, reconhecimento, configuração, aplicativo e função de entrada/saída.
- Distinguir saída selecionada, volume geral, volume por aplicativo e estado de reprodução.
- Investigar microfone separadamente da reprodução, respeitando permissões e privacidade.
- Diferenciar resolução, escala, zoom e organização de janelas.
- Planejar comparações e testes cruzados com controles e limites explícitos.
- Registrar intervenção reversível, reteste e conclusão limitada à função observada.

## 1. Um periférico pode reunir várias funções

A aula102 classifica periféricos pelo fluxo de informação: entrada, saída ou ambos. Um monitor com câmera pode apresentar imagem e fornecer entrada de vídeo; um headset com microfone pode reproduzir e captar áudio. O funcionamento de uma função não comprova o da outra.

A aula401 distingue sistema operacional, interface gráfica e aplicativo. A aula403 mostra configurações de tela, som, entradas, saídas e mixer. A conexão física permite comunicação, mas configuração e seleção de dispositivos também determinam a função utilizada. Um aplicativo pode escolher uma saída diferente da saída padrão do sistema, se o ambiente oferecer essa possibilidade.

Mapa de investigação, não uma sequência física universal:

| Dimensão | Pergunta |
|---|---|
| Alimentação e conexão | Há condições físicas de funcionamento, sem sinais de risco? |
| Reconhecimento | O sistema apresenta o dispositivo ou função procurada? |
| Configuração do sistema | Está selecionado para a função desejada? |
| Configuração do aplicativo | O aplicativo usa o dispositivo e está autorizado quando necessário? |
| Tarefa e resultado | Há sinal de entrada ou saída esperado na condição examinada? |

Reconhecimento não garante reprodução, captação ou compatibilidade integral. Um conector USB-C não garante vídeo, áudio ou todas as funções da família USB. Recuperar documentação dos modelos exatos se necessário; aprofundamento em E.

Não desmontar equipamento, forçar conectores, modificar firmware, remover drivers ou desativar proteções. Interromper diante de sinais de risco físico. Não desconectar armazenamento durante gravação. Para áudio, começar com volume confortável, sem aumentos bruscos nem testes em volume elevado.

## 2. Saída de áudio: delimitar o fluxo

A aula403 distingue volume geral, saída selecionada, mixer por aplicativo e sons do sistema. O áudio de um aplicativo só pode ser ouvido quando há reprodução efetiva, caminho de saída funcional e condições de volume adequadas. A descrição didática não pretende cobrir todos os mecanismos de áudio.

| Observação | O que ajuda a investigar | Limite |
|---|---|---|
| Indicador de reprodução ativo | Aplicativo está tentando reproduzir | Não prova que som chegou ao fone |
| Dispositivo listado | Reconhecimento da função consultada | Não prova funcionamento completo |
| Outro aplicativo audível no mesmo fone | Caminho de saída funciona nessa condição | Não exclui defeito intermitente ou problema específico |
| Aplicativo X silenciado no mixer | Restrição específica de volume | Pode coexistir com outra falha |
| Saída de X diferente do fone | Roteamento incorreto para a finalidade | Depende das opções reais do ambiente |

Conferir se há mídia de treino conhecida e reprodução iniciada. Um arquivo silencioso, uma pausa ou uma fonte sem áudio pode produzir o mesmo relato. Não usar som do sistema em alto-falantes como prova de que o fone funciona: confirmar o dispositivo efetivamente utilizado.

No Windows, o conteúdo acadêmico da aula403 registra Configurações > Sistema > Som, ícone de som na barra de tarefas e mixer de volume. Windows+I abre Configurações segundo 401/403. Nomes e opções variam com edição, atualização e dispositivo. No KDE Plasma, procurar as funções correspondentes de volume, saída e aplicativos, sem presumir menus, atalhos ou backend idênticos. Não introduzimos caminhos novos não verificados.

## 3. C03: hipóteses, evidências e teste discriminante

Estação E01 fictícia, fone USB F e alto-falante S, ambos disponíveis. Aplicativos X e Y já instalados, mídia de treino M que contém áudio conhecido. Relato: X não é ouvido no fone F. Início desconhecido. Sem risco físico informado. Nenhuma alteração foi efetuada antes da observação fornecida.

Hipóteses iniciais:
- H1: caminho de saída de F indisponível de forma geral.
- H2: X não está reproduzindo ou usa fonte sem áudio.
- H3: X está silenciado ou com volume individual inadequado.
- H4: X usa saída diferente de F, quando há seleção individual.
- H5: outra condição específica de software ou dispositivo.

| Teste/observação planejada | Resultado que apoia uma hipótese |
|---|---|
| Reproduzir M em Y, conferir saída F e escutar em nível confortável | Se audível, enfraquece H1 na condição observada |
| Conferir reprodução e fonte de X | Pausa ou fonte silenciosa apoia H2 |
| Conferir mixer de X, sem alterar inicialmente | Silenciamento apoia H3 |
| Conferir saída efetiva de X, se disponível | Saída diferente apoia H4 |

As hipóteses não são mutuamente exclusivas. Não exigir reprodução real para resolver este exercício.

**Evidências fictícias fornecidas:**

| Indicador | Observação |
|---|---|
| Reconhecimento | F e S listados |
| Saída geral | F selecionado |
| Volume geral | 35%, não silenciado; nível confortável no cenário |
| Aplicativo Y | M em reprodução, saída F, volume individual 40%, não silenciado; áudio audível |
| Aplicativo X | M em reprodução, saída efetiva F, volume individual 40%, silenciamento individual ativado |
| Resultado de X | Nenhum áudio audível em F |

As porcentagens são posições ilustrativas de controles, não medidas de pressão sonora e não devem ser multiplicadas para estimar volume acústico. A mídia é a mesma; o teste cruzado mantém o fone e a fonte de treino, variando o aplicativo. As configurações individuais também diferem, portanto a comparação delimita o escopo e não isola por si só um defeito do aplicativo. Y audível em F enfraquece H1 como indisponibilidade geral naquele momento. Reprodução de M e saída F em X enfraquecem as versões simples de H2 e H4, sem garantir todo o caminho interno do aplicativo. O silenciamento de X é evidência direta de H3 como condição impeditiva nesse cenário.

Intervenção proposta e autorizada no cenário: remover somente o silenciamento individual de X, mantendo sua posição de volume em 40%, saída F e volume geral em 35%. Se houver dúvida sobre nível acústico ou risco de som inesperado, não reproduzir sem ajustar previamente para nível confortável e registrar a diferença; preservar segurança antes do controle experimental. Estado anterior registrado: X silenciado. Reversão possível: restaurar silenciamento.

**Reteste fictício:** após remover apenas o silenciamento de X, a mesma mídia passa a ser audível em F; Y continua audível. O sintoma foi resolvido na condição examinada. O resultado sustenta o papel do silenciamento individual; não comprova que todos os drivers, dispositivos, mídias ou funções de áudio estejam livres de problemas. A origem histórica do silenciamento não foi investigada.

Ficha C03: tarefa reproduzir M em F; escopo X; início desconhecido; referência Y em F; hipóteses H1–H5; evidências de reconhecimento, reprodução, rota e mixer; alteração individual e reversão descritas; reteste fornecido; sem execução real. Pendência: causa do estado anterior e eventual recorrência.

## 4. Entrada de áudio e permissões

Microfone é entrada, fone é saída. A aula403 ensina seleção e teste da entrada em Configurações > Sistema > Som e menciona permissões e seleção interna do aplicativo. Um microfone pode funcionar mesmo com a saída silenciada. Uma permissão de entrada negada não é evidência de defeito físico.

Caso independente I01, headset de treino com microfone G:

| Evidência fictícia | Observação |
|---|---|
| Reconhecimento e seleção de entrada | G listado e selecionado |
| Indicador de entrada do sistema | Varia com sinal de treino autorizado |
| Aplicativo Z | G selecionado; acesso ao microfone negado pela política fornecida |
| Resultado em Z | Não recebe sinal |

O indicador do sistema apoia captação em G nas condições observadas, não certifica qualidade de gravação. A política fornecida explica impedimento em Z. Verificar se a tarefa realmente necessita de microfone e se há autorização para seu uso. Em ambiente administrado, encaminhar solicitação ao responsável; não contornar a política. Em ambiente próprio, eventual permissão deve ser específica e consciente, não concessão ampla a todos os aplicativos. Não gravar pessoas, reuniões ou dados privados. Para a atividade escrita, nenhuma permissão será alterada.

Caso distinto: indicador de entrada não varia. Verificar seleção, nível de entrada, conexão e fonte de sinal, sem concluir imediatamente falha do microfone. Um medidor imóvel também pode decorrer de silenciamento, configuração, ausência de sinal ou limitação da ferramenta. Não medir entrada usando apenas o volume de saída.

## 5. Imagem: quatro controles diferentes

A aula403 distingue escala de resolução e a aula401 distingue organização de janelas. Acrescentamos comparação de escopos para diagnóstico.

| Controle | Efeito pretendido | Não equivale a |
|---|---|---|
| Resolução configurada | Dimensões em pixels da imagem de saída | Tamanho físico do monitor |
| Escala do sistema | Tamanho aparente de elementos compatíveis da interface | Aumento de pixels físicos |
| Zoom do aplicativo | Ampliação de conteúdo no contexto do aplicativo | Alteração global da tela |
| Organização de janelas | Distribuição e dimensões das janelas | Mudança de resolução ou escala |

Exemplo didático: saída 1920×1080, escala 100% ou 125%. Mantendo a mesma resolução, 1920×1080 = 2.073.600 posições de pixels na imagem configurada nas duas condições. Em um modelo simplificado de escala uniforme, 1920/1,25 = 1536 e 1080/1,25 = 864 unidades lógicas disponíveis antes de barras, margens e outras restrições. Não é promessa de área útil real; arredondamento, aplicações, escala por monitor e implementação podem variar. A escala não altera a quantidade física de pixels do painel. Se a saída passar a 1280×720, o quadro configurado contém 921.600 posições de pixels; isso não transforma fisicamente o painel.

Casos independentes:
- Texto pequeno em vários aplicativos, monitor correto, resolução recomendada: investigar escala e acessibilidade, sem reduzir resolução automaticamente.
- Texto pequeno apenas dentro de um documento: conferir zoom do aplicativo antes de mudar configuração global.
- Janelas sobrepostas: organizar janelas; não confundir Snap Layouts com alteração de pixels.
- Imagem ausente apenas no monitor externo: investigar alimentação, entrada selecionada no monitor, conexão, reconhecimento, configuração de tela e compatibilidade. Não concluir defeito somente pela tela escura.

Caminho acadêmico documentado em 403: Configurações > Sistema > Tela. Conferir o monitor selecionado e a resolução recomendada. Não forçar modo incompatível nem alterar configuração de terceiro. Mudanças de tela podem dificultar recuperação da interface; somente propor ajuste quando houver autorização, estado anterior conhecido e possibilidade segura de retorno. Nesta unidade, trabalhar com dados fornecidos, sem exigir alteração real.

## 6. Teste cruzado e interpretação de limites

Teste cruzado varia um elemento relevante, mantendo os demais comparáveis quando possível. Não exige possuir periférico extra. Um resultado pode ser inconclusivo.

Caso fictício independente P01: mouse externo A não responde na porta U1; mouse B conhecido funciona em U1. Com outra porta U2 compatível, A funciona. Não houve alteração de driver. Os dois testes externos foram fornecidos como seguros e autorizados. O que se pode concluir? A funciona em U2 e U1 funciona com B. A interação A/U1 merece investigação de compatibilidade, conexão ou condição intermitente; não está demonstrado que U1 esteja universalmente defeituosa ou A permanentemente danificado. Não insistir em trocas se houver dano físico ou risco.

Quando não há dispositivo alternativo, registrar teste indisponível. Comparar outro aplicativo já disponível pode ser suficiente para delimitar escopo. Não instalar utilitário, forçar encaixe, desconectar dispositivos com gravações pendentes ou tocar componentes internos energizados. Reinstalação de driver não é teste inicial; exigiria evidência, documentação, autorização e plano de recuperação, fora da prática desta trilha.

Checklist da investigação: função desejada; dispositivo e contexto; risco; reconhecimento; configuração do sistema e do aplicativo; previsão do teste; evidência; conclusão delimitada; alteração mínima autorizada; estado anterior; reteste equivalente. Distinguir solução de função específica de certificação de toda a máquina. Se não houver evidência suficiente, escalonar sem inventar causa.

## 7. Atividades de aplicação

Dez atividades autorais opcionais, em cenários fictícios independentes salvo indicação.

### D1. Função e dispositivo
Um monitor com câmera apresenta imagem, mas não fornece vídeo da câmera ao aplicativo. A saída visual comprova funcionamento da entrada?
Pista: classificar fluxo, não apenas equipamento.
Solução: não. Imagem do monitor é saída; câmera é entrada. Investigar reconhecimento, seleção, permissões e aplicativo da câmera separadamente.

### D2. Comparação no mesmo fone
Y reproduz mídia em alto-falante S, mas X não é ouvido no fone F. Esse teste enfraquece indisponibilidade geral de F?
Pista: compare a saída efetivamente usada.
Solução: não diretamente. A evidência demonstra reprodução em S; falta observar F em condição comparável. Não concluir defeito de X nem de F.

### D3. Interpretar C03
Quais evidências apoiam H3 e enfraquecem H1? Qual intervenção mínima e reversão?
Pista: mixer individual e comparação Y/F.
Solução: X silenciado individualmente; Y audível no mesmo F. Remover somente silenciamento de X em nível seguro e autorizado; estado anterior permite restaurá-lo. Retestar mesma mídia e saída.

### D4. Duas causas simultâneas
X está silenciado e usa S, embora a finalidade seja ouvir em F. Remover somente silenciamento garante som em F?
Pista: configuração e rota são condições distintas.
Solução: não. Pode reproduzir em S se as demais condições permitirem. Registrar as duas divergências; corrigir uma por vez quando seguro e autorizado, conferir rota e retestar. Não atribuir solução a uma alteração não testada.

### D5. Entrada e permissão
Em I01, indicador de entrada varia, mas Z tem acesso negado. Qual é a prioridade?
Pista: política fornecida é evidência, não defeito.
Solução: verificar necessidade e autorização de uso; encaminhar ao responsável quando administrado. Não contornar política nem conceder acesso geral. Captação no sistema não implica acesso em Z.

### D6. Escala e pixels
Uma saída permanece 1920×1080 enquanto a escala passa de 100% para 125%. Quantas posições de pixels tem o quadro configurado? O painel ganhou pixels físicos?
Pista: multiplicar as dimensões, não a escala.
Solução: 2.073.600 nas duas condições; não. Escala muda representação dos elementos compatíveis, não quantidade física de pixels.

### D7. Escolher o escopo de ajuste
Somente o conteúdo de um PDF está pequeno; menus e outros aplicativos estão legíveis. Qual controle investigar primeiro?
Pista: escopo local versus global.
Solução: zoom do visualizador ou documento. Não alterar resolução ou escala global por padrão. Conferir se o aplicativo disponibiliza ajuste e preservar preferências de terceiros.

### D8. Interpretar teste cruzado
Em P01, A funciona em U2 e B funciona em U1. Pode-se concluir que A está permanentemente danificado ou que U1 nunca funciona?
Pista: interpretar evidências positivas delimitadas.
Solução: não. Ambas as afirmações universais são enfraquecidas. Investigar interação A/U1, compatibilidade e condições; não afirmar causa única.

### D9. Risco físico
Um periférico apresenta cheiro de queimado durante uso. O colega sugere conectar outro dispositivo à mesma porta para comparar.
Pista: risco tem precedência.
Solução: interromper uso e procurar avaliação qualificada. Não reproduzir, trocar cabos ou testar outro dispositivo nessa condição.

### D10. Relatório de transferência
Um aplicativo não emite som. Saída desejada está listada, mas não sabemos se há reprodução, qual a saída efetiva nem volume individual. Proponha ficha mínima e decisão.
Pista: não medido não significa condição normal.
Solução: registrar tarefa, dispositivo desejado e escopo; reconhecimento observado; reprodução, rota e mixer desconhecidos; verificar risco e autorização, observar essas três condições e comparar com fonte conhecida no mesmo dispositivo se seguro. Não declarar driver defeituoso, não reinstalar e não registrar reteste inexistente.

## 8. Síntese e continuidade

O caminho de entrada/saída envolve recursos físicos e decisões de software. Diagnóstico delimita função, conexão, reconhecimento, configuração, aplicativo e resultado, respeitando particularidades de cada ambiente. Teste cruzado informa relações específicas e não prova saúde integral. Uma alteração fundamentada deve ter reteste e possibilidade de reversão.

E retomará compatibilidade, interconexões e intervenção segura, com caso C04 de armazenamento. Aprofundamentos de drivers, formatos de áudio digital e acessibilidade ficarão para competências posteriores, sem transformar esta unidade em manutenção invasiva.

## Registro editorial

Reconsultados capítulos pertinentes de 102,401 e os seis capítulos de 403, além do planejamento. Recuperação acadêmica: periféricos, portas, interface, janelas, escala/resolução, saída/entrada, mixer e caminhos documentados. Complemento autoral: C03, I01, P01, mapa de investigação, cálculos de escala e dez exercícios. Modelo independente JavaScript verificou cálculos e decisões condicionais simplificadas dos cenários de saída, entrada, teste cruzado e triagem. Não é simulação física ou de backend de áudio. Não executados testes em Windows/Garuda, alterações de configuração, gravações ou diagnósticos reais. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
