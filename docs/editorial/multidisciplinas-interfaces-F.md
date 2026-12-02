# Interfaces que comunicam — F. Projeto integrador I01

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas304,305,306,308,310,401,403,502,503,504; A–E. Etapa 7. Entrega escrita suficiente; Swing opcional.

## Objetivos

- Integrar hierarquia, controles, navegação, feedback e contraste em um projeto coerente.
- Especificar o contrato de interação e justificar decisões de comunicação.
- Produzir critérios verificáveis, relatório e revisão de desenho.
- Distinguir previsão, execução de cálculo e avaliação real de acessibilidade.

## 1. Problema integrador e critérios de trabalho

I01 é uma solicitação fictícia de materiais didáticos, uma por sessão, sem estoque, empréstimo, reserva, dinheiro, dados pessoais, persistência ou envio remoto. A tarefa é compreender, preencher, conferir, confirmar e, se autorizado, reiniciar. O projeto deve comunicar o que acontece, não apenas funcionar em condições ideais de clique.

Recupere 401/403 (janelas e escala), 502/503/504 (estrutura, leitura e acessibilidade documental), 304 (componentes e layouts), 305/306 (eventos, mensagens e decisões), 308 (validação, limpeza e ausência de persistência) e 310 (pares de cores e transições). A–E ensinam as interseções autorais; nenhuma outra Multidisciplina é pré-requisito. A entrega escrita é suficiente; Swing convencional opcional. Não exigir instalação de IDE, leitor de tela, Windows ou alteração de sistema.

As quatro entregas seguintes devem ser coerentes entre si: esboço, mapa de controles e navegação, contrato de interação e auditoria com revisão. Não substituir uma entrega por captura bonita nem afirmar teste que não ocorreu. Use somente dados fictícios.

## 2. Entrega 1 — tarefa, hierarquia e esboço

Defina a finalidade em uma frase: permitir solicitar material para estudo ou demonstração e confirmar uma solicitação exclusivamente na sessão. A pessoa deve perceber quais dados são obrigatórios, como preenchê-los, qual ação está disponível e o estado atual.

Contrato de entradas: material Cabo, Adaptador ou Etiqueta (sem escolha inicial); quantidade textual de exatamente um dígito ASCII 1–9 (vazia inicialmente); finalidade Estudo ou Demonstração (exclusiva, inicialmente nenhuma); preferência Receber resumo visual (independente, inicialmente desmarcada). Quantidade 03, +3, 3 seguido de espaço ou dígito não ASCII é inválida. A preferência não é requisito de validade.

Esboço de referência, não executável:
```text
Solicitação de materiais
Preencha os campos obrigatórios e confira.
Material (obrigatório)    [sem seleção]
Quantidade (obrigatória)  [    ]
Um dígito de 1 a 9, sem espaços ou sinais.
Finalidade (obrigatória)  ( ) Estudo  ( ) Demonstração
[ ] Receber resumo visual

[Conferir solicitação] [Confirmar] [Limpar]
Confirmar disponível após conferência válida.
Estado: aguardando preenchimento.
Resumo: ainda não conferido.
```

Em versão estreita, empilhar rótulo/campo e ações sem alterar suas relações. Em versão larga, agrupar campos e resumo sem depender de indicação como "botão à direita". Hierarquia deve distinguir título, instruções, campos, ações e resultado. Não converter todos os elementos em títulos nem usar somente tamanho visual para representar estrutura.

Entregue descrição da tarefa, dois esboços (largo e estreito), ordem de leitura e justificativa das prioridades. Compare com os princípios de estilos e organização documental das aulas 502/503. Não avaliar por preferência estética do avaliador; verificar identificação, relações e preservação de conteúdo.

## 3. Entrega 2 — controles, identificação e percurso

