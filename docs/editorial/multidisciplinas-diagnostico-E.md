# Diagnóstico sem adivinhação — E. Compatibilidade, interconexões e intervenção segura

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas102 (interfaces, compatibilidade, energia e refrigeração), 103 (desempenho e escolha de processadores), 106 (latência, vazão e interconexões), 403 (diagnóstico por hipóteses); unidades B, C e D.
**Áreas:** Arquitetura de Computadores e Sistemas Operacionais. Atividades escritas, sem desmontagem, compra, atualização de firmware ou teste de estresse.

## Problema condutor

Chamado fictício C04: uma unidade M.2 não aparece na interface de arquivos. Uma pessoa sugere formatá-la; outra recomenda trocar a placa-mãe. Antes de decidir, precisamos distinguir compatibilidade, reconhecimento, acesso lógico e desempenho, e verificar se há evidências suficientes para uma intervenção.

## Objetivos

- Aplicar os quatro níveis de compatibilidade a fichas técnicas fictícias.
- Distinguir incompatibilidade demonstrada de compatibilidade ainda não verificada.
- Relacionar limites de origem, caminho e destino à vazão de ponta a ponta.
- Comparar melhoria teórica de um recurso com benefício esperado para uma tarefa.
- Planejar intervenção de baixo impacto, reversão e reteste, ou justificar escalonamento.
- Avaliar decisões por qualidade de evidência, segurança e limites da conclusão.

## 1. Quatro níveis, perguntas diferentes

A aula102 distingue compatibilidade física (encaixe e dimensões), elétrica (alimentação e sinalização), lógica (interfaces, protocolos e firmware) e operacional (drivers e requisitos de sistema). São dimensões interdependentes, não quatro etapas necessariamente isoladas.

| Nível | Pergunta | Exemplo de evidência |
|---|---|---|
| Físico | O formato e as dimensões são aceitos? | Manual do slot, chave e comprimento |
| Elétrico | Alimentação e sinalização são suportadas? | Especificação da plataforma e do dispositivo |
| Lógico | Existe interface e protocolo comum? | Modos explicitamente suportados |
| Operacional | O ambiente oferece suporte à função desejada? | Requisitos de firmware, sistema e driver aplicáveis |

Use três estados didáticos: compatível quanto ao requisito verificado, incompatível quanto ao requisito verificado, não verificado. Uma incompatibilidade em requisito necessário basta para rejeitar aquela combinação, mesmo que outros requisitos sejam desconhecidos. Não verificado não significa incompatível; todos os requisitos relevantes conhecidos e satisfeitos permitem considerar a combinação documentadamente adequada para a finalidade, não garantir ausência de defeitos.

Uma fonte de alimentação com potência nominal elevada não garante conectores, qualidade ou compatibilidade. A aula102 alerta que cabos modulares podem ter pinagens diferentes entre modelos; aparência igual não autoriza intercâmbio. Não abrir fontes, realizar medições improvisadas nem testar cabos desconhecidos. Em caso de risco elétrico, interromper e procurar avaliação qualificada.

## 2. C04: a documentação como teste discriminante

C04 é um caso separado de E01 e dos chamados C01–C03. O equipamento fictício L04 apresenta ausência da unidade U04 na interface de arquivos. Não há informação sobre dados anteriores na unidade. Não instalar, retirar, trocar de slot, inicializar ou formatar. O cenário fornece inventário e especificações, sem exigir inspeção interna.

Hipóteses: H1 incompatibilidade de interface; H2 dispositivo compatível mas não reconhecido por outra condição; H3 dispositivo reconhecido sem volume acessível. O relato inicial sozinho não distingue as três. Antes de obter fichas, prever que H1 ganha apoio se não houver modo comum entre o slot e a unidade. H3 exige evidência de reconhecimento e falta de acesso lógico, não apenas ausência na interface de arquivos.

**Fichas fictícias fornecidas para decisão documental:**

| Requisito | Slot da placa P04 | Unidade U04 |
|---|---|---|
| Formato | M.2 2280, chave M | M.2 2280, chaves B+M |
| Encaixe/dimensões | Documentação confirma encaixe físico desta combinação | 22 × 80 mm |
| Alimentação nominal (não toda a sinalização elétrica) | 3,3 V, suficiente para U04 segundo ficha | 3,3 V, demanda dentro do limite informado |
| Interface disponível/necessária | Exclusivamente PCIe; não oferece sinais SATA | Exclusivamente SATA; não oferece modo PCIe |
| Protocolo de armazenamento | Suporte documentado a NVMe | Requer caminho SATA/AHCI neste cenário |
| Conversão | Nenhum conversor disponível | Nenhum modo alternativo |
| Firmware/sistema | Versões não informadas | Suporte operacional não verificado |

