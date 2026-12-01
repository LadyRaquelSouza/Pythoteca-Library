# Da decisão ao evento — plano curricular

Registro: 01/12/2026. Nona Multidisciplina da carteira principal. CI da auditoria da oitava aprovada (46659129862), incorporada à main. Estado: unidades A–F auditadas; CI de consolidação pendente. Complemento editorial fora dos manifestos distribuídos.

## Problema condutor

Como transformar um algoritmo que recebe entradas e termina em uma aplicação que responde a sucessivas interações, conserva estado e respeita suas regras mesmo quando as ações ocorrem em ordens diferentes? Cada tratador ainda executa instruções sequencialmente. A novidade é o disparo por eventos e a duração do estado.

## Bases e fronteiras

Reconsultados objetivos e títulos de 201–205,303–309,311 e trechos pertinentes de 204,205,303–309,311. Apostilas originais não reabertas. 201–203: sequência, variáveis, entrada/processamento/saída; 204–205: condições, alternativas, menus e intervalos; 303: referências, métodos e duração; 304: componentes, inicialização e regiões protegidas; 305: registro, despacho, ActionListener, EDT; 306: JOptionPane, confirmação e cancelamento; 307: conversão, validação e exceções; 308–309: cadastro, restauração, combo e seleção; 311: acumulador, limpeza, habilitação e sequência de cliques.

Máquinas de estados, tabela de transições, invariantes, separação modelo/interface e testes sistemáticos de sequências são aprofundamentos autorais. Não repetir a trilha de dados válidos: aqui a questão é como cada ação altera ou preserva o estado anterior. Não exigir arquitetura MVC formal, banco de dados, threads avançadas, lambdas, frameworks, bibliotecas externas, designer visual ou outra Multidisciplina. Java 8 como alvo opcional; entrega escrita suficiente. Não afirmar que Salvar significa persistir, que um botão desabilitado substitui validação do modelo, ou que somente mouse dispara evento. Não prometer ordem universal entre listeners. EDT é responsável pelo despacho de eventos e trabalho com componentes Swing; tarefas demoradas não devem bloqueá-la. Diálogo modal pode manter processamento de eventos em laço secundário; evitar modelo que confunda modal com bloqueio de toda aplicação.

## Progressão

| Unidade | Bases diretas | Dependências internas | Etapa |
|---|---|---|---|
| A. Da sequência à reação | 201,202,203,204,205 | Nenhuma | 3 |
| B. Estado e transições | 202,204,303 | A | 4 |
| C. Eventos e componentes Swing | 303,304,305 | A,B | 5 |
| D. Validar antes de modificar | 204,306,307 | B,C | 5 |
| E. Organização e testes de comportamento | 303,305,307,308,309,311 | B,C,D | 7 |
| F. Projeto integrador | 204,205,303–309,311 | A–E | 7 |

Percurso-guiado.md reconsultado: 201 posição 4; 202/203 posições 9/10; 204/205 posições 17/18; 303 posição 27; 304–307 posições 29–32; 308/309 posições 36/37; 311 posição 43. Dependências pedagógicas, não bloqueios técnicos. A escrita não exige Java; B introduz estado de instância após 303; E recupera 311 somente na etapa 7. Cada unidade deve reconsultar integralmente os capítulos pertinentes antes da redação.

## Contrato de referência E01: bancada de reservas fictícia

Aplicação didática para reservar lugares em uma sessão de estudo fictícia. Não coletar nomes, contatos ou dados reais. Escolha de cenário autoral: evita repetir cálculos monetários de outras trilhas, mas conserva o problema acadêmico de acumulador e restauração de 311.

Estado do modelo: quantidade reservada q inteira, 0–8; fase ABERTA ou ENCERRADA. Inicial: ABERTA, q=0. Capacidade fixa 8; vagas=8-q (derivada, não segunda variável independente). Invariante: 0<=q<=8; ENCERRADA implica q>0. Campos de texto, mensagem e habilitação são estado de apresentação, não parte de q/fase. Nenhuma persistência; nova instância começa vazia. Ações do modelo recebem dados já convertidos quando necessário; interface valida texto antes de chamar.

| Ação | Condição | Transição |
|---|---|---|
| Reservar n | ABERTA, 1<=n<=8-q | q recebe q+n, fase preservada |
| Retirar n | ABERTA, 1<=n<=q | q recebe q-n, fase preservada |
| Encerrar | ABERTA, q>0, confirmação SIM | ENCERRADA, q preservada |
| Reiniciar | qualquer fase, confirmação SIM | ABERTA, q=0 |
| Limpar campo | qualquer fase | modelo inalterado; texto vazio |
| Consultar | qualquer fase | modelo inalterado; exibir q, vagas, fase |

