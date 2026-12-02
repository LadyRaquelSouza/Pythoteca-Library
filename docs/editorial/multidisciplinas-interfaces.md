# Interfaces que comunicam — planejamento

Registro 01/12/2026 (data local do projeto). Décima segunda iniciativa da carteira principal. Complemento editorial, não catálogo distribuído. Décima primeira auditoria incorporada (PR 73, catálogo 46789898671 e Java 46789898745). Unidades A–F incorporadas; auditoria editorial publicada, CI da consolidação pendente.

## Questão condutora

Como transformar dados, decisões e operações em uma interface que permita compreender o que está acontecendo, escolher ações, corrigir erros e navegar com autonomia, inclusive sem depender exclusivamente de cor, mouse, áudio ou tamanho fixo de tela? O foco é comunicação e interação, não decoração nem repetição da implementação de eventos.

## Bases e progressão

Bases da carteira: 304,305,306,308,310,401,403,502,503,504. Títulos e capítulos pertinentes consultados nos módulos consolidados. Apostilas originais não reabertas. Antes de escrever cada unidade, recuperar integralmente os capítulos pertinentes. Acessibilidade de interfaces, critérios de contraste, inspeção por teclado, associação semântica de rótulos e avaliação de tarefas são aprofundamentos autorais, não procedimentos necessariamente presentes nas apostilas.

| Unidade | Bases diretas | Dependências internas | Etapa |
|---|---|---|---|
| A. Hierarquia visual e leitura | 401,403,502,503 | nenhuma | 4 |
| B. Componentes que expressam intenção | 304,305,306 | A | 5 |
| C. Navegação, foco e escala | 401,403,304,305,502,504 | A,B | 6 |
| D. Feedback, erros e escolhas | 305,306,308 | B | 6 |
| E. Cor, contraste e comunicação acessível | 310,403,503,504 | A,C,D | 7 |
| F. Projeto integrador I01 | 304,305,306,308,310,401,403,502,503,504 | A–E | 7 |

Posições conferidas em percurso-guiado.md: 401=2 (etapa 1), 502=13 (2), 403=21 (3), 503=28 (4), 304=29,305=30,306=31 (5), 308=36,504=38 (6), 310=42 (7). Entrega escrita suficiente em todas as unidades. A não exige Java; nenhuma unidade depende da conclusão de outra Multidisciplina. Windows e Word são referências acadêmicas contextualizadas; Linux/KDE e práticas externas são complementos opcionais.

## Fronteiras

Do bit à imagem trata a representação da cor; aqui interessa legibilidade. Da decisão ao evento trata transições e testes de comportamento; aqui interessa o que a interface comunica sobre essas transições. Do dado ao documento trata rastreabilidade e transformação de dados; aqui interessa estrutura de leitura. Diagnóstico sem adivinhação trata hipóteses sobre falhas; aqui interessa identificar barreiras de interação. Não reensinar RGB binário, EDT avançada, persistência, SQL, gestão de dependências ou todo o modelo de eventos. Não pressupor comportamento equivalente entre Swing convencional e futuro runtime interno.

## Contrato I01 — painel fictício de solicitação de materiais didáticos

Cenário autoral de uma solicitação por sessão, sem inventário, empréstimos, reservas, dinheiro, dados pessoais, arquivo ou banco. Campos: material (seleção entre Cabo, Adaptador e Etiqueta, sem seleção inicial); quantidade (texto de entrada, inteiro decimal ASCII de 1 a 9, exatamente um dígito, sem espaços ou sinais); finalidade (Estudo ou Demonstração, escolha exclusiva, inicialmente nenhuma); opção independente Receber resumo visual (desmarcada inicialmente; controla a apresentação, não a validade). Rótulos explícitos, indicação textual de obrigatoriedade e instrução de formato. Não depender de placeholder como único rótulo.

Ações: Conferir solicitação, Confirmar, Limpar. Conferir valida todos os campos e produz resumo candidato apenas se válidos; não confirma nem persiste. Qualquer edição posterior invalida o resumo candidato e desabilita ou impede confirmação até nova conferência, inclusive alterar a opção de apresentação. Confirmar exige candidato atual válido, decisão explícita positiva e nenhuma mudança desde a conferência. Negar, cancelar ou fechar diálogo preserva entradas e candidato. Confirmação bem-sucedida produz registro exclusivamente em memória de uma solicitação; apresentar texto "Solicitação confirmada nesta sessão; não gravada em arquivo". Impedir confirmação duplicada: após sucesso, campos e ações de edição/conferência ficam indisponíveis até Limpar autorizado; registro da sessão permanece até esse reinício. Limpar solicita autorização quando houver dados, candidato ou registro; apenas resposta positiva reinicia todos os estados e opção de resumo. A decisão negativa ou fechamento não altera estado. Sem envio remoto, estoque, persistência ou efeitos de negócio externos.

