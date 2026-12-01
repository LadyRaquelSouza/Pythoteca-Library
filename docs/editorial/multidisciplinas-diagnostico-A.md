# Diagnóstico sem adivinhação — A. Do sintoma à hipótese testável

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas101 (sistema computacional, integração e diagnóstico) e 401 (sistema operacional, interface e aplicativos).
**Áreas:** Arquitetura de Computadores e Sistemas Operacionais. Nenhuma Multidisciplina anterior é necessária. Atividades resolvíveis por escrito.

## Problema condutor

Uma pessoa relata que seu computador está lento e pede a troca de uma peça. Antes de recomendar compra ou alterar configurações, precisamos descobrir qual tarefa apresenta dificuldade, em quais condições e que evidências permitiriam distinguir causas possíveis.

## Objetivos

- Separar relato, sintoma observável, hipótese, evidência e conclusão.
- Delimitar o escopo de uma falha entre tarefa, aplicativo, interface e sistema.
- Construir uma linha de base e escolher comparações controladas.
- Formular testes com previsões diferentes sob hipóteses concorrentes.
- Interpretar resultados inconclusivos sem transformar ausência de medição em ausência de problema.
- Registrar intervenções, riscos, retestes e limites da conclusão.

## 1. O problema pertence a um sistema

A aula101 distingue computador de sistema computacional: hardware, software, dados e usuários cooperam. A mesma dificuldade aparente pode surgir em camadas diferentes. Um documento que não abre pode estar inválido, o aplicativo pode estar com dificuldade, ou algum recurso do sistema pode estar indisponível. Não atribuir automaticamente a falha ao equipamento.

A aula401 distingue sistema operacional, interface gráfica e aplicativos. A área de trabalho é parte da interface, não todo o sistema. Uma janela que não responde não demonstra por si só que o sistema inteiro parou; uma janela responsiva também não garante que todos os recursos funcionem.

O diagnóstico desta trilha investiga relações entre funções e recursos. Não exige eletrônica, programação, detalhes de escalonamento ou memória virtual. Em B retomaremos os recursos com as bases de Arquitetura necessárias.

## 2. Transformar o relato em observação

| Categoria | Exemplo | Papel |
|---|---|---|
| Relato | Meu computador está lento | Informação inicial fornecida pelo usuário |
| Sintoma delimitado | O documento de treino demora cerca de 40 s para abrir | Comportamento associado a uma tarefa |
| Contexto | O atraso ocorre no editor X | Condições em que se observou o sintoma |
| Hipótese | O problema está associado ao documento específico | Explicação provisória testável |
| Evidência | Outro documento de treino semelhante abre em 8 s no mesmo editor | Resultado que ajuda a avaliar hipóteses |
| Conclusão provisória | A hipótese de problema específico do documento ganha apoio | Interpretação limitada pelas evidências |

Exemplos fictícios, não medições reais. Relato não é necessariamente falso; é informação que precisa de delimitação. Uma observação pode ser fornecida por outra pessoa, desde que sua origem seja registrada. Uma hipótese não deve ser escrita como se fosse fato estabelecido.

Perguntas úteis: qual ação foi realizada, qual resultado era esperado, o que aconteceu, quando começou, com que frequência, em quais aplicativos ou arquivos, o que mudou, que mensagens foram exibidas? Não exigir que o usuário conheça a causa. Registrar texto exato da mensagem quando disponível, sem inventar códigos ou divulgar dados pessoais.

## 3. Triagem: antes de testar

A aula101 alerta para intervenções destrutivas e risco elétrico. A primeira decisão não é escolher ferramenta, mas verificar se investigar naquele momento é seguro.

| Situação | Decisão inicial |
|---|---|
| Documento de treino demora, sem sinais de risco | Observar condições e escolher teste de baixo impacto |
| Há trabalho não salvo | Preservar o trabalho antes de ações que possam encerrá-lo |
| Cheiro de queimado, fumaça ou bateria deformada | Interromper uso e buscar avaliação qualificada; não reproduzir o sintoma |
| Unidade com indícios de falha e dados importantes inacessíveis | Evitar escritas e testes agressivos; buscar orientação de preservação/recuperação |
| Equipamento de terceiros sem autorização | Não alterar configuração nem acessar conteúdo privado |