Mapa de referência:
| Intenção | Controle Swing opcional | Estado inicial |
|---|---|---|
| Contexto da tarefa | JFrame / JPanel / JLabel | título e instruções visíveis |
| Material | JComboBox não editável | três materiais, índice -1 |
| Quantidade | JTextField | vazio |
| Finalidade | JRadioButton + ButtonGroup | nenhuma escolha |
| Preferência | JCheckBox | desmarcada |
| Conferir | JButton | disponível |
| Confirmar | JButton | indisponível |
| Limpar | JButton | disponível |
| Estado e erros | JLabel ou texto apropriado | aguardando preenchimento |
| Resumo textual | JTextArea habilitada, não editável | vazio ou aviso de ausência |

Identificar cada campo com rótulo persistente, nome acessível pertinente e associação real quando implementado. Identificador de variável não é nome acessível. JLabel.setLabelFor e mnemônicos são opções convencionais de Swing ensinadas em C; verificar conflitos e funcionamento real. Finalidade requer identificação do grupo e das opções. O resumo deve ser alcançável para leitura/cópia se for selecionável, sem aprisionar foco. Não exigir que todo rótulo receba Tab.

Percurso lógico inicial: Material, Quantidade, Finalidade (estação lógica, não número fixo de paradas), preferência, Conferir, Limpar e resumo quando útil. Após conferência válida incluir Confirmar entre Conferir e Limpar. Após confirmação, manter Limpar e acesso ao resumo, sem reabilitar edição. Testar sentido inverso, navegação interna de opções, foco visível e retorno de diálogo. Solicitar foco no primeiro campo inválido, sem prometer sucesso; erros continuam legíveis se pedido falhar.

Layout deve acomodar fontes e dimensões suportadas, com reorganização, quebra ou rolagem acessível quando necessário. pack() não garante caber em todos os monitores. Escala do SO, zoom, resolução e tamanho da janela são distintos. Não fixar uma configuração universal nem alterar preferências de terceiros.

Entregue mapa com papel, identificador, rótulo, nome acessível proposto, valor, disponibilidade por estado e associação; mapa de percurso em estados inicial, conferido e confirmado; justificativa de layout. Prática externa opcional: registrar ambiente, JDK, Look and Feel, dimensões e tecnologia assistiva utilizada, se houver. Preservar .java/.form e regiões geradas no NetBeans.

## 4. Entrega 3 — contrato de interação e feedback

Reutilize o modelo E/C/R de D: E entradas atuais, C candidato conferido ou ausente, R registro confirmado na sessão ou ausente. C contém uma cópia válida das entradas e preferência, identificada por uma nova conferência; não é registro confirmado. R permanece até Limpar autorizado. Ações de edição e conferência ficam indisponíveis após confirmação, mas verificar regras também no tratamento da ação.

| Ação | Precondição e efeito | Comunicação |
|---|---|---|
| Editar efetivamente | R ausente; atualizar E, invalidar C e retirar resumo candidato | Dados alterados. Confira novamente. |
| Conferir inválido | R ausente; validar todos, C ausente, resumo candidato retirado | Erros específicos junto aos campos |
| Conferir válido | R ausente; C novo representa E | Solicitação conferida. Revise o resumo e confirme. |
| Confirmar sem C atual | Rejeitar, sem criar R | Confira a solicitação antes de confirmar. |
| Confirmar, negar/cancelar/fechar | Preservar E,C,R | Solicitação não confirmada. |
| Confirmar, resposta positiva | Revalidar identidade e atualidade de C, R ausente; criar R e consumir C | Solicitação confirmada nesta sessão; não gravada em arquivo. |
| Confirmar novamente | R presente; rejeitar | Solicitação já confirmada; limpe para reiniciar. |
| Limpar com conteúdo, decisão não positiva | Preservar E,C,R e disponibilidade | Estado preservado |
| Limpar autorizado | Restaurar entradas, preferência, C/R, erros, controles e estado | Formulário reiniciado |
| Limpar já vazio | Manter estado inicial, sem perda | Aguardando preenchimento |

Qualquer edição efetiva após Conferir, inclusive preferência, invalida C mesmo se o valor retornar ao anterior. A autorização é para o candidato apresentado, não para valores futuros. Validar todos os campos sem trim silencioso: material e finalidade devem pertencer aos conjuntos, quantidade deve corresponder exatamente a [1-9]. Solicitar foco conforme ordem Material, Quantidade, Finalidade. Preservar entradas ao errar. Texto específico explica como corrigir. A preferência visual acrescenta apresentação sem remover resumo textual.

