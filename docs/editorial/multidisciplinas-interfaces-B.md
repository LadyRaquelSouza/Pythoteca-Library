# Interfaces que comunicam — B. Componentes que expressam intenção

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas304,305,306; unidade A. Etapa 5. Entrega escrita suficiente, prática Swing opcional.

## Objetivos

- Escolher componentes segundo intenção e regra de interação.
- Distinguir agrupamento visual e lógico, identificação, valor e nome acessível.
- Relacionar exclusividade, independência, edição e disponibilidade ao contrato I01.
- Elaborar mapa de controles e critérios verificáveis sem depender de execução.

## 1. A intenção precede o componente

A aula 304 apresenta JFrame, contêineres, propriedades e a paleta Swing; 305 distingue a preparação da interface do tratamento de eventos; 306 apresenta mensagens e decisões por diálogo. A escolha semântica dos controles para I01 é aprofundamento autoral. Recuperamos a hierarquia visual de A sem exigir outra Multidisciplina.

Uma janela pode reunir informações, dados de entrada, escolhas e comandos. Cada elemento tem uma finalidade: um rótulo identifica ou informa; um campo recebe texto; uma alternativa representa uma escolha; um botão solicita uma ação. A aparência pode variar com o tema sem modificar a finalidade. O Look and Feel é o conjunto de regras de aparência e comportamento visual adotado pela interface Swing.

Antes de selecionar um componente, formule a intenção: a pessoa deve ler, preencher, escolher uma alternativa, marcar uma preferência, executar uma operação ou acompanhar seu resultado? Essa distinção ajuda a decidir qual componente expressa a intenção com menor ambiguidade. Um botão com texto "Cabo" pode significar selecionar, adicionar ou comprar; o texto isolado não especifica a regra. Em I01, Cabo é uma opção de material, não uma operação de aquisição.

## 2. Janela, contêiner e organização

JFrame é uma janela de nível superior; JPanel agrupa componentes dentro de uma interface. Um gerenciador de layout calcula posição e tamanho dos elementos segundo suas regras, em vez de depender necessariamente de coordenadas fixas. GroupLayout organiza grupos horizontais e verticais, FlowLayout dispõe componentes em sequência e BorderLayout usa regiões. Não é necessário escrever GroupLayout manualmente para compreender a função de um painel.

Em I01, separe contexto da tarefa, dados obrigatórios, preferência opcional, ações e estado. Cada grupo pode ocupar uma região ou painel, desde que a leitura permaneça coerente. Um JPanel não valida os campos que contém; agrupar visualmente não cria regra de domínio. Um ButtonGroup, apresentado adiante, tem papel lógico e não substitui um JPanel.

Exemplo resolvido: Material e Quantidade pertencem à seção de preenchimento; Conferir e Confirmar pertencem ao grupo de ações, mas são operações distintas; a mensagem de estado pertence à informação de retorno. Um layout com três grupos facilita a interpretação sem exigir três janelas. Abrir uma janela para cada campo torna o fluxo mais difícil de acompanhar e não é necessário para I01.

No NetBeans, preservar os arquivos .java e .form e modificar propriedades gerenciadas no modo Design. Não forçar edição de initComponents nem presumir que um código de montagem produzido à mão seja equivalente ao gerado. O planejamento pode ser entregue como mapa de componentes, independentemente de IDE.

## 3. Rótulo, identificador, nome acessível e valor

Um JLabel pode apresentar texto de identificação ou informação. JTextField permite entrada de uma linha; JTextArea, quando apropriada, representa texto de várias linhas. Um rótulo persistente não desaparece quando o usuário digita. O texto de exemplo dentro do campo, se empregado, é ajuda e não substitui o rótulo. Para quantidade em I01, escrever "Quantidade (obrigatória)" e manter a instrução "Um dígito de 1 a 9, sem espaços ou sinais" disponível.