Os rótulos são fictícios, não modelos comerciais nem instrução de montagem. AHCI é uma interface de programação de controlador de armazenamento no contexto SATA do exemplo, não sinônimo de formato M.2. A distinção decisiva é falta de interface comum. Não é necessário verificar versões de driver para estabelecer essa incompatibilidade específica.

A aula102 usa um exemplo de unidade PCIe/NVMe em slot exclusivamente SATA; aqui invertemos os papéis para transferir o raciocínio. M.2 não é sinônimo de NVMe. O encaixe e alimentação nominal compatíveis não oferecem os sinais e protocolos que faltam. Há incompatibilidade de comunicação documentada; não declarar compatibilidade elétrica integral apenas pela tensão e alimentação nominal, pois a sinalização também importa. H1 ganha apoio decisivo quanto à combinação especificada; não estamos demonstrando saúde ou defeito da unidade, nem o estado de reconhecimento em todas as ferramentas.

Decisão: não tentar formatação, driver ou firmware como substituto de interface ausente. Encaminhar para avaliação de alternativa documentadamente compatível, preservando a unidade e possíveis dados. Não recomendar compra concreta. H2 e H3 podem ser relevantes em outra combinação, mas não removem a incompatibilidade constatada nesta. Não há reteste real.

## 3. Compatibilidade parcial e desempenho negociado

Incompatibilidade não equivale a velocidade reduzida. A aula102 e a aula106 explicam que recursos PCIe podem negociar uma geração e largura de enlace compatíveis com ambas as partes. Isso não significa conversão automática entre SATA e PCIe.

Caso fictício independente K01: dispositivo e slot compartilham PCIe e suportam uma geração comum; o dispositivo admite até quatro pistas e o slot oferece duas pistas eletricamente, em configuração permitida pelas fichas. Para o modelo, o enlace negociado usa duas pistas. Se cada pista transportar idealmente 100 MB/s úteis na direção considerada, o limite ideal será 200 MB/s, não 400 MB/s. São taxas inventadas para o exercício, não valores de uma geração PCIe real. Não concluir desempenho final apenas pela largura física do conector.

Se os documentos não informarem modo comum, suporte de firmware ou compartilhamento de recursos, registrar a informação que falta. Não considerar desconhecimento como aprovação. Verificar modelos exatos, revisões e configurações aplicáveis antes de decidir sobre aquisição. Um manual genérico ou indicação visual não substitui especificação adequada.

## 4. O caminho limita a transferência

A aula106 distingue taxa útil, latência e gargalos. Considere um modelo simplificado de transferência contínua, com etapas capazes de trabalhar sobrepostas, sem compressão, cache que antecipe dados ou tráfego concorrente. Cada byte útil precisa passar por origem, caminho e destino. Taxas são limites úteis máximos constantes, em MB/s decimais, para a direção analisada. Nesse modelo, a vazão sustentada não supera o menor limite. O tempo volume/limite é uma estimativa ideal inferior, desconsiderando latência inicial e final e demais custos.

| Trecho | Limite útil ideal (MB/s) |
|---|---:|
| Leitura da origem | 300 |
| Caminho de comunicação | 150 |
| Escrita no destino | 200 |

Para 600 MB, o limite de ponta a ponta é 150 MB/s; tempo ideal inferior = 600/150 = 4 s. Se a transferência completa é observada em 8 s, vazão efetiva média = 600/8 = 75 MB/s. O resultado é compatível com custos adicionais, mas não identifica sozinho o trecho responsável pela diferença. Não confundir latência de solicitação com duração total.

Comparações hipotéticas, alterando somente os limites indicados:

| Variante | Origem | Caminho | Destino | Limite (MB/s) | Tempo ideal inferior para 600 MB (s) |
|---|---:|---:|---:|---:|---:|
| Referência | 300 | 150 | 200 | 150 | 4 |
| Origem mais rápida | 600 | 150 | 200 | 150 | 4 |
| Caminho mais rápido | 300 | 300 | 200 | 200 | 3 |
| Caminho e destino mais rápidos | 300 | 300 | 400 | 300 | 2 |

O primeiro upgrade não altera o limite ideal deste modelo. O segundo desloca a restrição para o destino. Isso não prevê exatamente os tempos reais após compras, pois o modelo não representa todas as condições. Se as etapas forem estritamente sequenciais, sem sobreposição, outro modelo seria necessário; não usar a tabela como fórmula universal de cópia.

## 5. Intervir, observar ou não intervir