Qualquer ação proibida, quantidade inválida, negativa, cancelamento, NÃO ou fechamento de diálogo preserva q/fase; mostrar mensagem apropriada sem apresentar ação como concluída. Confirmar somente após verificar condição para Encerrar; se estado mudar antes de aplicar confirmação, revalidar no modelo. Não usar temporizadores ou reentrância no projeto básico. Reiniciar SIM no estado inicial é sucesso idempotente. Retirar até zero deixa sessão ABERTA. Encerramento não implica persistência.

Interface sugerida: campo de quantidade, botões Reservar, Retirar, Encerrar, Reiniciar, Limpar campo; rótulos de q, vagas, fase e mensagem. Consultar pode ser botão opcional ou renderização derivada do estado. Reservar habilitado se ABERTA e q<8; Retirar e Encerrar se ABERTA e q>0; Reiniciar, Limpar campo e Consultar sempre habilitados enquanto janela utilizável. Habilitação não depende de texto digitado; modelo rejeita chamadas inválidas mesmo se interface estiver incorreta. Em sucesso de Reservar/Retirar limpar quantidade; em rejeição preservar texto para correção. Reiniciar SIM limpa campo e restaura apresentação inicial, com mensagem de sucesso distinta da mensagem de abertura; NÃO/cancelamento preserva campo. Encerrar preserva campo. Limpar campo não altera modelo; solicitação de foco não garante sucesso. Toda ação atualiza rótulos e habilitação a partir do modelo; mensagem descreve resultado da última ação, não altera q.

Gramática textual da extensão: exatamente um ou mais dígitos ASCII 0–9, sem sinal, espaços, separador decimal ou prefixo; zeros iniciais aceitos. Nulo/vazio são ausência de entrada; formato inválido e excesso da faixa de int rejeitados; valores convertidos fora de 1–8 ou da disponibilidade rejeitados. A gramática é escolha didática, não regra universal de formulário. Usar Integer.parseInt após validação, capturar NumberFormatException. Não exigir leitura textual na entrega escrita.

## Direção de produção

### A. Da sequência à reação

Recuperar 201–205. Entrada/processamento/saída, ordem, condição versus ação, menu escolha/caso versus evento, simulação no papel de sequência de comandos. Comparar programa de soma que termina com interface que pode somar novamente; não apresentar listener Java antes de C. Eventos podem vir de teclado, mouse ou código; cada tratador tem sequência interna. Exercícios com traços e contraexemplos, sem pressupor laços em Portugol ainda não ensinados. Introduzir E01 por ações abstratas.

### B. Estado e transições

Recuperar 202,204,303. Distinguir valores locais, campos de instância, referências e static, estado do modelo versus apresentação. Ensinar máquina de estados simples com fase e quantidade, guardas e invariantes; transição proibida e preservação; duas instâncias independentes. Rastrear E01: reservar 3, retirar 1, encerrar SIM, reservar 1 rejeitado, reiniciar NÃO, reiniciar SIM. Não exigir Swing. Ensinar primeiro tabela de estados e pseudocódigo; Java simples opcional após 303, sem recursos ainda não estudados.

### C. Eventos e componentes Swing

Recuperar 303–305. JFrame, campos, botões, inicialização e registro de ActionListener, evento ActionEvent, método actionPerformed e delegação ao método próprio. Usar classe anônima antes de lambda opcional. Explicar que ActionEvent é evento de ação, não necessariamente clique de mouse. Distinguir construção de componentes de tratamento, código gerado e áreas editáveis no NetBeans 8.2 sem assumir layout de toda instalação. EDT: iniciar interface por SwingUtilities.invokeLater, eventos curtos; não exigir concorrência. Exemplo mínimo em Java 8, testar compilação e, se ambiente sem tela, apenas componentes sem janela em modo headless; declarar limite. Exercícios de localizar registro, evento e efeito.

### D. Validar antes de modificar

Recuperar 204,306,307. Separar ausência, formato, conversão, domínio, guarda da fase, confirmação e mudança efetiva. JOptionPane retorna null em cancelamento de entrada; confirmação deve comparar YES_OPTION explicitamente, distinguir NO_OPTION, CANCEL_OPTION, CLOSED_OPTION. Evitar alterações antes de validar tudo. Testar E01 com campo inválido e cancelamentos; manter texto em rejeição. Retomar curto-circuito. Não atribuir garantia de atomicidade geral a um tratador nem confundir estado do modelo com mensagem.

### E. Organização e testes de comportamento

Recuperar 303,305,307,308,309,311. Contrastar campo local reiniciado por clique e acumulador de instância; separar limpeza de campo, reinício e encerramento. Métodos auxiliares compartilhados em vez de depender de doClick; mudanças programáticas de seleção podem gerar eventos. Separar modelo, tratador e renderização derivada; ensinar testes de sequência, fronteira, estado proibido, idempotência, isolamento de instâncias e contraexemplos. Testar habilitação após cada ação. Não exigir padrões arquiteturais formais. Mostrar diagnóstico por rastreamento antes de alterar código.