Distinguir quatro elementos: identificador Java (txtQuantidade), rótulo visível (Quantidade), nome acessível (informação textual que identifica o controle para tecnologias assistivas) e valor atual ("3", por exemplo). Renomear a variável não modifica automaticamente o texto exibido nem garante nome acessível. JLabel.setLabelFor pode estabelecer uma associação entre rótulo e componente, aprofundada em C. Não inferir comportamento de leitor de tela apenas pelo desenho.

O JTextField guarda String, inclusive quando se digitam algarismos. O contrato I01 exige exatamente um dígito ASCII de 1 a 9: " 3", "+3", "03" e "3 " são inválidos, mesmo que uma conversão possa interpretar algum deles como número. A escolha de campo textual permite estudar formato e validação; um spinner numérico seria outra decisão de interação e não deve ser introduzido como substituição silenciosa do contrato. A validação completa será desenvolvida em D.

Um JLabel é adequado para informação breve; para um resultado textual que a pessoa precisa selecionar e copiar, pode ser adequado um JTextField ou JTextArea não editável e habilitado. O tipo de componente e suas propriedades precisam corresponder ao uso, não somente ao formato dos dados.

## 4. Escolher uma alternativa ou marcar uma preferência

A aula 304 já apresenta JComboBox, JRadioButton, JCheckBox e ButtonGroup na paleta. Antecipamos suas funções de forma explícita, sem exigir a aula 308, que as aplicará ao cadastro de alunos.

JComboBox permite apresentar opções em uma lista suspensa. Em I01, o combo não editável contém Cabo, Adaptador e Etiqueta. Inicialmente não há seleção real: pode-se usar índice -1 e uma instrução externa; não tratar uma instrução fictícia como material válido. O índice 0, se a lista contém apenas os três materiais, representa Cabo. Não copiar indiscriminadamente a condição de índice zero usada em outro formulário com item inicial de instrução. getSelectedItem pode retornar null quando não há escolha.

JRadioButton representa uma alternativa; ButtonGroup coordena a exclusividade entre botões associados. Adicionar Estudo e Demonstração ao mesmo grupo permite selecionar no máximo um. O grupo pode começar sem seleção e clearSelection permite restaurar ausência. A exclusividade não garante que uma escolha obrigatória foi feita. ButtonGroup não aparece na tela por si só; usar também um contêiner visual e identificação de finalidade.

JCheckBox representa uma escolha independente. Em I01, Receber resumo visual começa desmarcada e não interfere na validade dos campos obrigatórios. Marcá-la altera a preferência de apresentação e invalida eventual resumo conferido anteriormente segundo o contrato. Mesmo desmarcada, o resumo textual continua suficiente. Não utilizar dois checkboxes independentes para representar Estudo e Demonstração, pois ambos poderiam ficar marcados, salvo implementação adicional que simule exclusividade.

JToggleButton representa estado alternável; JButton normalmente expressa uma ação pontual. Escolher por semântica: um botão "Conferir" não deve aparentar ser uma preferência persistente. Não exigir que todos os componentes tenham a mesma forma.

## 5. Ações, disponibilidade e informação de resultado

JButton solicita uma ação que pode ser acionada por teclado ou mouse conforme configuração. O evento deve consultar o estado atual, não presumir que o clique por si só realiza uma operação. A aula 305 distingue registrar ouvinte de executar tratamento. O nome visível precisa identificar o efeito: Conferir solicitação, Confirmar, Limpar.

Um controle desabilitado não é o mesmo que um campo não editável. setEnabled(false) torna indisponível a interação normal; setEditable(false) impede edição direta em componentes de texto sem impedir que o programa atualize o conteúdo. Um campo não editável e habilitado normalmente permite seleção e cópia. Não confundir somente leitura com garantia de segurança ou imutabilidade do modelo. A apresentação visual varia com Look and Feel.

Em I01, Confirmar fica indisponível ou é impedido enquanto não existe candidato atual válido. Uma edição posterior invalida a conferência. Depois de confirmar, campos e operações de edição/conferência permanecem indisponíveis até Limpar autorizado, impedindo confirmação duplicada. O estado deve ser explicado em texto, não apenas por tom acinzentado. A disponibilidade do componente ajuda o usuário, mas não substitui verificação de regras no tratamento da ação.