Recuperar as fichas de B, C e D. C01 apoia investigar pressão de memória associada à espera, mas não comprova necessidade de compra; C02 mostra um caminho incorreto com criação negada no destino; C03 mostra silenciamento individual; C04 demonstra incompatibilidade documental.

| Caso | Decisão fundamentada | O que não se justifica pelos dados |
|---|---|---|
| C01 | Investigar demanda recorrente, carga representativa e compatibilidade antes de avaliar upgrade | Comprar CPU ou RAM somente por uma captura |
| C02 | Selecionar destino autorizado, conferir salvamento e preservar política | Alterar permissões amplamente ou formatar SSD |
| C03 | Remover silenciamento individual autorizado em volume seguro e retestar | Reinstalar driver sem evidência |
| C04 | Registrar incompatibilidade e encaminhar alternativa compatível | Inicializar unidade, atualizar firmware por tentativa ou forçar encaixe |

A escolha deve considerar benefício esperado na tarefa, custo, efeitos colaterais, compatibilidade, dados e possibilidade de retorno. Não recomendar modelo comercial ou preço nesta atividade. A aula103 explica que geração, arquitetura, núcleos e frequência influenciam desempenho; uma denominação de família de CPU não garante benefício. Temperatura elevada pode limitar desempenho, mas a confirmação depende de contexto e especificações; não provocar aquecimento.

Hierarquia de decisão autoral: risco físico ou dados ameaçados → interromper/escalonar; falta de autorização → não alterar; evidência insuficiente → observar com baixo impacto; incompatibilidade comprovada → não insistir na combinação; causa operacional sustentada e intervenção autorizada → propor mudança mínima e reteste. As decisões não são mutuamente exclusivas: interromper pode ser necessário mesmo quando já conhecemos uma causa. Não sacrificar segurança para completar um teste.

## 6. Ficha antes/depois e critérios de aceitação

Uma intervenção não é apenas executar uma ação: deve ter finalidade, autorização, estado anterior, mudança, critérios de sucesso, efeitos colaterais e plano de retorno. Não prometer reversibilidade absoluta. Reiniciar pode perder estado, editar arquivo pode sobrescrever dados, e desconectar armazenamento pode interromper gravações. Se a ação não for segura ou não houver capacidade de recuperação, não executá-la para praticar.

Exemplo independente T01, fictício: texto de um documento está pequeno apenas no visualizador X; outras interfaces legíveis. O usuário autoriza alterar somente o zoom de X. Evidência de configuração inicial: zoom 75%, resolução 1920×1080, escala global 100%. A intervenção proposta é selecionar zoom 100%, mantendo resolução, escala e documento. Estado anterior: 75%; retorno previsto: restaurar esse zoom. Critério de aceitação acordado: conteúdo legível e navegação possível sem alterar outras interfaces ou arquivo. Reteste fornecido: texto legível, navegação preservada e demais configurações inalteradas; conteúdo não editado no cenário. A mudança resolveu a necessidade relatada, não demonstra por que o zoom anterior estava em 75%.

| Critério | Evidência mínima |
|---|---|
| Segurança | Risco e dados avaliados antes da ação; interrupção quando necessário |
| Qualidade da hipótese | Explicação provisória ligada à tarefa e à evidência |
| Discriminação | Previsões ou comparação que diferenciem explicações |
| Compatibilidade | Requisitos verificados e lacunas explicitadas |
| Intervenção | Mudança mínima autorizada, estado anterior e retorno quando possível |
| Reteste | Mesma finalidade e condições comparáveis; efeitos e limites registrados |

Essa rubrica avalia raciocínio, não quantidade de ações realizadas. Em C04, registrar intervenção não realizada e reteste não aplicável à decisão documental. Em C01, registrar reteste pós-correção não realizado, pois a comparação de cargas não foi correção observada. Não inventar resultados de Windows ou Linux.

## 7. Atividades de aplicação

Dez atividades autorais opcionais. Casos fictícios independentes salvo referência.

### E1. Classificar requisitos
Comprimento do módulo, tensão, protocolo e suporte de driver correspondem a quais dimensões?
Pista: recuperar os quatro níveis da aula102.
Solução: físico, elétrico, lógico e operacional, respectivamente. Há relações entre as dimensões; a lista não é garantia de funcionamento.

### E2. Encaixe não basta
Em C04, a unidade cabe e possui alimentação nominal adequada. Por que rejeitar a combinação?
Pista: comparar interfaces explicitamente suportadas.
Solução: slot exclusivamente PCIe e unidade exclusivamente SATA, sem conversão ou modo comum. A comunicação é incompatível, ainda que o encaixe seja possível. Não formatar ou comprar por adivinhação.