Não abrir fonte de alimentação, medir tensões, tocar componentes internos energizados, provocar aquecimento, formatar discos ou remover drivers para investigar. Reiniciar não é observação neutra: pode perder alterações não salvas e apagar parte das evidências temporárias. Desconectar armazenamento exige considerar gravações e remoção segura. Não insistir em reprodução de sintoma perigoso.

A regra de baixo impacto vale mesmo para uma ação aparentemente reversível. Alterações podem ter efeitos colaterais; se não há autorização, possibilidade de preservar trabalho ou compreensão suficiente, preferir observação e escalonamento.

## 4. Delimitar escopo e criar linha de base

Considere um caso introdutório independente dos chamados C01–C04. Estação fictícia E01, editor X e dois documentos de treino locais, P e Q, sem informações pessoais. Ambos têm tamanho e estrutura semelhantes segundo descrição do cenário, mas conteúdo diferente. O editor X permanece aberto; outras tarefas estão responsivas. P demora cerca de 40 s para apresentar conteúdo utilizável. Não conhecemos a causa.

Linha de base é uma referência explícita para comparação, não necessariamente um estado perfeito nem um valor universal. Definir início da medição (solicitação de abertura) e fim (documento utilizável), ambiente, tarefa, condições e número de tentativas. Não comparar tempo de abertura de um arquivo local com download de outro arquivo e chamar a diferença de prova sobre CPU.

A aula401 recupera Alt+Tab para alternar janelas no Windows. Se houver acesso autorizado e nenhum risco, observar se outra janela responde pode ajudar a delimitar escopo; não é teste de integridade de todos os componentes. Minimizar não encerra necessariamente aplicativo, bloquear sessão não desliga computador, fechar janela pode solicitar salvamento. No KDE Plasma existem funções análogas; atalhos podem variar conforme configuração. Não exigir reproduzir no Linux nem instalar Windows.

Hipóteses iniciais para o caso fictício:
- H1: atraso associado especificamente ao documento P.
- H2: atraso associado ao editor X independentemente do documento de treino.
- H3: atraso abrangente nas tarefas locais comparáveis, não restrito a X.

São hipóteses de escopo, não diagnósticos físicos completos; podem coexistir. Por exemplo, P pode exigir mais trabalho de um editor em um sistema com recursos limitados. Não antecipar compra de memória ou SSD.

## 5. Escolher um teste discriminante

Teste discriminante é aquele cujos resultados previstos diferem entre hipóteses. Não é necessário encontrar um único teste que separe todas as causas. Antes de observar, escrever o que esperaríamos caso cada hipótese simplificada fosse predominante.

| Teste de treino, se seguro | H1 predominante | H2 predominante | H3 predominante |
|---|---|---|---|
| Abrir Q no mesmo editor X | Próximo da referência | Também lento | Também pode ser lento |
| Abrir P em outro editor compatível Y, já disponível, somente leitura | Pode continuar lento ou variar por interpretação | Pode ficar próximo da referência | Também pode ser lento |
| Observar outra tarefa local comparável já disponível | Próxima da referência | Próxima da referência | Também pode apresentar atraso |

Não instalar editor para cumprir atividade. A segunda comparação depende da compatibilidade e da interpretação de conteúdo pelos editores; sua diferença não prova defeito do aplicativo. Se Y não existe ou não abre o mesmo formato adequadamente, registrar teste indisponível. Nenhum teste exige escrever no original.

**Evidência fornecida após o planejamento** (fictícia): três rodadas intercaladas de abertura em condição semelhante, sem alterações deliberadas na configuração, com documentos locais de treino e editor X já aberto.

| Tentativa | P (s) | Q (s) |
|---|---:|---:|
| 1 | 40 | 8 |
| 2 | 42 | 9 |
| 3 | 38 | 8 |

Mediana P = 40 s (ordenar 38,40,42); mediana Q = 8 s (8,8,9). P leva cinco vezes a duração mediana de Q nesta amostra. Isso é uma comparação descritiva, não uma medida universal de desempenho. O fato de Q abrir em cerca de 8 s não prova que seja rápido para toda finalidade; serve como referência contextual. A intercalagem reduz parte da influência da ordem, mas não garante cache, carga de fundo ou estado interno idênticos.

