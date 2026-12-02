# Interfaces que comunicam — C. Navegação, foco e escala

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas401,403,304,305,502,504; A,B. Etapa 6. Entrega escrita suficiente, prática externa opcional.

## Objetivos

- Distinguir foco, seleção, ativação e ordem de leitura.
- Projetar navegação por teclado, associação de rótulos e indicação de foco.
- Relacionar escala, resolução e layout a acesso ao conteúdo.
- Elaborar percurso I01 e critérios de avaliação sem confundir previsão com teste real.

## 1. Acesso à tarefa, não apenas à tela

A unidade A organizou a leitura e B escolheu componentes pela intenção. A aula 401 aborda janelas e navegação no Windows; 403 distingue escala e resolução; 304 apresenta contêineres e layouts; 305 descreve eventos e solicitação de foco; 502 trabalha navegação e seleção de texto; 504 distingue leitura em voz alta, estrutura e acessibilidade. Integrar essas bases a um percurso de interação é aprofundamento autoral.

Uma interface precisa permitir localizar, compreender e operar os controles necessários. A pessoa pode usar teclado, mouse ou tecnologias assistivas, mudar o tamanho da janela ou ampliar a apresentação. Essas condições não são defeitos a serem eliminados. O desenho deve preservar a tarefa dentro das condições suportadas. Uma tela que parece organizada em uma captura pode esconder um botão, exigir mouse ou apresentar uma ordem de foco incoerente.

I01 continua sendo uma solicitação fictícia, sem envio, armazenamento em arquivo ou dados pessoais. Nesta unidade, projetamos e analisamos a navegação; não implementamos validação, persistência nem certificamos acessibilidade.

## 2. Foco, seleção, ativação e ordem

Foco de teclado identifica o componente que recebe a entrada de teclado no contexto da janela. Seleção identifica uma opção, item ou trecho selecionado. Ativação solicita uma ação. São conceitos distintos: um botão pode receber foco sem ser acionado; uma opção de rádio pode continuar selecionada enquanto o foco está em outro controle; um campo pode conter texto sem que o texto inteiro esteja selecionado.

Ordem de leitura descreve como a informação deve ser compreendida; ordem visual é a disposição percebida; ordem de foco é a sequência pela qual controles focalizáveis são alcançados. Elas devem colaborar, mas não são listas idênticas: um título informativo pode ser lido sem receber foco de edição, e um grupo de alternativas pode oferecer navegação interna própria. Não transformar todo rótulo em parada de Tab apenas para reproduzir a ordem visual.

Tab e Shift+Tab normalmente avançam e retrocedem no percurso de foco de formulários, conforme componente, política de travessia e Look and Feel. Alguns controles, como áreas de texto, podem interpretar Tab de outra forma; verificar a saída por teclado no ambiente efetivo. Setas costumam navegar entre opções de certos controles; Espaço ou Enter podem ativar ações dependendo dos vínculos de tecla e do contexto. Enter em um campo não deve confirmar inadvertidamente uma operação sensível. Não assumir que toda tecla tem o mesmo efeito em todo componente.

Exemplo: Material selecionado como Cabo, finalidade Estudo selecionada, foco em Quantidade. Digitar 3 altera o campo de quantidade, não muda por si só a finalidade. Avançar o foco não confirma a solicitação. Só a ação explícita definida pelo contrato pode confirmar.

## 3. Rótulos associados, mnemônicos e nomes acessíveis

Na unidade B distinguimos identificador Java, rótulo visível, nome acessível e valor. Um rótulo próximo do campo ajuda visualmente, mas proximidade por si só não estabelece relação programática. Em Swing convencional, JLabel.setLabelFor estabelece a associação com outro componente. setDisplayedMnemonic define uma tecla mnemônica do rótulo; quando o ambiente processa a combinação de ativação, pode transferir foco ao componente associado. JButton.setMnemonic define um mnemônico de botão, cuja ativação pode acionar a ação. Não confundir atalho geral, mnemônico de rótulo e ordem de Tab.

Fragmento Java 8, não programa completo. Pressupõe componentes já instanciados, execução no contexto adequado de montagem Swing e importação de java.awt.event.KeyEvent. As letras M, Q e C são propostas para esta janela; verificar conflitos com outros controles e com o ambiente.