Uma mensagem exibida por showMessageDialog comunica informação e não coleta decisão Sim/Não. Para autorizar uma operação, showConfirmDialog oferece opções e retorna um resultado que precisa ser tratado. Um ícone de pergunta não altera a natureza de showMessageDialog. Fechar, negar e cancelar não equivalem a autorizar. A unidade D desenvolverá mensagens, validação e fluxo completo; aqui basta escolher o controle coerente com a intenção.

## 6. Laboratório escrito: mapa de componentes I01

A tabela representa uma solução possível no Swing convencional, não uma interface já executada. O contrato de domínio e as operações permanecem os do [planejamento](multidisciplinas-interfaces.md).

| Intenção | Componente proposto | Estado ou propriedade inicial |
|---|---|---|
| Janela da tarefa | JFrame | título Solicitação de materiais |
| Agrupar informações | JPanel | grupos de entradas, ações e resultado |
| Identificar campos | JLabel | rótulos persistentes, obrigatoriedade em texto |
| Escolher material | JComboBox | não editável, três opções, índice -1 |
| Informar quantidade | JTextField | vazio, instrução de formato próxima |
| Escolher finalidade | dois JRadioButton e um ButtonGroup | nenhum selecionado |
| Preferência independente | JCheckBox | desmarcada |
| Conferir | JButton | disponível antes da confirmação final |
| Confirmar | JButton | indisponível até conferência válida e atual |
| Limpar | JButton | disponível; autorização conforme contrato |
| Comunicar estado | JLabel ou área textual | aguardando preenchimento |
| Mostrar resumo textual | JTextArea habilitada, não editável | vazio até conferência válida |

O resumo adicional visual só complementa o texto quando a preferência está marcada; não substitui dados essenciais nem exige novo componente obrigatório. O mapa registra a intenção, não a ordem de foco ainda não ensinada.

Fragmento de configuração Swing convencional, Java 8, não executável isoladamente. Pressupõe componentes previamente instanciados, importações javax.swing apropriadas e execução em contexto adequado de montagem da interface. Não inserir em região protegida do NetBeans. Neste exemplo, os itens do combo são exatamente os três materiais, sem item instrucional; os dois rádios não pertencem a outro grupo e o grupo é novo.

```java
// Fragmento: configurar componentes existentes, não um programa completo.
cmbMaterial.setEditable(false);
cmbMaterial.setSelectedIndex(-1);
txtQuantidade.setText("");
ButtonGroup grupoFinalidade = new ButtonGroup();
grupoFinalidade.add(rdbEstudo);
grupoFinalidade.add(rdbDemonstracao);
grupoFinalidade.clearSelection();
chkResumoVisual.setSelected(false);
btnConfirmar.setEnabled(false);
txtResumo.setEditable(false);
txtResumo.setEnabled(true);
```

A referência ao ButtonGroup deve permanecer disponível onde a futura operação Limpar precisar dela; se a montagem estiver em método separado, manter o grupo como campo da classe em vez de variável local. No GUI Builder, utilizar o grupo criado pelo editor e associar os rádios por propriedade, sem criar um segundo grupo. O trecho não instala ouvintes, não valida, não garante foco ou nome acessível e não implementa o ciclo completo.

Entregue mapa próprio com identificador, texto visível, papel, valores aceitos, estado inicial e motivo da escolha de cada controle. Verifique oito critérios previstos: material começa sem seleção real; quantidade permanece texto; finalidade é exclusiva e começa sem escolha; preferência é independente; rótulos persistem; Conferir e Confirmar são distinguíveis; confirmação indisponível é explicada em texto; resumo é legível e não editável pelo usuário. Não exigir execução nem considerar estes critérios observados no runtime.

## 7. Atividades de aplicação

### B1. Intenção
Qual componente expressa uma ação pontual de conferir?
Pista: Ação versus estado.
Solução: JButton.

### B2. Contêiner
JPanel e ButtonGroup cumprem a mesma função?
Pista: Visual versus lógico.
Solução: Não; JPanel agrupa visualmente, ButtonGroup coordena exclusividade.