A evidência favorece associação do atraso a P em X e enfraquece a versão de H2/H3 segundo a qual todas as tarefas comparáveis seriam igualmente lentas. Não prova corrupção de P, defeito de RAM, nem causa exclusiva. Y não foi testado; não inferir seu resultado. Outra tarefa foi relatada responsiva, mas não medida com o mesmo protocolo.

## 6. Interpretação, intervenção e registro

Resultado de teste pode apoiar, enfraquecer ou deixar hipóteses abertas. Uma previsão que não se realiza enfraquece a hipótese na forma testada, sob as condições declaradas; não elimina automaticamente todas as variantes possíveis. Se dois cenários preveem o mesmo resultado, esse resultado sozinho não os distingue. Um teste inconclusivo não é inútil: registra limite e indica qual comparação adicional seria necessária. Evitar mudar várias configurações simultaneamente, pois uma melhora posterior não permite atribuir efeito a uma delas isoladamente.

Distinguir estados de informação:
- Não medido: não obtivemos valor, por exemplo utilização de CPU.
- Não observado: durante a janela observada não percebemos determinado comportamento; isso não garante ausência fora dela.
- Não aplicável: procedimento não pertence ao cenário, por exemplo teste de microfone em uma investigação exclusivamente documental.
- Ausência constatada: em condições e escopo definidos, uma inspeção apropriada verifica que algo não está presente, por exemplo nenhuma mensagem exibida na janela durante uma tentativa observada.

Ficha padrão preenchida para o exemplo, sem simular intervenção real:

| Campo | Registro |
|---|---|
| Chamado | A00, exemplo independente |
| Tarefa/sintoma | Abrir P no editor X; atraso até conteúdo utilizável |
| Escopo | P em X; outras tarefas relatadas responsivas |
| Início/frequência | Início desconhecido; três tentativas fornecidas |
| Ambiente | E01 fictícia, arquivos locais P/Q, X já aberto; versão de sistema/editor desconhecida |
| Mudanças conhecidas | Não informadas; não equivale a nenhuma mudança |
| Risco | Sem sinal de risco informado no exemplo; usar somente documentos de treino |
| Referência | Q: mediana 8 s |
| Hipóteses | H1, H2, H3 da seção 4 |
| Teste e previsão | Comparar P/Q no mesmo editor, conforme seção 5 |
| Evidência | P 40,42,38 s; Q 8,9,8 s, dados fictícios |
| Interpretação | H1 ganha apoio; atraso geral uniforme enfraquecido; causa específica ainda aberta |
| Intervenção/reversão | Nenhuma intervenção efetuada; não aplicável reversão |
| Reteste | Não realizado após correção; não houve correção |
| Conclusão/pendências | Investigar P em contexto compatível, preservar original; sem diagnóstico físico conclusivo |

Se uma intervenção futura for justificada e autorizada, registrar configuração anterior, mudança exata, possibilidade de reversão, resultado esperado e condições de interrupção. Retestar a mesma tarefa em condições comparáveis; comparar com a referência e documentar efeitos secundários. Uma melhora após intervenção sustenta relação com a mudança, mas não demonstra automaticamente mecanismo, causalidade exclusiva ou solução permanente.

## 7. Atividades de aplicação

Nove atividades autorais opcionais, com situações fictícias e independentes, resolvíveis por escrito.

### A1. Relato e hipótese
Classifique “o computador está lento”, “P abriu em 40 s” e “a RAM está com defeito”.
Pista: separar informação inicial, observação e explicação.
Solução: relato; observação delimitada, se medida conforme protocolo; hipótese ainda sem evidência suficiente. Não recomendar troca de RAM.

### A2. Delimitar a janela
Uma janela de editor não responde; outra janela já aberta responde ao uso normal. O sistema inteiro está necessariamente travado?
Pista: interface e sistema não são equivalentes.
Solução: não. A observação enfraquece a hipótese de indisponibilidade total naquele momento, mas não garante que todos os serviços e recursos estejam saudáveis. Preservar trabalho e investigar escopo do editor.

