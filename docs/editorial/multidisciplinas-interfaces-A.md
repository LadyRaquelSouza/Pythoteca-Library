# Interfaces que comunicam — A. Hierarquia visual e leitura

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas401,403,502,503. Etapa 4. Entrega escrita suficiente; não exige Java.

## Objetivos

- Identificar tarefa, informação prioritária e ordem de leitura.
- Relacionar hierarquia, tipografia, proximidade, agrupamento e alinhamento à compreensão.
- Distinguir estrutura semântica de aparência e reconhecer efeitos de escala e janela.
- Justificar um esboço adaptável, com informação essencial independente de cor.

## 1. Da aparência à tarefa

A aula 401 distingue o sistema operacional, a área de trabalho e os aplicativos; 403 trata aparência, escala e resolução; 502 apresenta propriedades de caracteres e parágrafos; 503 distingue estilos, temas, listas, tabelas e elementos visuais. A aplicação conjunta desses conhecimentos ao desenho de interfaces é aprofundamento autoral.

Uma interface comunica possibilidades de ação, informações, restrições e resultados. Antes de escolher cor, tamanho ou posição, pergunte: quem precisa usar o sistema, o que pretende realizar e quais informações precisa para decidir? Neste laboratório a pessoa solicita materiais didáticos fictícios, sem estoque ou transmissão remota. O desenho deve permitir preencher dados, conferir e confirmar uma solicitação na sessão.

Exemplo: um título enorme "Bem-vindo!" e três botões sem rótulo podem chamar atenção, mas não explicam a tarefa. Um título "Solicitação de materiais", campos identificados e ações nomeadas tornam a finalidade explícita. Aparência, compreensão e funcionamento são propriedades distintas; nenhuma delas, isoladamente, garante uma boa experiência.

## 2. Hierarquia: decidir o que deve ser percebido primeiro

Hierarquia visual é a organização de elementos segundo importância e relação. Tamanho, peso tipográfico, posição, espaçamento e contraste ajudam a distinguir níveis. Nem todo destaque deve ser máximo; quando tudo compete por atenção, torna-se difícil reconhecer prioridades. Hierarquia não é ranking universal: depende da tarefa.

Para I01, a primeira leitura deve responder: o que fazer? Em seguida: quais dados fornecer, em que formato, qual ação realizar e qual é o estado atual? Um aviso necessário para prosseguir deve estar próximo da decisão correspondente, e não enterrado em rodapé. A ação Confirmar é distinta de Conferir; a primeira não deve parecer disponível antes de uma conferência válida. A unidade D formalizará esse comportamento.

No Word, Título 1 e Título 2 representam níveis de estrutura; tamanho grande e negrito manual não criam automaticamente esses níveis. Em uma interface, aparência de título também não garante que uma tecnologia assistiva reconheça seu papel. O desenho visual precisa corresponder à estrutura real, que será aprofundada em C/E. Nesta etapa basta distinguir intenção, aparência e estrutura.

Exemplo resolvido: relatório com título principal, seção "Materiais", subseção "Instruções" e corpo. Aplicar o mesmo destaque a cada frase elimina a hierarquia; usar níveis de título coerentes e corpo regular preserva distinções. Não saltar níveis apenas para conseguir um tamanho menor; ajustar o estilo correspondente.

## 3. Proximidade, agrupamento e alinhamento

Elementos relacionados devem parecer relacionados. Proximidade e espaço ajudam a formar grupos: rótulo próximo do campo, instrução junto do dado exigido, ações reunidas por finalidade. Uma borda pode auxiliar, mas não é a única forma de agrupamento. Agrupar elementos não significa que seus valores tenham a mesma regra.

Imagine dois campos Material e Quantidade com ambos os rótulos equidistantes dos dois campos. A pessoa pode associar o rótulo errado ao campo. Colocar cada rótulo acima de seu campo e reduzir o espaço interno de cada conjunto melhora a relação visual; aumentar o espaço entre conjuntos evidencia a separação. O rótulo deve continuar identificável após o preenchimento.

Alinhamento cria referências estáveis para localizar elementos. Textos corridos em português geralmente se beneficiam de alinhamento à esquerda; números comparáveis em tabelas podem ser alinhados de maneira coerente com suas unidades. Não existe obrigação de centralizar todos os títulos ou controles. Não simular estrutura com espaços repetidos: a aula 502 distingue margens, recuos, tabulações e parágrafos; 503 distingue tabela real de texto alinhado manualmente.

Exemplo: em lista de materiais, usar cabeçalhos Material e Quantidade e uma linha por item se a tarefa for comparar valores. Se a tarefa for escolher apenas um material, apresentar opções identificadas é mais adequado do que obrigar a interpretar uma tabela decorativa. Escolher a representação pela finalidade.

## 4. Tipografia e consistência

Fonte, tamanho, peso e espaçamento influenciam legibilidade. A aula 502 distingue formatação de caracteres, parágrafos e espaçamentos. Uma palavra importante pode receber ênfase; um parágrafo inteiro em negrito pode tornar a ênfase indistinta. Evitar textos longos em maiúsculas ou estilos ornamentais que dificultem reconhecimento; não estabelecer um tamanho universal sem considerar dispositivo, fonte e contexto.