```java
// Fragmento de configuração; não executar isoladamente.
lblMaterial.setLabelFor(cmbMaterial);
lblMaterial.setDisplayedMnemonic(KeyEvent.VK_M);
lblQuantidade.setLabelFor(txtQuantidade);
lblQuantidade.setDisplayedMnemonic(KeyEvent.VK_Q);
btnConferir.setMnemonic(KeyEvent.VK_C);
```

Em muitos ambientes desktop, Alt combinado com a tecla mnemônica permite a operação; modificadores, sublinhado visível e comportamento podem variar. Não prometer resultado sem teste. Para grupo de finalidade, usar identificação visível e verificar que cada alternativa e o contexto do grupo sejam reconhecíveis; um JPanel com borda titulada não garante sozinho a comunicação semântica a toda tecnologia assistiva.

Um nome acessível identifica o controle; uma descrição acessível pode fornecer informação complementar. Não usar a descrição como único nome, nem substituir o rótulo visível por informação invisível. Quando necessário, o Swing oferece AccessibleContext para consultar ou configurar propriedades acessíveis. A informação exposta depende do componente, implementação e ambiente; não declarar que definir uma propriedade garante anúncio por leitor de tela. Preservar o texto visível, testar a associação e verificar o que realmente é anunciado. No NetBeans, preferir propriedades gerenciadas pelo editor, preservando .java/.form; não editar à força initComponents.

## 4. Solicitar foco e conservar a navegação

A aula 305 separa limpar texto e solicitar foco: setText("") muda conteúdo, requestFocusInWindow() pede foco ao componente dentro da janela. A chamada pode falhar conforme visibilidade, habilitação, focalizabilidade e janela ativa. Um retorno positivo indica que a solicitação provavelmente será atendida, não comprovação de foco já obtido; conferir o foco efetivo quando necessário. Não mover foco continuamente nem roubar foco enquanto a pessoa escreve.

O contrato I01 prevê solicitar foco ao primeiro campo inválido na ordem Material, Quantidade, Finalidade. Isso acontece após ação explícita de conferência; a mensagem de erro precisa continuar compreensível independentemente do sucesso da solicitação. Ao limpar com autorização, faz sentido solicitar foco ao primeiro campo de preenchimento. Após negar ou fechar um diálogo, preservar dados e permitir retomar a tarefa; conferir retorno a um controle lógico, sem afirmar que qualquer Look and Feel restaura foco automaticamente.

Foco visível é a indicação perceptível de onde a entrada de teclado ocorrerá. Não remover contorno de foco apenas para obter aparência uniforme. Controle desabilitado normalmente não participa da travessia comum; essa condição precisa ser explicada em texto quando afeta uma operação. Não depender do foco como único sinal de erro. A interface não deve aprisionar a pessoa em um controle ou diálogo sem forma de sair por teclado.

Exemplo resolvido: após Conferir com material ausente e quantidade inválida, informar ambos os problemas, solicitar foco em Material, preservar os demais valores. Se o foco não mudar, o texto ainda indica o campo e a correção. Ao retornar a Quantidade, corrigir apenas o valor necessário. Validação completa e mensagens serão desenvolvidas em D.

## 5. Escala, resolução, tamanho de janela e layout

A aula 403 distingue resolução configurada (por exemplo 1920×1080), escala de apresentação e tamanho de ícones. Escala do sistema de 125% não cria novos pixels físicos. Zoom de um documento pode ampliar apenas seu conteúdo; aumentar fonte da aplicação é outra operação. Maximizar ou encaixar uma janela, como em Snap Layouts da aula 401, altera espaço de organização, não a resolução por si só. No KDE Plasma há recursos análogos, mas configurações, atalhos e comportamentos não são necessariamente os mesmos.

Gerenciadores de layout ajudam a distribuir componentes segundo espaço disponível e tamanhos preferidos. pack() ajusta a janela às dimensões preferidas; não garante que todo conteúdo caiba em qualquer monitor, escala ou janela reduzida. GroupLayout pode organizar campos em grupos; BorderLayout distribui regiões; uma solução com painéis aninhados e área rolável pode preservar acesso ao conteúdo. Não existe reorganização automática universal em todo layout Swing. Evitar depender de coordenadas absolutas e larguras calculadas para uma única fonte.

Exemplo: área disponível de 640 unidades lógicas; dois grupos com larguras mínimas de 300 e separação de 24 exigem 624, sem contar margens. Em 480 unidades essa disposição não cabe. Empilhar grupos, permitir quebra de texto ou oferecer rolagem são alternativas de projeto; contabilizar margens e espaço de rolagem. Trata-se de cálculo hipotético de layout, não conversão exata entre pixels físicos e unidades lógicas. O objetivo não é encolher texto até caber, mas preservar acesso e leitura.

