# Diagnóstico sem adivinhação — plano curricular

Registro: 30/11/2026. Estado: produção editorial em andamento; unidades A e B escritas, C–F planejadas. Quinta Multidisciplina da carteira principal. CI da auditoria da quarta trilha aprovada (46543068453). Complemento autoral, fora do manifesto distribuído.

## Fundamentação e fronteiras

Reconsultados objetivos, capítulos e trechos pertinentes de 101,102,103,106,401,402,403. A aula101 recupera sistema computacional e diagnóstico inicial; 102 trata compatibilidade física, elétrica, lógica e operacional, periféricos e refrigeração; 103 distingue processamento, RAM, memória virtual, cache e armazenamento; 106 trata largura, vazão, latência e gargalos; 401 distingue sistema, interface e aplicativo; 402 trata arquivos, pastas, atalhos e exclusão; 403 distingue escala/resolução, entrada/saída de áudio e investigação por hipóteses. As apostilas originais não foram reabertas nesta rodada. Os módulos da Library são a base imediata; recuperar capítulos integrais relevantes antes de cada unidade.

Aprofundar metodologia de suporte: descrever tarefa e sintoma com precisão, estabelecer linha de base, formular hipóteses concorrentes, escolher teste que discrimine causas, registrar evidência, mudar uma variável por vez quando viável, comparar antes/depois e distinguir resolução do sintoma de confirmação de causa. Não reapresentar todo o conteúdo de hardware ou atalhos. Não confundir diagnóstico de funcionamento do sistema com compilação e lógica de programas, já tratados na terceira Multidisciplina. Persistência/backup, segurança, entrega reproduzível e internals de sistemas operacionais terão trilhas próprias.

Windows é referência acadêmica para caminhos já documentados em 401–403, distinguindo versão e contexto. Linux/KDE Plasma (incluindo Garuda) é complemento de portabilidade conceitual, não novo conteúdo obrigatório do curso. Utilizar nomes de funções, não presumir menus idênticos. Se comandos ou caminhos específicos dependentes de versão forem acrescentados, verificar documentação confiável antes de publicar, declarar plataforma e distinguir leitura de alteração. Não exigir terminal, acesso de administrador, instalação de ferramentas, Python, Java, desmontagem ou equipamento adicional. Todos os exercícios devem ter alternativa escrita baseada em evidências fornecidas. Não alegar teste em Windows/Garuda sem execução.

## Política transversal de segurança

Ordem de decisão: interromper diante de risco físico/elétrico ou ameaça aos dados; observar e registrar estado; usar testes de baixo impacto; propor intervenção reversível com estado anterior identificado; retestar a mesma tarefa; escalonar quando evidência ou competência insuficiente.

Não abrir fonte de alimentação, realizar medições elétricas, mexer em conectores internos energizados, provocar sobrecarga/temperatura, desativar proteções, alterar firmware/BIOS, formatar/inicializar unidades, executar reparos de disco, modificar partições, remover drivers ou apagar arquivos para testar. Não tratar reiniciar, encerrar processo ou desconectar armazenamento como ação sem efeito: considerar trabalho não salvo, gravações e remoção segura. Se houver cheiro de queimado, fumaça, líquido, bateria deformada ou aquecimento anormal acompanhado de sinais de risco, interromper uso e buscar avaliação qualificada; não exigir reprodução. Se houver sinais de falha de armazenamento ou dados importantes inacessíveis, evitar escritas/testes agressivos e procurar preservação/recuperação apropriada. Não prometer que backup pode ser produzido sem risco em dispositivo degradado.

Testes hipotéticos e medições fornecidas serão explicitamente identificados como fictícios. Usar valores ilustrativos, não limiares universais. Sem testes de estresse, benchmark obrigatório, download de utilitários ou coleta de informações pessoais. Evidências compartilhadas em atividades devem ser anonimizadas.

## Cenário condutor

Laboratório fictício de suporte, com estação E01, 4 núcleos físicos e 8 contextos de hardware, 8 GiB de RAM, armazenamento SSD, monitor externo e fone USB. Modelo, sistema e firmware não especificados: características não autorizam concluir compatibilidade real. Três chamados independentes, não uma sequência causal obrigatória:
- C01: tarefa de abrir o mesmo conjunto de documentos demora quando várias aplicações estão abertas.
- C02: arquivo não pode ser salvo em determinado destino; distinguir espaço, caminho, permissões e falha do dispositivo.
- C03: um aplicativo não reproduz som no fone desejado, mas outros sons funcionam.