Consistência significa que elementos de função semelhante recebem tratamento semelhante, sem impedir diferenças necessárias. Se botões de ação têm texto verbal, manter o padrão: Conferir solicitação, Confirmar, Limpar. Evitar alternar entre "OK", "Enviar", "Pronto" e "Confirmar" para a mesma operação sem explicação. Não usar "Salvar" quando o sistema não persiste dados. Identificar o resultado real da ação.

Na referência acadêmica de Word 2016 PT-BR, Ctrl+N aplica negrito, Ctrl+I itálico, Ctrl+S sublinhado e Ctrl+E centraliza; são comandos contextualizados, não universais. O manual distingue Ctrl+Espaço para retirar formatação direta de caracteres. A aula 503 permite atualizar propriedades por estilos reutilizáveis; tema, estilo e modelo têm finalidades diferentes. A divergência de atalhos entre fontes continua documentada no curso.

Exemplo resolvido: dois títulos de seção de mesmo nível usam o mesmo estilo, mesmo que um contenha mais palavras. Alterar a definição do estilo permite manutenção conjunta; duplicar manualmente a aparência pode produzir divergência. Na interface, uma regra visual compartilhada também facilita manutenção, sem exigir código nesta unidade.

## 5. Ordem de leitura, escala e conteúdo

A ordem visual deve acompanhar a sequência lógica da tarefa: contexto, entradas, instruções, ações e resultado. Isso não exige layout único; uma distribuição em colunas pode funcionar se relações e sequência continuarem claras. Em janela estreita, uma coluna pode preservar melhor a leitura. Não depender de posição como única identificação: "clique no botão à direita" perde sentido quando a janela muda.

A aula 401 distingue minimizar, maximizar, restaurar e organizar janelas; a 403 distingue resolução, escala do sistema, tamanho de ícones e aparência. Aumentar escala não acrescenta pixels físicos; zoom de um documento não é o mesmo que escala de todo o sistema. Em desenho flexível, texto maior e janelas menores podem exigir reorganização ou rolagem, sem encobrir informações essenciais. Não alterar configurações de computadores compartilhados; nesta unidade basta simular no papel duas larguras.

Texto alternativo descreve conteúdo relevante de imagens, como introduzido em 503. Uma imagem decorativa não substitui instrução necessária; um ícone sem significado evidente precisa de identificação adequada. Informação essencial não deve depender exclusivamente da cor, do som, da posição ou de imagem. A unidade E tratará critérios quantitativos de contraste; a C aprofundará navegação e foco. Não declarar conformidade de acessibilidade com base em esboço visual.

Exemplo: em largura maior, Material e Quantidade podem ocupar colunas, com rótulos próprios; em largura reduzida, podem ser empilhados, preservando a ordem Material, Quantidade, Finalidade. Ações e mensagens continuam disponíveis, sem presumir que todas apareçam simultaneamente na tela.

## 6. Laboratório escrito: reorganizar I01

O contrato detalhado permanece no [planejamento](multidisciplinas-interfaces.md). Nesta unidade não implementar validação nem eventos. Projetar uma primeira leitura orientada à tarefa, respeitando o domínio já definido: material Cabo/Adaptador/Etiqueta; quantidade exatamente um dígito ASCII de 1 a 9; finalidade Estudo/Demonstração exclusiva; opção independente Receber resumo visual. Inicialmente não há seleções, quantidade está vazia e opção desmarcada. Confirmar depende de conferência válida; Limpar tem autorização conforme contrato.

Esboço propositalmente inadequado (descrição, não interface executável):

```text
BEM-VINDO!!!
[      ]       [?]     [      ]
  [OK]   [OK]   [X]
            (informações pequenas no rodapé)
```

Problemas: finalidade indefinida, entradas sem identificação, ações ambíguas, instruções deslocadas, ordem de leitura pouco clara. Não se pode inferir comportamento pelos símbolos; não há critério de aceitação observável.

Esboço de referência (coluna única, representação textual):

```text
Solicitação de materiais
Preencha os campos obrigatórios e confira a solicitação.

Material (obrigatório)
[Selecione: Cabo / Adaptador / Etiqueta]

Quantidade (obrigatória)
[     ]  Um dígito de 1 a 9, sem espaços ou sinais.

Finalidade (obrigatória)
( ) Estudo
( ) Demonstração

[ ] Receber resumo visual

[Conferir solicitação]
[Confirmar — indisponível até conferir]
[Limpar]

Estado: aguardando preenchimento.
```

Os colchetes e parênteses são convenções do esboço, não especificação de componentes reais. O aviso de indisponibilidade é anotação do desenho, não exigência de colocar toda a frase dentro do botão; na implementação, usar texto de apoio e estado de controle coerentes. O resumo textual permanece suficiente com opção visual desmarcada. Não simular confirmação ou dados persistidos.