Na prática opcional, observar uma janela em tamanho normal e reduzido, texto ampliado quando disponível e escala do ambiente sem alterar configurações de terceiros. Registrar dimensões, configuração, fonte/tema e se rótulos, campos, mensagens e ações permanecem acessíveis. Não exigir resolução específica nem que toda informação apareça ao mesmo tempo; rolagem utilizável é aceitável. Não afirmar suporte de escala no JDK 8, NetBeans ou runtime futuro sem observar o ambiente correspondente.

## 6. Documentos, teclado e laboratório I01

A aula 502 apresenta setas, Home/End, Ctrl+Home/End e extensões de seleção com Shift em contexto Word; a aula 401 apresenta Alt+Tab para alternar janelas e Windows+Tab para Visão de Tarefas. No manual Word 2016 PT-BR, Ctrl+T seleciona todo o documento; não transportar esse significado para um JTextField ou outro aplicativo. Page Up/Page Down deslocam aproximadamente uma tela, dependentes de zoom e layout. Navegar não equivale a selecionar e selecionar não equivale a alterar conteúdo.

A aula 504 relaciona títulos estruturados a sumário, texto alternativo à informação de imagens, cabeçalhos a tabelas e ordem de leitura coerente. Legenda visível identifica figura, texto alternativo descreve informação relevante; um não substitui automaticamente o outro. Leitura em voz alta sintetiza texto; um leitor de tela pode oferecer navegação e informação sobre elementos da interface. O verificador de acessibilidade encontra potenciais barreiras, não prova ausência delas. Comandos específicos do Virtual Vision não devem ser generalizados. Não exigir instalação de leitor de tela ou Windows.

Laboratório escrito: elaborar mapa de percurso para I01, considerando o [contrato](multidisciplinas-interfaces.md) e o [mapa de B](multidisciplinas-interfaces-B.md). Uma proposta inicial, não sequência garantida pela plataforma:

| Estado | Percurso lógico pretendido |
|---|---|
| Inicial/edição | Material → Quantidade → grupo Finalidade → Resumo visual → Conferir → Limpar |
| Conferência válida e atual | mesmo percurso, incluindo Confirmar entre Conferir e Limpar |
| Erro na conferência | mensagem identificável, solicitação de foco no primeiro inválido, percurso preservado |
| Confirmado | campos/edição/conferência indisponíveis, Limpar acessível e resumo textual disponível |

O grupo Finalidade representa uma estação lógica, não afirma que cada rádio seja ou não uma parada de Tab em todos os ambientes. Se o resumo textual for selecionável e copiável, incluir o acesso a ele em posição coerente (por exemplo após ações), sem confundir área vazia com informação útil. Não retirar meios de leitura para simplificar percurso. Testar navegação interna das alternativas, saída da área de resumo e retorno de diálogos; considerar Shift+Tab.

| Caso previsto | Critério de aceitação |
|---|---|
| C-T01 | Percurso inicial lógico, sem acionar operações ao apenas mover foco |
| C-T02 | Percurso reverso alcança controles disponíveis |
| C-T03 | Escolher finalidade por teclado sem criar seleção dupla |
| C-T04 | Foco perceptível em campos e ações |
| C-T05 | Rótulos associados e nomes identificáveis, sem depender de posição |
| C-T06 | Mnemônicos propostos sem conflito no ambiente testado |
| C-T07 | Confirmar indisponível antes de conferir, condição explicada |
| C-T08 | Erro comunica correção mesmo se pedido de foco falhar |
| C-T09 | Negar/fechar diálogo preserva dados e permite retomar percurso |
| C-T10 | Resumo copiável alcançável e abandonável por teclado |
| C-T11 | Janela reduzida mantém acesso a campos, estado e ações |
| C-T12 | Ampliação mantém leitura e acesso sem corte essencial |

Entregar dois esboços (largo e estreito), mapa de foco por estado, associações de rótulos, plano dos doze casos e limites. Na entrega escrita, registrar resultados esperados e marcar execução não realizada. Se praticar externamente, registrar resultados observados separadamente, incluindo sistema, JDK, Look and Feel, escala e tecnologia assistiva quando aplicável. Não declarar conformidade por inspeção do esboço.