Exemplo resolvido: E=(Cabo,3,Estudo,false); Conferir cria C1. Alterar quantidade para 4, depois para 3: C ausente. Conferir cria C2, distinto de C1. Negar diálogo preserva C2. Autorizar C2 ainda atual cria R e bloqueia edição. Negar Limpar conserva R. Autorizar Limpar restaura tudo. Não persistir arquivo, não enviar nada.

Entregue tabela completa de estados e decisões, mensagens e pseudocódigo baseado em D. Se optar por Java, separar regra e atualização de interface; tratar retorno simbólico YES_OPTION somente no diálogo configurado; verificar novamente precondições após decisão; não confiar exclusivamente em enabled. Coordenar eventos de atualização programática ao limpar. Nenhum programa novo é fornecido nesta unidade; reutilizar fragmentos B–D como referência, não como programas autônomos.

## 5. Entrega 4 — contraste, acessibilidade e revisão do desenho

Reutilizar a unidade E e o programa ContrasteI01 sem copiar ou modificar a fonte original. Para cores sRGB opacas, normalizar canais por 255, linearizar conforme WCAG 2.2, calcular L=0,2126R+0,7152G+0,0722B com canais lineares e razão (L maior+0,05)/(L menor+0,05). Comparar sem arredondamento. Referências: [WCAG 2.2](https://www.w3.org/TR/WCAG22/) e [contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), conforme E. AA texto normal 4,5:1, grande 3:1 segundo definição WCAG; 1.4.11 usa 3:1 para informação não textual pertinente e cores adjacentes, com exceções. Não certificar Swing ou documentos a partir de critérios web isolados.

Exemplo de paleta didática para texto normal em fundo opaco branco:
| Estado | Texto | Fundo | Razão aproximada | Decisão de referência |
|---|---|---|---:|---|
| Inicial | #000000 | #FFFFFF | 21,00 | atende |
| Erro | #FF0000 | #FFFFFF | 4,00 | não atende |
| Erro revisado | #990000 | #FFFFFF | 8,92 | atende |
| Conferido | #0000FF | #FFFFFF | 8,59 | atende |
| Confirmado | #006600 | #FFFFFF | 7,24 | atende |

Valores aproximados para apresentação, não arredondar para aprovar. Erro e confirmação precisam de mensagens textuais, não apenas cor. A paleta é proposta, não medição de uma GUI. Avaliar indicador de foco e elementos não textuais relevantes contra cores adjacentes reais. Exemplo de contorno preto sobre área branca tem razão 21:1 nesse par; não conclui que seu tamanho, posição e estado sejam adequados. Componentes inativos têm exceções específicas de contraste na WCAG, mas instruções essenciais devem continuar legíveis.

Testar pares completos em mudanças de estado/tema; não herdar foreground incompatível com background. Transparência e fundo efetivo exigem avaliação própria; getBackground de JLabel não opaco não comprova cor pintada. Preservar nome acessível, leitura sem cor, navegação e informação sob ampliação. Leitura em voz alta, verificador automático e leitor de tela não são equivalentes. Registrar condições não testadas.

Entregue tabela de pares e critérios, uma correção justificada (antes/depois), revisão de esboço e matriz de testes do capítulo seguinte. Não exigir execução, nem alegar avaliação com usuários a partir de inspeção escrita.

## 6. Matriz de aceitação e relatório

Casos previstos, não execução de uma nova implementação. Cada linha do relatório deve conter estado anterior, entrada/ação, resultado esperado, resultado observado ou "não executado", evidência e eventual correção. Os casos agrupam variantes; não são contagem de execuções independentes.

| ID | Caso | Critério esperado |
|---|---|---|
| F-T01 | Inicial | campos vazios/sem escolha, preferência false, C/R ausentes |
| F-T02 | Conferir inicial | três mensagens, foco solicitado em Material |
| F-T03 | Quantidade 1 e 9 | aceitar com demais campos válidos |
| F-T04 | Quantidade 0,10,03,+3 | rejeitar cada variante, preservar entradas |
| F-T05 | Quantidade vazia, espaço, 3 com espaço, dígito não ASCII | rejeitar cada variante |
| F-T06 | Material ausente/fora do conjunto | identificar erro |
| F-T07 | Finalidade ausente/inválida | identificar erro |
| F-T08 | Alternativas de finalidade | no máximo uma selecionada |
| F-T09 | Preferência marcada/desmarcada | validade independe dela; resumo textual suficiente |
| F-T10 | Conferir válido | C novo, R ausente; sem falso sucesso |
| F-T11 | Editar e voltar ao valor anterior | C invalidado e resumo candidato retirado até nova conferência |
| F-T12 | Alterar preferência após conferir | C invalidado |
| F-T13 | Confirmar sem C | rejeitar |
| F-T14 | Negar/cancelar/fechar confirmação | preservar E,C,R |
| F-T15 | Autorizar candidato que deixou de ser atual | rejeitar sem criar R |
| F-T16 | Confirmar candidato atual | R único, C consumido, mensagem exata |
| F-T17 | Tentar confirmar ou editar após R | R intacto, sem duplicação |
| F-T18 | Limpar preenchido/conferido, negar/cancelar/fechar | preservar estado e disponibilidade |
| F-T19 | Limpar preenchido/conferido, autorizar | restaurar tudo |
| F-T20 | Limpar confirmado, negar/cancelar/fechar | R e bloqueios intactos |
| F-T21 | Limpar confirmado, autorizar | R ausente, estado inicial restaurado |
| F-T22 | Limpar já vazio | estado inicial, sem perda |
| F-T23 | Eventos programáticos durante reinício | nenhum candidato/registro fantasma |
| F-T24 | Solicitação de foco falha | correções continuam identificáveis |
| F-T25 | Tab/Shift+Tab e navegação de grupo | percurso lógico, sem acionamento indevido |
| F-T26 | Rótulos, mnemônicos e nomes acessíveis | associação verificável, sem conflitos observados |
| F-T27 | Resumo copiável e retorno de diálogo | entrada/saída por teclado e dados preservados |
| F-T28 | Janela estreita e ampliação | conteúdo e ações alcançáveis |
| F-T29 | Sem distinção cromática | estados, obrigatoriedade e correções compreensíveis |
| F-T30 | Pares #767676/#777777 sobre branco | decisões distintas sem arredondar |
| F-T31 | Transições de cores/tema | pares coerentes, fundo efetivo considerado |
| F-T32 | Foco e informação não textual | indicação perceptível, contraste pertinente avaliado |

F-T15 pode ser analisado por contrato, sem alegar concorrência observada. F-T23–29 e F-T31/32 exigem ambiente concreto para afirmar comportamento de interface. F-T30 pode reutilizar cálculo de E, cujo CI aprovou 18 verificações agrupadas e 256 tons de cinza; isso não prova a execução da GUI I01. Avaliar pelo menos um rastro completo desde o inicial até confirmar e reiniciar; incluir um rastro de erro e correção. Indicar mudanças de desenho resultantes da avaliação, sem inventar observações. Entrega escrita registra somente previsões; se houver prática, distinguir falha, sucesso e não testado. Não usar dados reais, não modificar configurações de terceiros e não exigir ferramenta específica.

## 7. Atividades de revisão e integração

### F1. Tarefa
Um título Bem-vindo identifica suficientemente I01?
Pista: Finalidade explícita.
Solução: Não; identificar a solicitação de materiais.

### F2. Estrutura
Título visual grande garante hierarquia semântica?
Pista: Aparência e estrutura.
Solução: Não.

### F3. Rótulo
Texto de exemplo que desaparece substitui rótulo persistente?
Pista: Identificação.
Solução: Não.

### F4. Combo
Índice 0 representa ausência no combo de três materiais?
Pista: Modelo definido.
Solução: Não; representa Cabo. Ausência é -1.

### F5. Grupo
ButtonGroup garante uma finalidade selecionada?
Pista: Exclusividade versus obrigatoriedade.
Solução: Não; validar ausência.

### F6. Formato
Quantidade 03 é válida?
Pista: Um dígito ASCII.
Solução: Não.

### F7. Preferência
Desmarcar resumo visual elimina resumo textual?
Pista: Canal adicional.
Solução: Não.

### F8. Foco
Receber foco significa ativar botão?
Pista: Estados distintos.
Solução: Não.

### F9. Escala
pack garante acesso em qualquer monitor?
Pista: Layout e ambiente.
Solução: Não.

### F10. Conferência
Conferir válido cria R?
Pista: Candidato.
Solução: Não; cria C.

### F11. Atualidade
Editar e retornar aos mesmos valores recupera C?
Pista: Nova conferência.
Solução: Não.

### F12. Decisão
Fechar diálogo de confirmação autoriza R?
Pista: Resposta positiva.
Solução: Não.

### F13. Duplicação
R presente, evento Confirmar chamado novamente. Resultado?
Pista: Precondição.
Solução: Rejeitar; R intacto.

### F14. Reinício
Negar Limpar após R reabilita edição?
Pista: Preservar estado.
Solução: Não.

### F15. Mensagem
Confirmação I01 permite dizer gravada em arquivo?
Pista: Escopo.
Solução: Não; somente sessão.

### F16. Contraste
4,499 arredondado a 4,50 atende 4,5?
Pista: Valor interno.
Solução: Não.

### F17. Redundância
Mensagem de erro vermelha sem texto suficiente?
Pista: Informação sem cor.
Solução: Não.

### F18. Evidência
CI do cálculo prova navegação real e acessibilidade?
Pista: Escopo do teste.
Solução: Não; verificar ambiente e condições reais.

## 8. Síntese, rubrica e encerramento

Rubrica editorial proposta (100 pontos): entrega 1, 25 (tarefa e contrato 8, hierarquia e esboços 12, justificativa 5); entrega 2, 25 (semântica e rótulos 10, percurso 8, adaptação 7); entrega 3, 25 (validação e estados 10, autorização e reinício 10, mensagens 5); entrega 4, 25 (contraste e revisão 10, alternativas e foco 5, matriz e evidências 10). Entrega escrita e implementação opcional têm mesma pontuação possível. Não penalizar testes não executados honestamente identificados. Exigir correção antes de considerar domínio demonstrado se confirmação sem autorização, duplicação, perda de entradas ao negar/fechar, falso anúncio de gravação, ausência de identificação essencial ou dependência exclusiva de cor persistirem. Rubrica não converte essas falhas em aprovação automática.

Checklist: quatro entregas identificadas; contrato I01 intacto; esboços coerentes; controles e foco por estado; erros específicos e preservação; contraste calculado sem arredondar; distinção previsão/observação; fontes e limites. O projeto integra comunicação, não substitui exercícios acadêmicos nem exige concluir outras trilhas. A execução Java headless não certifica Swing nem a solução provisória de runtime interno. Próxima etapa editorial: décima segunda auditoria transversal A–F.

## Registro editorial

Reconsultados capítulos pertinentes de [304](../../modules/aula304.json), [305](../../modules/aula305.json), [306](../../modules/aula306.json), [308](../../modules/aula308.json), [310](../../modules/aula310.json), [401](../../modules/aula401.json), [403](../../modules/aula403.json), [502](../../modules/aula502.json), [503](../../modules/aula503.json) e [504](../../modules/aula504.json). Apostilas originais não reabertas. Referência WCAG 2.2 reutilizada de E. Esboços, rubrica e 32 cenários previstos autorais; nenhum novo programa Java ou teste de GUI executado nesta unidade. Evidência do cálculo E: CI 46793210561, 18 verificações agrupadas e 256 tons de cinza, 22/22 entradas aprovadas. Sem certificação de acessibilidade, JVM 8 real, NetBeans, leitor de tela ou runtime interno. Contrato I01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