### B3. Layout
GroupLayout é obrigatório em toda aplicação Swing?
Pista: Gerenciadores diferentes.
Solução: Não; escolher gerenciador adequado.

### B4. Identificador
Renomear txtQuantidade para txtNumero muda necessariamente o rótulo visível?
Pista: Propriedades distintas.
Solução: Não.

### B5. Rótulo
Por que não usar somente texto de exemplo dentro do campo?
Pista: Identificação depois de digitar.
Solução: O exemplo pode desaparecer; manter rótulo persistente.

### B6. Nome acessível
O nome da variável Java é suficiente para identificar controle a leitor de tela?
Pista: Semântica não inferida.
Solução: Não; associação e nome acessível exigem atenção.

### B7. Tipo
JTextField com texto 3 contém diretamente um int?
Pista: Representação.
Solução: Não; getText retorna String.

### B8. Formato
Quantidade +3 é válida em I01 se puder ser convertida em inteiro?
Pista: Contrato textual.
Solução: Não; exatamente um dígito de 1 a 9.

### B9. Combo
Combo com apenas Cabo, Adaptador e Etiqueta tem índice 0. É ausência?
Pista: Modelo real.
Solução: Não; é Cabo.

### B10. Ausência
Como representar ausência inicial nesse combo?
Pista: Índice sem seleção.
Solução: setSelectedIndex(-1), com instrução externa.

### B11. Exclusividade
Dois rádios sem ButtonGroup garantem escolha exclusiva?
Pista: Agrupamento lógico.
Solução: Não.

### B12. Obrigatoriedade
ButtonGroup garante pelo menos uma alternativa marcada?
Pista: Estado inicial.
Solução: Não; pode haver ausência, que deve ser validada.

### B13. Preferência
Desmarcar Receber resumo visual torna solicitação inválida?
Pista: Opção independente.
Solução: Não; resumo textual continua disponível.

### B14. Somente leitura
Qual propriedade impede edição direta de campo textual mas permite atualização pelo programa?
Pista: Editable.
Solução: setEditable(false).

### B15. Disponibilidade
setEnabled(false) equivale a setEditable(false)?
Pista: Interação versus edição.
Solução: Não; são propriedades diferentes.

### B16. Conferência
Editar quantidade após conferir mantém Confirmar disponível sem nova conferência?
Pista: Candidato atual.
Solução: Não; invalidar candidato e impedir confirmação.

### B17. Decisão
showMessageDialog com QUESTION_MESSAGE recolhe Sim/Não?
Pista: Tipo de mensagem versus método.
Solução: Não; usar método de confirmação apropriado.

### B18. Limites
Configurar os controles prova acessibilidade e funcionamento na Pythoteca 2?
Pista: Escopo da evidência.
Solução: Não; exige revisão e testes no ambiente real.

## 8. Síntese e continuidade

Um controle representa uma intenção, não apenas um desenho. Contêineres organizam visualmente; grupos lógicos coordenam escolhas; propriedades de edição e disponibilidade são independentes; rótulos, identificadores, nomes acessíveis e valores não são equivalentes. A validação de domínio continua necessária mesmo quando a interface restringe escolhas.

Na unidade C, estudaremos como acessar e operar esses componentes por uma sequência lógica, relacionando foco, teclado, escala e organização. Em D, integraremos feedback e decisões. Nenhuma execução Swing é obrigatória nesta unidade; a compatibilidade da Pythoteca 2 será revisada quando o ambiente estiver estabilizado.

## Registro editorial

Reconsultados capítulos pertinentes de [304](../../modules/aula304.json), [305](../../modules/aula305.json) e [306](../../modules/aula306.json). Apostilas originais não reabertas. Seleção semântica, mapa I01 e oito critérios previstos são aprofundamentos autorais. Um fragmento Java identificado, sem classe completa ou ponto de entrada; não compilado isoladamente. Nenhuma execução Swing, teste com leitor de tela, NetBeans, runtime interno ou certificação de acessibilidade. Contrato I01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