### F. Projeto integrador E01

Quatro entregas: contrato/tabela de transições; rastreamento de sequências e invariantes; modelo e interface em pseudocódigo ou Java 8 opcional; relatório de testes. Incluir código de modelo puro independente de Swing e adaptador Swing opcional, sem dados reais, armazenamento ou dependências externas. Cobrir todos os 17 estados admissíveis (9 abertos, 8 encerrados), quantidades de -1 a 9 para Reservar/Retirar, confirmações SIM/NÃO/CANCELAR/FECHAR, ações sem alteração, isolamento e sequências. Comparar transições com oráculo independente; testar gramática textual e projeção de habilitação separadamente. Se houver execução Java registrar versão, comandos, resultados e limitações de tela; não confundir alvo Java 8 com JVM 8. Testar Swing no EDT e não declarar janela testada sem ambiente gráfico. Auditoria integral ao final.

## Critérios editoriais

Objetivos, recuperação breve, conteúdo novo ensinado antes de cobrar, exemplos resolvidos, atividades com pistas e soluções, síntese, fontes e limites. Separar regras acadêmicas dos cenários autorais. Não incorporar exercícios práticos oficiais de Portugol/Java ainda não produzidos pela usuária. Não modificar manifesto, catálogo, banco transversal ou runtime. Próxima produção A. CI do planejamento pendente.

Conferência preliminar em JavaScript: 374 transições de Reservar/Retirar sobre estados admissíveis e quantidades -1 a 9 preservaram o invariante. Não é teste de implementação Java nem validação exaustiva de todas as ações.

CI do planejamento aprovada (46661909804). Unidade A produzida: [Da sequência à reação](multidisciplinas-decisao-evento-A.md), oito capítulos e 14 atividades com pistas e soluções. 204 comparações matemáticas em JavaScript, 198 casos de reserva/retirada na fase aberta e seis passos de rastreamento. Sem execução Portugol ou Java. CI pendente. Próxima produção: B, Estado e transições.

CI da unidade A aprovada (46663022509). Unidade B produzida: [Estado e transições](multidisciplinas-decisao-evento-B.md), oito capítulos e 15 atividades com pistas e soluções. 550 comparações em JavaScript (544 casos individuais e seis passos de sequência); confirmações modeladas como SIM/não-SIM. Fragmento Java para leitura, não compilado. CI pendente. Próxima produção: C, Eventos e componentes Swing.

CI da unidade B aprovada (46664183827). Unidade C produzida: [Eventos e componentes Swing](multidisciplinas-decisao-evento-C.md), oito capítulos e 15 atividades. ContadorEventos compilado --release 8 em OpenJDK 21.0.12.1, major 52; 32 verificações headless na EDT aprovadas. Não JVM 8, NetBeans ou janela gráfica. CI pendente. Próxima produção: D, Validar antes de modificar.

CI da unidade C aprovada (46664716731). Unidade D produzida: [Validar antes de modificar](multidisciplinas-decisao-evento-D.md), oito capítulos, 15 atividades, exemplo ValidacaoE01 com 38 verificações headless aprovadas em OpenJDK 21.0.12.1, --release 8, major 52. Sem teste de diálogos reais ou JVM 8. CI pendente. Próxima produção: E, Organização e testes de comportamento.

CI da unidade D aprovada (46665442188). Unidade E produzida: [Organização e testes de comportamento](multidisciplinas-decisao-evento-E.md), oito capítulos e 16 atividades com pistas e soluções. 1121 comparações agrupadas em JavaScript (544 casos individuais, estado/aceitação e projeção; 11 passos de sequência, estado/projeção/isolamento). Sem execução Java ou Swing nesta unidade. CI pendente. Próxima produção: F, Projeto integrador E01.

CI da unidade E aprovada (46668007615). Unidade F produzida: [Projeto integrador E01](multidisciplinas-decisao-evento-F.md), oito capítulos e quatro entregas; modelo independente, painel Swing e testes reproduzíveis com cobertura planejada de 544 casos individuais, gramática textual e sequência de componentes na EDT. Execução Java ainda não confirmada; não declarar aprovação até execução efetiva. CI pendente. Próxima etapa: auditoria integral A–F.

CI da unidade F aprovada (46669904600). [Auditoria editorial](multidisciplinas-decisao-evento-auditoria.md): 48 capítulos, 75 atividades, um projeto; 100 verificações estruturais e 3593 verificações Java efetivamente executadas em transcrições dos exemplos. CI de consolidação pendente. Próxima prioridade: Do modelo aos objetos.