Exercício aplicado: desenhar alternativa larga e estreita, indicar ordem de leitura, marcar grupos, justificar destaque principal e identificar onde aparecem instruções e estado. Comparar ambas com a seguinte matriz de aceitação escrita: título explica tarefa; quatro grupos têm identificação; obrigatoriedade e formato explícitos; ações distinguíveis; condição de confirmação comunicada; estado inicial compreensível sem cor; nenhuma informação desaparece na versão estreita; ordem lógica preservada. Oito critérios previstos, não resultados de teste com usuários. A entrega em papel ou texto é suficiente.

## 7. Atividades de aplicação

### A1. Finalidade
Um painel possui título enorme Bem-vindo e nenhum nome nos controles. Sua finalidade está clara?
Pista: Identificar a tarefa.
Solução: Não; nomear tarefa e controles.

### A2. Prioridade
Por que destacar igualmente todas as informações pode dificultar a leitura?
Pista: Competição por atenção.
Solução: Porque elimina diferenças de importância.

### A3. Estrutura
Texto grande e negrito é necessariamente Título 1 no Word?
Pista: Aparência versus estilo estrutural.
Solução: Não; aplicar o nível estrutural adequado.

### A4. Níveis
Uma subseção precisa de fonte menor. Deve saltar de Título 1 para Título 3 só por aparência?
Pista: Separar nível e propriedades.
Solução: Não; escolher nível lógico e ajustar estilo.

### A5. Proximidade
Rótulo equidistante de dois campos produz qual problema?
Pista: Associação.
Solução: Pode tornar ambíguo qual campo ele identifica.

### A6. Espaçamento
Como evidenciar três grupos sem bordas?
Pista: Relação e separação.
Solução: Menor espaço interno e maior espaço entre grupos, com alinhamento coerente.

### A7. Tabela
Alinhar colunas com espaços repetidos equivale a tabela estruturada?
Pista: Representação real.
Solução: Não.

### A8. Escolha
Para comparar quantidades de vários materiais, que representação pode ajudar?
Pista: Linhas e cabeçalhos.
Solução: Tabela com cabeçalhos e uma linha por material.

### A9. Consistência
Dois botões com a mesma finalidade deveriam ter rótulos arbitrariamente diferentes?
Pista: Previsibilidade.
Solução: Não; usar termos coerentes, salvo diferença real de ação.

### A10. Mensagem
I01 confirma uma solicitação em memória. Pode chamar a ação de Salvar em arquivo?
Pista: Operação efetiva.
Solução: Não; comunicar confirmação na sessão sem persistência.

### A11. Word
Quais atalhos para negrito e sublinhado constam no manual Bradesco 2016 PT-BR?
Pista: Contexto acadêmico.
Solução: Ctrl+N e Ctrl+S, respectivamente; não universalizar.

### A12. Estilo
Qual vantagem de alterar um estilo compartilhado em vez de editar cada título manualmente?
Pista: Manutenção.
Solução: Atualizar propriedades de modo coerente nos trechos que o usam.

### A13. Escala
Aumentar escala para 125% aumenta número de pixels físicos?
Pista: Distinguir grandezas.
Solução: Não; altera tamanho aparente conforme configuração.

### A14. Janela
Maximizar janela é equivalente a mudar resolução?
Pista: Organização versus pixels.
Solução: Não.

### A15. Ordem
Uma interface passa de duas colunas a uma. Que relação precisa conservar?
Pista: Sequência da tarefa.
Solução: Rótulos e campos associados e ordem lógica de leitura.

### A16. Posição
Por que instruir apenas clique no botão da direita é frágil?
Pista: Layout adaptável.
Solução: A posição pode mudar; identificar a ação pelo nome.

### A17. Cor
Marcar campo obrigatório somente em vermelho é suficiente para leitura sem cor?
Pista: Redundância textual.
Solução: Não; indicar obrigatoriedade em texto.

### A18. Avaliação
Um esboço visual aprovado pelos oito critérios comprova acessibilidade completa?
Pista: Escopo da evidência.
Solução: Não; ainda é necessário verificar implementação e condições reais de uso.

## 8. Síntese e continuidade

Hierarquia, agrupamento, alinhamento e consistência são recursos para comunicar intenção. Estrutura e aparência devem colaborar, mas não são equivalentes. A qualidade do desenho depende da tarefa, das condições de leitura e das informações disponíveis, não de quantidade de efeitos visuais.

Em B, escolheremos componentes que expressem corretamente as intenções já identificadas: entrada, escolha exclusiva, opção independente, ação e informação. Não é necessário Java para concluir A. A análise de foco, feedback e contraste será aprofundada nas unidades seguintes; não cobrar mecanismos ainda não ensinados.

## Registro editorial

Reconsultados capítulos pertinentes de [401](../../modules/aula401.json) (1,4), [403](../../modules/aula403.json) (1,2), [502](../../modules/aula502.json) (1,3,4,8) e [503](../../modules/aula503.json) (1–5). Apostilas originais não reabertas. Hierarquia aplicada à interface, esboços I01 e oito critérios previstos são aprofundamentos autorais. Não houve avaliação com usuários, execução em Word/Windows/KDE, teste de escala real, código Java ou certificação de acessibilidade. Contrato I01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