## 7. Atividades de aplicação

### C1. Foco
Um botão recebe foco por Tab. Isso prova que executou sua ação?
Pista: Foco versus ativação.
Solução: Não; receber foco não é executar.

### C2. Seleção
Finalidade Estudo continua marcada enquanto foco está em Quantidade. Há contradição?
Pista: Estados distintos.
Solução: Não.

### C3. Ordem
Todo título visual deve receber foco de teclado?
Pista: Leitura versus travessia.
Solução: Não; pode ser informativo sem parada de foco.

### C4. Reverso
Qual convenção costuma percorrer controles em sentido inverso?
Pista: Travessia de foco.
Solução: Shift+Tab, dependendo do contexto.

### C5. Teclas
Tab tem comportamento idêntico em todos os controles?
Pista: Vínculos de tecla.
Solução: Não; conferir área textual e política de foco.

### C6. Rótulo
Qual método associa um JLabel ao componente correspondente?
Pista: Relação programática.
Solução: setLabelFor.

### C7. Mnemônico
Um mnemônico de rótulo e um de botão têm necessariamente o mesmo efeito?
Pista: Foco versus ação.
Solução: Não; o rótulo pode encaminhar foco, o botão pode acionar ação.

### C8. Conflito
Duas ações usam o mesmo mnemônico. Basta verificar os textos?
Pista: Ambiente e atalhos.
Solução: Não; verificar conflitos e comportamento efetivo.

### C9. Nome
Proximidade visual garante que leitor de tela anuncie rótulo?
Pista: Associação real.
Solução: Não.

### C10. Solicitação
requestFocusInWindow garante foco já obtido?
Pista: Pedido versus estado.
Solução: Não; verificar resultado efetivo.

### C11. Erro
Se pedido de foco em Material falhar, deve desaparecer a mensagem?
Pista: Informação independente.
Solução: Não; conservar identificação e correção textual.

### C12. Indicação
Remover contorno de foco por estética é sempre adequado?
Pista: Navegação perceptível.
Solução: Não; preservar indicação visível.

### C13. Escala
Escala de 125% cria mais pixels físicos?
Pista: Apresentação versus resolução.
Solução: Não.

### C14. Layout
Dois grupos de 300 e espaço de 24 cabem em largura 480?
Pista: Somar mínimos.
Solução: Não; exigem ao menos 624 sem margens.

### C15. Pack
pack() garante caber em qualquer monitor?
Pista: Tamanhos preferidos.
Solução: Não.

### C16. Atalhos
Ctrl+T do Word 2016 PT-BR seleciona tudo em qualquer campo Swing?
Pista: Contexto.
Solução: Não; não generalizar atalhos.

### C17. Imagem
Legenda visível substitui necessariamente texto alternativo?
Pista: Informações distintas.
Solução: Não.

### C18. Evidência
Verificador sem alertas e esboço legível certificam acessibilidade?
Pista: Limite de inspeção.
Solução: Não; verificar comportamento e condições reais.

## 8. Síntese e continuidade

Foco, seleção e ativação têm papéis diferentes. Ordem lógica e rótulos associados facilitam interação; controles e plataformas podem alterar comportamento de teclado. Layout precisa considerar espaço, escala, fonte e conteúdo. Acessibilidade envolve estrutura, operação e compreensão, não apenas aparência ou um teste automatizado.

Em D, estudaremos feedback, erros e decisões, incluindo o momento em que uma ação pode confirmar ou limpar I01. E aprofundará contraste e comunicação acessível. Entrega escrita suficiente; fragmentos Swing convencionais não substituem testes de interface nem antecipam a revisão de compatibilidade da Pythoteca 2.

## Registro editorial

Reconsultados capítulos pertinentes de [401](../../modules/aula401.json) (4), [403](../../modules/aula403.json) (2), [304](../../modules/aula304.json) (JFrame, rótulos, layouts e janela), [305](../../modules/aula305.json) (eventos, Limpar), [502](../../modules/aula502.json) (1) e [504](../../modules/aula504.json) (1,3,6). Apostilas originais não reabertas. Percurso, associações Swing, cálculo hipotético de layout e doze critérios previstos são aprofundamentos autorais. Um fragmento Java explicitamente não executável isoladamente, sem novo ponto de entrada. Não executados testes de teclado, foco, escala, leitores de tela, NetBeans, Windows/KDE, Swing ou runtime interno. Sem certificação de acessibilidade. Contrato I01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