Erros: mensagens específicas em texto associadas aos campos, resumo de erros quando útil, indicação não exclusivamente cromática, preservação de entradas, foco solicitado no primeiro inválido segundo ordem declarada (material, quantidade, finalidade); não prometer foco obtido sem teste. Quando resumo visual estiver marcado, a informação adicional pode usar agrupamento gráfico; caso contrário, o resumo textual continua suficiente e disponível. Confirmar e Limpar têm nomes e consequências distintas. Navegação lógica por teclado, foco visível, controles nativos quando viável, nomes acessíveis e associação rótulo-campo; não remover indicação de foco. Layout flexível sem posicionamento absoluto obrigatório, testar ampliação e janela pequena sem confundir escala do SO, zoom e resolução.

## Unidades e critérios

### A. Hierarquia visual e leitura
Recuperar navegação Windows, personalização/escala, tipografia, parágrafo, estilos, listas e tabelas. Ensinar relação entre finalidade, ordem de leitura, proximidade, agrupamento, alinhamento, títulos estruturais e consistência. Comparar formulário e documento; exemplos resolvidos antes de cobrar. Usar esboços textuais, sem exigir estética específica, cores ou código. Introduzir tarefa e informação prioritária.

### B. Componentes que expressam intenção
Recuperar JFrame, JPanel, JLabel, JTextField, JButton, layouts, propriedades, eventos e diálogos. Distinguir nome interno, rótulo visível, nome acessível, valor e ação; ensinar escolha de controle segundo semântica (exclusiva, independente, ação, informação), agrupamento e rótulo persistente. Se antecipar radio/checkbox antes de 308, explicar funções explicitamente. Distinguir desabilitado e somente leitura; evitar controles sem finalidade. Fragmentos identificados, sem alterar initComponents protegido ou exigir NetBeans.

### C. Navegação, foco e escala
Recuperar 401,403,304,305,502,504. Diferenciar ordem visual, ordem de foco, foco atual, seleção e ativação; Tab/Shift+Tab como convenções dependentes do componente; atalhos e mnemônicos contextualizados, sem transportar atalhos de Word ao sistema. Ensinar associação JLabel.setLabelFor e mnemônicos como complemento Swing, sem promessa de funcionamento no runtime. Layout e tamanhos preferidos, janela pequena, escala/zoom/resolução, evitar corte e dependência de mouse. Texto alternativo e ordem de leitura em documentos. Verificação escrita ou prática autorizada; acessibilidade não se reduz à inspeção visual ou a um verificador.

### D. Feedback, erros e escolhas
Recuperar 305,306,308: eventos, JOptionPane, retornos, validação, limpar e mensagem Salvar sem persistência. Ensinar feedback de estado versus alerta, ação confirmável, erro corrigível, mensagem específica, preservação de dados, cancelamento e recuperação. Não abrir diálogos repetitivos para todo erro; não depender apenas de som/ícone/cor. I01 exige conferência explícita e candidato atual; evitar falso sucesso ou confirmação duplicada. Testes escritos de estados e textos; não reimplementar toda trilha E01.

### E. Cor, contraste e comunicação acessível
Recuperar 310 (pares foreground/background, transições, opacidade), 403 (escala e aparência), 503/504 (estrutura e acessibilidade). Ensinar contraste de luminância para cores sRGB opacas, não usar média simples RGB. Antes da redação, conferir fonte oficial vigente para a fórmula e critérios de referência WCAG, registrar versão e links; distinguir critérios de referência da web de certificação Swing/documento. Ensinar cálculo e interpretação antes dos exercícios, incluindo limiares sem arredondar para aprovação, texto normal versus grande, estados de foco e limites de cores efetivamente renderizadas. Não afirmar conformidade geral por razão isolada. Informação redundante por texto/forma, nomes acessíveis e inspeção por teclado. Java puro opcional para cálculo e testes, registrado no CI se completo; GUI nunca executada no CI headless.

### F. Projeto integrador I01
Quatro entregas: (1) tarefa, hierarquia e esboço; (2) mapa de controles, rótulos, ordem de foco, layout e adaptação; (3) tabela de estados, validação, mensagens e decisões; (4) auditoria de contraste e acessibilidade, testes e revisão do desenho. Escrita suficiente; implementação Swing opcional, sem persistência. Casos mínimos: campos iniciais, quantidade 0/1/9/10, vazio/espaço/sinal, nenhuma finalidade, escolha exclusiva, opção independente, edição após conferir, confirmar sem candidato, negar/cancelar/fechar, confirmar uma vez, limpar autorizado/negado, foco solicitado, percurso de teclado, escala/janela pequena, leitura sem cor, contraste em pares e transições. Distinguir critérios previstos e observados; avaliação de acessibilidade real exige ambiente e usuários/tecnologias assistivas apropriados.

## Validação e publicação