Caso de compatibilidade separado C04: unidade M.2 não aparece na interface de arquivos; não presumir que é NVMe ou que precisa de formatação. O conjunto de evidências será desenvolvido nas unidades; resultados conhecidos em exemplos devem ser apresentados após a pergunta ou em seção de solução, permitindo raciocínio sem adivinhação.

Ficha padrão: identificador do chamado; tarefa e sintoma observável; início/frequência/escopo; ambiente e mudanças conhecidas; risco; linha de base; hipóteses H1/H2/H3; teste proposto e resultado esperado sob cada hipótese; evidência observada ou fornecida; interpretação e hipóteses ainda abertas; intervenção autorizada e reversão; reteste equivalente; conclusão provisória e pendências. Diferenciar não observado, não medido, não aplicável e ausência constatada.

## Unidades e dependências

| Unidade | Aulas-base diretas | Dependências internas | Etapa de elegibilidade | Conexão nova |
|---|---|---|---:|---|
| A. Do sintoma à hipótese testável | 101, 401 | Nenhuma | 1 | Descrição operacional, linha de base, hipóteses concorrentes, teste discriminante, segurança e registro. |
| B. Desempenho: CPU, memória e espera | 103, 106, 401 | A | 3 | Carga representativa, observações simultâneas, memória disponível, atividade de paginação, armazenamento, comparação controlada. |
| C. Arquivos, armazenamento e reconhecimento | 102, 103, 402 | A | 2 | Capacidade versus acesso, camada de arquivo versus dispositivo, caminho, evidência de reconhecimento, preservação dos dados. |
| D. Periféricos, imagem e áudio | 102, 401, 403 | A | 3 | Fluxos de entrada/saída, seleção de dispositivo, escala versus resolução, mixer, teste cruzado e permissões. |
| E. Compatibilidade, interconexões e intervenção segura | 102, 103, 106, 403 | B, C, D | 3 | Níveis de compatibilidade, limitações de caminho, documentação, intervenção reversível, teste pós-correção, escalonamento. |
| F. Projeto integrador: relatório de diagnóstico | Bases anteriores | A, B, C, D, E | 3 | Chamado fictício com sintomas independentes, hipóteses, evidências progressivas, decisões justificadas, reteste e limites. |

Ordem recomendada A→B→C→D→E→F; B,C,D independentes entre si após A. A elegível na etapa 1, C na 2, B/D/E/F na 3. Nenhuma outra Multidisciplina é pré-requisito. Elegibilidade pedagógica não é bloqueio técnico.

## Direção de produção

### A. Do sintoma à hipótese testável
Reconsultar 101/401. Distinguir relato, observação, hipótese, evidência e conclusão. Reformular “computador lento” como tarefa, duração, contexto e comparação. Distinguir interface travada de sistema inteiro indisponível, sem prometer identificar causa pela aparência. Construir tabela de previsões sob hipóteses concorrentes e teste de baixo impacto. Introduzir linha de base, variáveis de controle, repetição, observação negativa versus ausência de medição, decisão de interromper. Exemplo fictício de aplicativo lento com outros aplicativos responsivos. Hipóteses não precisam ser mutuamente exclusivas; teste pode ser inconclusivo. Exercícios com evidências fornecidas e ficha completa.

### B. Desempenho: CPU, memória e espera
Reconsultar 103/106/401. Comparar a mesma tarefa em condições controladas, registrando duração, utilização de CPU agregada e por contexto quando disponível, memória disponível e atividade de paginação, atividade e espera de armazenamento. CPU agregada baixa não exclui gargalo de thread; um contexto ocupado em oito representa aproximadamente 12,5% da capacidade lógica sob convenção simplificada de médias iguais, não medida universal de desempenho nem equivalência entre contextos e núcleos. RAM ocupada não prova pressão; swap alocado não prova paginação intensa atual. Distinguir armazenamento cheio de armazenamento lento; taxa e latência, espera e capacidade. Tabelas sintéticas com unidades explícitas, intervalo de observação e carga comparável. C01: comparar condições de poucas/muitas aplicações sem encerrar trabalho não salvo; fornecer dados ilustrativos, não exigir reproduzir carga. Sem concluir necessidade de comprar RAM/SSD por um indicador isolado. Introduzir monitor de recursos conceitualmente; caminhos de ferramentas específicos só após verificação.