### E3. Informação desconhecida
Fichas informam encaixe e interface comum, mas não suporte operacional requerido. A combinação está comprovadamente compatível?
Pista: desconhecido é um terceiro estado.
Solução: não há aprovação completa. Registrar requisito não verificado e consultar documentação aplicável; não concluir incompatibilidade sem evidência.

### E4. Pistas e limite
No modelo K01, duas pistas a 100 MB/s úteis cada. Qual limite ideal? E se quatro pistas fossem possíveis?
Pista: multiplicar número de pistas pela taxa por pista.
Solução: 200 MB/s e 400 MB/s no modelo. Isso não é medida real de PCIe nem garantia de vazão final.

### E5. Caminho de comunicação
Origem 300 MB/s, caminho 150 MB/s, destino 200 MB/s. Para 600 MB, calcule limite, tempo ideal inferior e taxa observada se a tarefa leva 8 s.
Pista: mínimo dos limites e volume/tempo.
Solução: 150 MB/s, 4 s e 75 MB/s, respectivamente, nas hipóteses declaradas. A taxa observada não identifica causa única.

### E6. Upgrade desloca gargalo
Na referência de E5, a origem passa a 600 MB/s sem outras mudanças. Depois, em cenário independente, só o caminho passa a 300 MB/s. Compare.
Pista: recomputar o menor limite a cada cenário.
Solução: primeira variante mantém 150 MB/s e 4 s; segunda chega a 200 MB/s e 3 s ideais, agora limitada pelo destino. Não prometer ganho real exato.

### E7. Fonte e aparência
Dois cabos modulares têm conectores de aparência igual. O fabricante não confirmou compatibilidade entre fontes. Qual decisão?
Pista: aparência não prova pinagem.
Solução: não intercambiar nem improvisar teste. Consultar documentação específica ou encaminhar a profissional qualificado. Não abrir fonte.

### E8. Decisão de não intervir
Unidade não apresenta volume acessível; dados anteriores desconhecidos. A interface oferece inicialização. Qual evidência falta e qual decisão?
Pista: acesso lógico não é reconhecimento nem autorização para alterar dados.
Solução: faltam informações sobre conteúdo, reconhecimento e estado lógico; não inicializar nem formatar. Preservar e procurar avaliação apropriada.

### E9. Reteste localizado
Em T01, qual estado anterior, ação, retorno e critério de sucesso?
Pista: distinguir zoom de escala e resolução.
Solução: zoom 75%, alterar somente para 100%, retornar a 75% se necessário; conteúdo legível e navegação preservada, outras configurações e arquivo inalterados. Reteste fictício satisfaz o critério, não explica origem do zoom anterior.

### E10. Transferência: escolha fundamentada
Uma pessoa apresenta tarefa lenta, sem duração de referência, apenas marca da CPU e capacidade do SSD. Propõe trocar ambos. Como responder?
Pista: recuperar A e B antes de avaliar compra.
Solução: evidência insuficiente. Delimitar tarefa e risco, medir referência e indicadores representativos quando seguro, formular hipóteses, avaliar alternativas e compatibilidade. Não comprar nem alterar configuração por obrigação. Se houver risco, interromper; se faltarem condições de avaliação, escalonar.

## 8. Síntese e continuidade

Compatibilidade depende de requisitos documentados; desempenho depende da tarefa e do caminho completo; intervenção depende de evidência, segurança e autorização. Uma melhoria de especificação pode não melhorar o gargalo relevante. A ausência de evidência não autoriza concluir defeito. Um diagnóstico de qualidade pode terminar em decisão fundamentada de não intervir.

F reunirá os conhecimentos em novos chamados fictícios, com evidências progressivas, decisões de interrupção, reteste e relatório de suporte. Não haverá compra, desmontagem ou intervenção real obrigatória.

## Registro editorial

Reconsultados capítulos pertinentes de 102,103,106,403, planejamento e seções de decisão/reconhecimento/teste cruzado de B,C,D. Recuperação acadêmica: quatro níveis de compatibilidade, M.2/SATA/PCIe/NVMe, alimentação, refrigeração, desempenho, latência e vazão, alteração de uma variável por vez. Complemento autoral: fichas C04, K01, modelo de caminho, T01, rubrica e dez atividades. Verificação independente JavaScript dos estados de compatibilidade, limites e tempos ideais, vazão efetiva, decisões condicionais e estrutura. Não é certificação de hardware, medição, benchmark ou teste em Windows/Garuda. Não reabertas apostilas originais. Nenhuma compra, alteração real ou integração de runtime; manifesto e banco transversal inalterados.