Meta de oito capítulos por unidade, objetivos, recuperação, explicações e exemplos resolvidos, atividades com pistas e soluções, síntese e registro editorial. Não inflar artificialmente atividades. F com quatro entregas e critérios claros, sem tornar todas as atividades obrigatórias para avançar. Consultar fontes acadêmicas recuperáveis e identificar aprofundamentos; não inventar resultados ou equivalências entre ferramentas. Registrar exemplos Java completos no validador no mesmo PR; compilar alvo Java 8, executar somente entradas headless revisadas e registrar oráculos, hashes e limites. Catálogo e Java devem passar no head final antes de merge.

Manifestos, runtime, banco transversal e carteira ampliada preservados. Revisão de compatibilidade Java/Swing condicionada à estabilização da Pythoteca 2 permanece obrigatória antes do encerramento da integração; não modificar runtime agora. Exercícios práticos acadêmicos ainda pendentes não são substituídos por esta trilha. Próxima produção A, após CI duplo do planejamento.

CI do planejamento aprovado (46790309820 e 46790309833), PR 74 incorporado. [Unidade A](multidisciplinas-interfaces-A.md): oito capítulos, 18 atividades com pistas e soluções, laboratório escrito I01 e oito critérios de aceitação previstos. Sem Java novo, teste com usuários ou certificação de acessibilidade. Contrato I01 e pendências preservados. CI duplo pendente; próxima produção B após aprovação e incorporação.

CI da unidade A aprovado (46790820527 e 46790820450), PR 75 incorporado. [Unidade B](multidisciplinas-interfaces-B.md): oito capítulos, 18 atividades com pistas e soluções, mapa de componentes I01 e oito critérios previstos. Um fragmento Swing explicitamente não executável isoladamente; sem nova classe completa ou ponto de entrada Java. Contrato I01 e revisão futura Java/Swing preservados. CI duplo pendente; próxima produção C após aprovação e incorporação.

CI da unidade B aprovado (46791197886 e 46791197793), PR 76 incorporado. [Unidade C](multidisciplinas-interfaces-C.md): oito capítulos, 18 atividades com pistas e soluções, percurso lógico I01 por estado e 12 critérios previstos de navegação, foco, identificação e adaptação. Um fragmento Swing, não executável isoladamente; sem nova classe completa ou ponto de entrada Java. Contrato I01 e revisão futura Java/Swing preservados. CI duplo pendente; próxima produção D após aprovação e incorporação.

CI da unidade C aprovado (46791704502 e 46791703935), PR 77 incorporado. [Unidade D](multidisciplinas-interfaces-D.md): oito capítulos, 18 atividades com pistas e soluções, modelo E/C/R, política de feedback e 20 cenários previstos. Um fragmento Swing não executável isoladamente; sem nova classe completa ou ponto de entrada Java. Contrato I01 e revisão futura Java/Swing preservados. CI duplo pendente; próxima produção E após aprovação e incorporação, com consulta às referências oficiais de contraste WCAG.

CI da unidade D aprovado (46792632930 e 46792632914), PR 78 incorporado. [Unidade E](multidisciplinas-interfaces-E.md): oito capítulos, 18 atividades com pistas e soluções, 12 cenários previstos, referências W3C WCAG 2.2 registradas (consulta direta comprovada na auditoria) e ContrasteI01 registrado no validador Java (18 verificações agrupadas de referência, 256 tons de cinza e verificação de contagem previstos). Sem certificação ou execução de GUI. Contrato I01 e revisão futura Java/Swing preservados. CI duplo pendente; próxima produção F após aprovação e incorporação.

CI da unidade E aprovado (46793210382 e 46793210561), PR 79 incorporado. ContrasteI01: 18 verificações agrupadas de referência, 256 tons de cinza e saída esperada observados, 22/22 entradas Java aprovadas. [Unidade F](multidisciplinas-interfaces-F.md): oito capítulos, 18 atividades com pistas e soluções, quatro entregas, 32 cenários previstos e rubrica autoral de 100 pontos com equivalência entre entrega escrita e implementação opcional. Pares exemplares de contraste recalculados; sem novo ponto de entrada Java ou teste GUI. Contrato I01 e revisão futura Java/Swing preservados. CI duplo pendente; após aprovação e incorporação, realizar décima segunda auditoria transversal A–F.

CI da unidade F aprovado (46794102520 e 46794102518), PR 80 incorporado. [Décima segunda auditoria](multidisciplinas-interfaces-auditoria.md): 48 capítulos, 108 atividades, quatro entregas, retirada de resumo desatualizado em D/F, versão WCAG 2.2 de 12/12/2024 fixada em E e cálculos rechecados. Java 22/22 entradas, 18 verificações agrupadas e 256 tons de cinza observados. CI duplo da consolidação pendente. Próxima prioridade: Do projeto à entrega reproduzível.