### C. Arquivos, armazenamento e reconhecimento
Reconsultar 102/103/402. Distinguir arquivo, pasta, atalho, volume acessível, dispositivo físico, capacidade livre e permissões. Não aprofundar sistemas de arquivos ou montagem interna ainda. C02: destino específico não permite salvar; conferir destino real, espaço, mensagem e escopo; comparar salvamento hipotético de arquivo de treino em local autorizado, sem modificar arquivo original. Se dados importantes ou suspeita de falha, somente observação segura e escalonamento. Cópia, sincronização, backup e recuperação não equivalentes; aprofundamento reservado. Comparar dispositivo não reconhecido, dispositivo reconhecido sem volume disponível e volume acessível sem arquivo esperado; ausência na interface não prova inexistência física. Não inicializar/formatar, reparar ou mudar partição. Exercício de evidências em camadas e identificação de caminho errado.

### D. Periféricos, imagem e áudio
Reconsultar 102/401/403. Fluxo conexão/alimentação→reconhecimento→configuração do sistema→aplicativo→entrada/saída; usar como mapa, não sequência universal. C03: som de outros aplicativos funciona, testar saída escolhida, reprodução e volume específico; distinguir evidência de funcionamento parcial de garantia de integridade do hardware. Microfone: entrada, nível, permissão, dispositivo do aplicativo; não gravar pessoas nem mudar permissões amplamente. Imagem: escala, resolução, zoom do aplicativo e organização de janelas; monitor correto, configuração recomendada e possibilidade de reversão; não forçar modo incompatível. Teste cruzado com dispositivo/cabo conhecido somente quando disponível, externo e seguro; preservar trabalho e remoção segura quando pertinente. Recuperar caminhos acadêmicos já documentados; Linux como equivalência funcional, sem obrigar prática paralela.

### E. Compatibilidade, interconexões e intervenção segura
Reconsultar 102/103/106/403. Quatro níveis físico, elétrico, lógico e operacional; C04 com fichas técnicas fictícias explicitamente completas para a decisão: um slot M.2 apenas PCIe/NVMe versus unidade M.2 SATA (mesmo comprimento não basta). Não recomendar compra por exemplo fictício, nem abrir equipamento. Separar reconhecimento de acesso a volume; não usar formatação como teste. Transferência de dados: caminho origem→interface→destino, limite ideal e observado, comparar unidades coerentes; usar exemplo autoral de 600 MB a 150 MB/s = 4 s ideal, não garantir tempo real. Evitar concluir gargalo exato só pelo valor observado. Ficha antes/depois, reversão, critérios de interrupção; situações em que a ação apropriada é não intervir. Não assumir que atualização de driver ou firmware é primeira medida. Especificações reais exigiriam documentação dos modelos exatos. Preparar rubrica de segurança e qualidade da evidência.

### F. Projeto integrador
Novo conjunto de chamados fictícios, com dados suficientes para excluir algumas hipóteses e outros casos inconclusivos. Não repetir literalmente C01–C04. Quatro entregas: triagem e ficha; hipóteses/testes e interpretação das evidências; proposta segura de intervenção ou escalonamento; reteste/relatório e autoavaliação. Fornecer evidências por etapas, separar enunciado e solução, incluir ao menos um caso em que interromper é a resposta correta e um em que melhora não comprova causa única. Não realizar intervenção real, nem exigir hardware/software adicional. Após as seis unidades, auditoria integral.

## Critérios de aprovação

Objetivos, explicações, exemplos, exercícios com pistas/soluções, síntese e registro de fontes/limites por unidade. Dados sintéticos coerentes com as condições e unidades declaradas; não fabricar resultados observados. Validar cálculos e decisões condicionais por modelo independente quando pertinente, sem alegar diagnóstico real. Conferir riscos, controles, limites da inferência e condições de reteste. Preservar terminologia acadêmica e distinguir complementos profissionais. Sem IDs de runtime, alterações no manifesto ou banco transversal.

Unidade A publicada: [Do sintoma à hipótese testável](multidisciplinas-diagnostico-A.md), oito capítulos e nove atividades. CI do planejamento aprovada (46545588206). Ficha A00, hipóteses concorrentes, testes discriminantes, medianas e triagem; 12 verificações independentes incluindo estrutura editorial. Unidade B publicada: [Desempenho: CPU, memória e espera](multidisciplinas-diagnostico-B.md), oito capítulos e dez atividades. CI da unidade A aprovada (46546858432). C01 com métricas sintéticas, hipóteses concorrentes, medianas, limites e reteste seguro; 14 verificações agrupadas incluindo estrutura editorial. Próxima produção: C, Arquivos, armazenamento e reconhecimento.