### A3. Comparação controlada
Uma pessoa compara abertura de um arquivo de 2 MB local com download de um arquivo de 200 MB e conclui que a CPU é lenta. O que corrigir no teste?
Pista: tarefas, caminhos e volumes diferem.
Solução: definir mesma tarefa, mesmo arquivo ou arquivos comparáveis, ambiente e condições; observar duração e repetir quando seguro. A comparação original não isola CPU.

### A4. Predições diferentes
Para distinguir atraso específico de P de atraso uniforme em X, escolha entre observar P novamente ou comparar P e Q no mesmo X.
Pista: qual observação tem previsões diferentes?
Solução: comparar P/Q em condições semelhantes. Repetir P ajuda a verificar recorrência, mas sozinho não separa essas hipóteses. Q rápido favorece associação a P; Q também lento mantém outras causas abertas.

### A5. Ler a referência
Em três tentativas, P leva 30,45,33 s; Q leva 9,10,8 s. Calcule medianas e interprete.
Pista: ordenar valores e escolher o central.
Solução: P 33 s, Q 9 s. A diferença apoia atraso relativo de P nas condições descritas, não identifica componente defeituoso. Não tratar três tentativas como garantia estatística.

### A6. Informação ausente
Não há registro de utilização de CPU. A pessoa afirma que a CPU não apresentou carga. Avalie.
Pista: não medir não é medir zero.
Solução: a utilização é desconhecida. Registrar não medido; nenhuma conclusão sobre carga pode ser retirada dessa ausência.

### A7. Parar é uma decisão
Durante relato de lentidão, surge cheiro de queimado próximo ao equipamento. O colega sugere repetir a tarefa para confirmar.
Pista: triagem de risco tem precedência.
Solução: não repetir; interromper uso e buscar avaliação qualificada. Não abrir fonte nem realizar testes internos. A necessidade de evidência não justifica risco.

### A8. Melhora não é causa única
Uma pessoa fecha vários aplicativos e altera duas configurações antes de retestar; a tarefa fica mais rápida. O que podemos afirmar?
Pista: variáveis mudaram juntas.
Solução: houve melhora na condição posterior relatada; não é possível atribuir a uma alteração específica ou comprovar causa única. Registrar mudanças e preservar trabalho. Propor observações controladas somente se seguras; não restaurar condição problemática por obrigação.

### A9. Ficha de transferência
Um aplicativo demora a exibir um documento de treino local. Outro documento semelhante abre normalmente; início desconhecido, não há medições de recursos nem intervenção. Elabore um registro mínimo e próxima decisão.
Pista: incluir observação, hipótese, evidência, limites e risco.
Solução: delimitar tarefa e escopo; hipótese de associação ao documento específico ganha apoio, mas causa não confirmada; registrar início desconhecido e recursos não medidos. Verificar condições de segurança e comparar repetição controlada ou outro contexto compatível já disponível, sem alterar original nem instalar software. Intervenção e reteste pós-correção não realizados.

## 8. Síntese e continuidade

Diagnosticar não é escolher uma causa plausível e tratá-la como fato. É delimitar sintomas, formular explicações concorrentes, prever resultados, observar evidências, reconhecer limites e decidir com segurança. A qualidade da conclusão depende da qualidade da comparação.

B, C e D podem ser estudadas independentemente entre si após esta unidade, conforme aulas-base disponíveis. B aprofundará processamento, memória e espera; C distinguirá arquivos, armazenamento e reconhecimento; D examinará periféricos, imagem e áudio.

## Registro editorial

Reconsultadas integralmente as aulas101 e401 e o plano da trilha. Recuperação acadêmica: funções do sistema computacional, diagnóstico introdutório, interface, janelas e multitarefa. Complemento autoral: A00, categorias de evidência, ficha, previsões concorrentes, medianas, triagem e nove exercícios. Modelo independente JavaScript conferiu medianas, razão descritiva, classificação de resultados e precedência de risco em casos ilustrativos. Nenhuma medição de equipamento, teste de Windows/Garuda ou intervenção real. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
