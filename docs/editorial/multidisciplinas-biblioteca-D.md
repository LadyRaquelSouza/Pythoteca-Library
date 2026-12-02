# Biblioteca de empréstimos — D. Interface, eventos e autorização

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas304,305,306,307,308,309,612; A,C. Etapa 7. Entrega escrita suficiente; Swing externo opcional.

## Objetivos

- Mapear componentes a operações e IDs de domínio.
- Separar entrada, candidato e estado confirmado.
- Autorizar operações com confirmação positiva e revalidação.
- Atualizar consultas e preservar histórico, com critérios de acessibilidade e teste.

## 1. Interface como mediadora, não como dona das regras

A unidade C apresenta BibliotecaB01, cujo serviço sequencial mantém histórico em memória e oferece conferirRetirada, retirar, conferirDevolucao, devolver, disponivel, historico, resumo e estado. A aula 304 apresenta JFrame, componentes, propriedades e layouts; 305 apresenta eventos e EDT; 306 apresenta confirmações; 307 trata entradas; 308 integra cadastro e testes; 309 distingue modelo e seleção de combo; 612 propõe identificar operações por IDs. A ligação nova é a autorização de uma operação concreta com preservação do contrato B01.

O formulário solicita uma operação, o serviço verifica e modifica o domínio, e a apresentação reflete resultados. Não duplicar R8–R10 em cada botão nem substituir a validação por um botão desabilitado. Conferir pode resultar em OK, mas não registra empréstimo. Confirmar explicitamente autoriza uma tentativa de operação; o serviço ainda deve revalidar. Não chamar a operação mutável ao abrir a janela, selecionar item, conferir ou atualizar apresentação.

A prática escrita com esboços, tabela de eventos e pseudocódigo é suficiente. Swing Java 8 convencional é opcional; não existe JFrame completo nesta unidade. O serviço de C tem visibilidade de pacote, classes internas e cadastro privado; um adaptador no mesmo pacote padrão pode usar métodos acessíveis, mas não acessar arrays privados. A interface proposta usa catálogo de apresentação da fixture fixa, explicitamente derivado de A (IDs e rótulos), e histórico/consultas do serviço. Uma interface genérica futura exigirá API de projeções de cadastro; não supor getters inexistentes nem tornar campos privados públicos para contornar isso.

## 2. Componentes, identificação e esboços

Organizar uma janela com áreas Operação, Conferência, Ações e Estado da sessão. Seleção de operação Retirada/Devolução, sem escolha inicial. Retirada exige ID novo, leitor, exemplar, retirada e prevista. Devolução exige ID de empréstimo existente e data de devolução. Usar um formulário por operação ou painel alternável; campos de operação inativa não participam da conferência. Política desta unidade: trocar operação invalida candidato, limpa campos de ambas as operações após confirmação positiva se houver entrada; negar/cancelar/fechar restaura seleção anterior sem alteração. Sem entrada, trocar diretamente. Não registrar operação pela seleção.

| Identificador sugerido | Componente | Função/estado inicial |
|---|---|---|
| cmbOperacao | JComboBox não editável | Retirada/Devolução, índice -1 |
| txtIdNovo | JTextField | vazio, retirada |
| cmbLeitor | JComboBox de itens com ID | sem seleção |
| cmbExemplar | JComboBox de itens com ID | sem seleção |
| txtRetirada, txtPrevista | JTextField | vazios, formato ISO |
| cmbEmprestimo | JComboBox de itens com ID | sem seleção, devolução |
| txtDevolucao | JTextField | vazio |
| btnConferir | JButton | habilitado quando há operação selecionada e nenhum diálogo em curso |
| btnConfirmar | JButton | desabilitado até candidato válido |
| btnLimpar | JButton | limpar formulário, não histórico |
| txtResumo | JTextArea | habilitada, não editável |
| txtEstado | JTextArea | habilitada, não editável |
| lblFeedback | JLabel ou área textual | instrução inicial |

Esboço escrito (não captura de aplicativo executado):
```text
Biblioteca B01 — sessão em memória
Operação [Retirada v]
ID novo [   ]   Leitor [L3 | Leitor A v]
Exemplar [X1 | P001 | Atlas v]
Retirada [AAAA-MM-DD]   Prevista [AAAA-MM-DD]
[Conferir] [Confirmar] [Limpar]
Resumo da conferência: ...
Estado da sessão: disponíveis ... / ativos ... / atrasados ... / encerrados ...
```
Na devolução, substituir os campos específicos por empréstimo e data de devolução. Os rótulos permanecem visíveis; AAAA-MM-DD é instrução de formato, não texto válido. Evitar apresentar dois Leitor A indistinguíveis: L1/L3 com IDs diferentes. Exemplar X1 e X2 pertencem à mesma edição, mas patrimônio e IDs diferentes. Usar item com ID e rótulo (toString para apresentação ou renderer); índice é posição variável, nunca chave. Não extrair ID cortando rótulo livre. O catálogo fixo pode ser materializado de A com IDs numéricos; lista de empréstimos ativos é derivada de historico(). O combo de exemplares pode mostrar todos com situação/disponibilidade textual, não esconder validação de domínio. Sem seleção, apresentar erro antes de tentar extrair ID; null não é ID zero. Não prometer que dados descritivos do catálogo são fornecidos pela API C.

## 3. Entrada, candidato e estado confirmado

Distinguir E (entradas atuais do formulário), C (candidato imutável conferido, incluindo operação, cópia dos argumentos e identidade própria) e S (estado real do serviço). C não é empréstimo gravado nem reserva. A entrada pode ser inválida, o candidato pode estar ausente, o serviço mantém histórico independente. Conferir lê os campos atuais, passa os textos canônicos/IDs à operação de conferência de C, sem trim ou conversão tolerante; se OK, cria candidato novo, exibe resumo e habilita Confirmar. Se falhar, invalida candidato, exibe primeiro motivo conforme ordem de C, preserva campos. Solicitar foco no campo pertinente quando identificável, sem garantia de sucesso.

Qualquer edição dos campos pertinentes, alteração de seleção ou troca de operação efetivada invalida candidato, mesmo se o valor original for restaurado depois. A política escolhida remove resumo antigo (ou exibe instrução de reconferência, sem apresentar o candidato como atual). Mudança programática de modelo/seleção pode disparar eventos; tratar explicitamente. Ações de atualização interna devem terminar com candidato ausente quando a atualização decorre de operação confirmada ou limpeza. Não permitir que uma atualização intermediária crie novo candidato automaticamente.

Ao confirmar, capturar referência ao candidato e fotografia de S por estado() (oráculo completo do estado variável nesta fixture fixa, não serialização geral). Comparar candidato atual por identidade e entradas capturadas; se estado mudar ou candidato for invalidado enquanto diálogo está aberto, não efetivar. Revalidar através do serviço imediatamente antes da mutação. O serviço da unidade C não recebe token de autorização e pode ser invocado por outros consumidores: esta é uma política de interface, não controle de acesso/autenticação. Assumir único agente sequencial e alterações pelo controlador; não usar fotografia como garantia concorrente. Manter bloqueio de reentrada durante diálogo; ao final, restaurar habilitação calculada a partir do estado atual, não simplesmente habilitar todos os botões.

## 4. Eventos, diálogos e transições

JFrame inicializa componentes, listeners e estado visual. Na prática com NetBeans 8.2, preservar .java/.form e inserir lógica nos eventos permitidos; não editar initComponents protegido. SwingUtilities.invokeLater agenda criação/apresentação na EDT; eventos ainda executam sequencialmente, mas diálogos modais podem processar eventos no laço interno. Não presumir que desabilitar um botão elimina toda invocação ou que o estado permanece idêntico durante diálogo. Não usar Thread.sleep. O serviço em memória é pequeno; persistência/tarefas longas estão fora do núcleo.

| Evento | Condição | Efeito |
|---|---|---|
| Editar campo/seleção | operação ativa | invalidar candidato; preservar entradas atuais; pedir reconferência |
| Conferir | operação selecionada, sem diálogo | chamar conferência; nunca mutar |
| Conferir OK | resultado OK | novo candidato e resumo; habilitar Confirmar |
| Conferir rejeitado | motivo de C | candidato ausente, mensagem e campos preservados |
| Confirmar | candidato atual e sem diálogo | apresentar resumo exato e pedir YES_NO_CANCEL_OPTION |
| Sim | mesmo candidato/entradas/estado; nova validação OK | chamar retirar/devolver; serviço revalida |
| Não/Cancelar/Fechar | resposta diferente de YES_OPTION | nenhuma alteração de domínio; manter candidato se ainda atual |
| Sim obsoleto/rejeitado | candidato, entrada ou estado divergente; ou regra falha | não efetivar; invalidar candidato, explicar e reconferir |
| Operação OK | serviço retorna OK | consumir candidato, atualizar consultas, limpar campos da operação e manter operação selecionada |
| Limpar | campos/candidato existentes | pedir confirmação; Sim restaura formulário, outras respostas preservam |
| Limpar sem dados | sem entrada/candidato | restaurar estado inicial sem diálogo, sem tocar histórico |

Após sucesso, exibir "Operação registrada nesta sessão; não persistida em arquivo ou banco". Não usar "salvo" como prova de persistência. A limpeza manual restaura operação não selecionada e campos vazios; após sucesso, manter operação selecionada é decisão de usabilidade, mas limpar seus campos e invalidar candidato. Limpar nunca cria novo Servico nem apaga empréstimos. Atualizar estado/histórico mesmo quando o formulário fica vazio. Negar/cancelar/fechar não modifica entradas ou estado; se evento programático invalidou candidato no diálogo, não ressuscitá-lo. Se diálogo de limpeza/troca ficou obsoleto por edição programática, cancelar a ação e pedir nova autorização; não descartar novos dados com autorização antiga.

Fragmento ilustrativo Java 8, não classe executável isoladamente; pressupõe JFrame, candidato imutável, serviço de C e métodos auxiliares a projetar conforme pseudocódigo:
```java
int resposta = JOptionPane.showConfirmDialog(this,
        resumoDoCandidato, "Confirmar operação",
        JOptionPane.YES_NO_CANCEL_OPTION, JOptionPane.QUESTION_MESSAGE);
if (resposta != JOptionPane.YES_OPTION) {
    informarNaoConfirmada();
    return;
}
efetivarSeAindaAtual(candidatoCapturado);
```
Os nomes auxiliares não existem em BibliotecaB01 e não são implementação pronta; cabe ao controlador cumprir as verificações e finally. O import javax.swing.JOptionPane fica antes da classe. Usar constantes simbólicas; CLOSED_OPTION não autoriza. Se o GUI Builder já registra listener, não registrar outro equivalente.

## 5. Algoritmo do controlador e retorno ao domínio

Pseudocódigo de referência suficiente (não Java executável):
```text
conferir:
  se dialogoEmCurso ou operacao ausente: retornar
  invalidar candidato e resumo anterior
  capturar entradas pertinentes
  se selecao obrigatoria ausente: informar campo; retornar
  resultado = servico.conferir... (argumentos capturados)
  se resultado != OK: informar motivo; retornar
  candidato = nova identidade + operacao + argumentos imutaveis + estado()
  mostrar resumo exato; recalcular habilitacao

confirmar:
  se dialogoEmCurso ou candidato ausente: retornar
  capturado = candidato
  se entradas atuais != capturado.argumentos ou estado() != capturado.estado:
    invalidar; informar reconferencia; retornar
  dialogoEmCurso = verdadeiro; recalcular habilitacao
  tentar:
    resposta = dialogo com resumo de capturado
    se resposta != SIM:
      se candidato ainda valido para entradas e estado: preservar
      senao invalidar
      informar nao confirmada; retornar
    se candidato nao e a mesma identidade ou entradas/estado divergiram:
      invalidar; informar obsoleto; retornar
    resultado = servico.conferir... (capturado.argumentos)
    se resultado != OK: invalidar; informar motivo; retornar
    invalidar candidato antes da chamada mutavel
    resultado = servico.retirar/devolver (capturado.argumentos)
    se resultado != OK: informar motivo; preservar entradas; retornar
    atualizar consultas do servico; limpar campos da operacao
    informar sucesso em memoria
  finalmente:
    dialogoEmCurso = falso; recalcular habilitacao
```
Comparar texto por conteúdo, IDs pelos valores, candidato por identidade de instância ou token exclusivo. Capturar Strings (imutáveis) e IDs; não guardar referência ao componente como argumento da operação. Recalcular habilitação: Confirmar apenas com candidato atual, sem diálogo; Conferir apenas operação selecionada, sem diálogo; Limpar/troca bloqueadas enquanto diálogo em curso. Listeners de edição invalidam mesmo em mudanças programáticas; uma guarda de atualização pode evitar reações transitórias, desde que invalidação final explícita e restauração em finally. Não ignorar alterações genuínas durante o diálogo. Em erro inesperado de infraestrutura não anunciar sucesso; a política normal de rejeição de C não é garantia de recuperação de qualquer exceção.

Serviço C devolve enum Resultado: FORMATO, ID_USADO, LEITOR_AUSENTE, EXEMPLAR_AUSENTE, EMPRESTIMO_AUSENTE, LEITOR_INATIVO, EXEMPLAR_BAIXADO, EXEMPLAR_OCUPADO, JA_DEVOLVIDO, ORDEM_DATAS, CRONOLOGIA, OK. Exibir texto humano correspondente, sem tentar inferir sucesso pela ausência de exceção. FORMATO agrupa campos; controlador pode verificar presença/forma para indicar campo, mas não substituir ordem de decisão do serviço nem ocultar regra rejeitada. Referência para resumo inicial 2026-06-10; se usuário efetivar evento posterior, elevar referência para max(referência anterior, ultimoEvento()) e indicar explicitamente a nova data antes de consultar resumo, mantendo P04. Não usar relógio real nem deixar consulta falhar por referência anterior ao novo evento. Atrasados são subconjunto de ativos; disponibilidade por exemplar. Na unidade E detalharemos consultas e relatório.

## 6. Laboratório escrito: rastros, acessibilidade e testes

Usar S0 de A e serviço de C. Esboçar duas operações, mapear campos/IDs, tabela de estados e pseudocódigo. Mostrar foco lógico: operação, campos pertinentes na ordem de leitura, Conferir, Confirmar quando habilitado, Limpar, resumo/estado acessíveis para leitura. Rótulos persistentes, nomes acessíveis e mensagem textual; não usar apenas cor, ícone ou posição. Campo de resultado enabled=true/editable=false permite leitura/cópia quando suportado. Não garantir ordem de Tab específica de todo Look and Feel; testar externamente se houver ambiente. Solicitação de foco é pedido, não certeza. Usar layout adaptável, preservar textos e não fixar tamanhos que cortem rótulos. O núcleo não exige interface gráfica executável.

| ID | Cenário previsto | Critério |
|---|---|---|
| D-T01 | inicial | operação/seleções ausentes; candidato ausente; S0 visível |
| D-T02 | L1/L3 com mesmo nome | rótulos distintos por ID; ID correto passado |
| D-T03 | reorganizar itens do combo | seleção por item/ID, não índice |
| D-T04 | ausência de seleção | erro textual, nenhum acesso a null ou mutação |
| D-T05 | conferir E3 L3/X1 válido | candidato OK; histórico S0 |
| D-T06 | editar campo após OK | candidato invalidado |
| D-T07 | restaurar valor original | continua sem candidato; reconferir |
| D-T08 | conferir retirada X2 ocupado | motivo de C, entradas mantidas, S0 |
| D-T09 | confirmar sem candidato | não chamar mutação |
| D-T10 | resposta Não | S0, entradas e candidato atual preservados |
| D-T11 | resposta Cancelar | idem |
| D-T12 | fechar diálogo | idem |
| D-T13 | Sim com candidato atual E3 | S1, candidato consumido, consultas atualizadas |
| D-T14 | segundo acionamento da confirmação | sem candidato; S1 preservado |
| D-T15 | candidato invalidado durante diálogo | Sim não efetiva; estado preservado |
| D-T16 | estado do serviço mudou durante diálogo | Sim não efetiva candidato antigo |
| D-T17 | reentrada durante diálogo | controlador não abre novo fluxo de mutação |
| D-T18 | devolver E1 com Sim após S1 | histórico preservado, S3 e disponibilidade X2 |
| D-T19 | Limpar com Não/Cancelar/Fechar | dados e candidato atual preservados |
| D-T20 | Limpar com Sim | formulário inicial, histórico inalterado |
| D-T21 | troca de operação com campos, negar/fechar | operação anterior e entradas preservadas |
| D-T22 | troca autorizada | campos zerados, candidato ausente, domínio intacto |
| D-T23 | atualização programática de combos | sem criação automática de candidato |
| D-T24 | evento válido posterior à referência | referência de consulta ajustada e exibida |
| D-T25 | diálogo de limpeza obsoleto por edição | não descartar nova entrada |
| D-T26 | navegação e erro sem cor | rótulos/feedback textual e foco lógico |

Casos independentes restauram fixture e formulário; D-T18 parte de S1 (S2 rejeitada não altera estado). Cenários de alteração durante diálogo são análises de controlador, não testes de concorrência real. Os 26 cenários são previstos; nenhum JFrame foi executado. Evidência recuperada do [CI C 46884686376](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46884686376), job 143472601943: 51 verificações B01 aprovadas, 24/24 entradas Java, R01 42/42; OpenJDK 21.0.13.1, alvo 8; fonte BibliotecaB01 SHA-256 43303c73463a7b56992439bee33d0c967aca0511b8ac8a600215c812b8f284b7. Isso verifica o serviço headless, não os diálogos, listeners ou runtime Swing.

Oito critérios: componentes e IDs coerentes; esboços das duas operações; candidato separado do estado; edição invalida; confirmação positiva e revalidação; rejeição/limpeza preservam histórico; consulta/feedback acessível; matriz e evidências delimitadas.

## 7. Atividades de aplicação

### D1. Identidade
L1 e L3 têm o mesmo nome. Qual valor enviar ao serviço?
Pista: ID do item.
Solução: O ID do leitor selecionado, não nome ou índice.

### D2. Combo
Índice -1 significa leitor ID -1?
Pista: Ausência.
Solução: Não; significa ausência de seleção.

### D3. Conferir
Resultado OK da conferência já registra evento?
Pista: Método sem mutação.
Solução: Não; cria apenas candidato na interface.

### D4. Edição
Alterar e restaurar data anterior revalida candidato?
Pista: Identidade do candidato.
Solução: Não; reconferir.

### D5. Confirmação
Fechar JOptionPane autoriza operação?
Pista: Constante simbólica.
Solução: Não; somente YES_OPTION.

### D6. Cancelamento
Cancelar com candidato ainda atual deve limpar campos?
Pista: Preservação.
Solução: Não.

### D7. Obsolescência
Sim após mudança de estado confirma candidato antigo?
Pista: Fotografia e revalidação.
Solução: Não; invalidar e reconferir.

### D8. Reentrada
Botão desabilitado elimina necessidade de guarda?
Pista: Eventos.
Solução: Não; controlador deve verificar diálogo/candidato.

### D9. Serviço
Por que retirar chama conferência novamente?
Pista: Pré-condições atuais.
Solução: Para não usar decisão anterior como garantia.

### D10. Duplicação
Após sucesso, segundo Confirmar pode registrar novo evento?
Pista: Consumo do candidato.
Solução: Não; candidato ausente.

### D11. Limpar
Criar novo Servico ao limpar formulário é correto?
Pista: Domínio separado.
Solução: Não; apagaria histórico da sessão.

### D12. Troca
Negar troca de operação com campos preenchidos faz o quê?
Pista: Política D.
Solução: Restaura seleção anterior e preserva entradas.

### D13. Consulta
Novo evento posterior à referência exige qual ajuste?
Pista: P04.
Solução: Elevar referência ao menos ao último evento e exibi-la.

### D14. Feedback
Mensagem verde sem texto é suficiente para rejeição?
Pista: Acessibilidade.
Solução: Não; usar motivo textual.

### D15. Resultado
Campo de resumo deve ser desabilitado para impedir edição?
Pista: Editable versus enabled.
Solução: Não; manter habilitado e não editável.

### D16. Listeners
Mudança por código pode disparar evento de seleção?
Pista: Aula 309.
Solução: Sim; tratar atualização e invalidar candidato.

### D17. Persistência
Mensagem de operação registrada prova arquivo gravado?
Pista: P08.
Solução: Não; memória da sessão apenas.

### D18. Evidência
51 verificações headless aprovadas provam funcionamento de JFrame?
Pista: Escopo do CI.
Solução: Não; serviço testado, interface ainda especificada.

## 8. Síntese e continuidade

A interface é um adaptador entre intenção e operação. Seleção e edição não são mutação; conferência não é autorização definitiva; confirmação positiva é necessária, mas não suficiente sem candidato atual e revalidação. Estado visual deve refletir o serviço após sucesso e rejeição. Limpar formulário não apaga domínio. Identidade vem de IDs, não nomes, rótulos ou posições.

Em E, desenvolveremos as consultas e relatórios que transformam a fixture e seu histórico em informação verificável, preservando estados derivados e data de referência. A escrita basta; Swing externo é opcional, Java 8 curricular preservado. A revisão futura Java/Swing na Pythoteca 2 e teste em JVM 8 real continuam pendentes.

## Registro editorial

Reconsultados capítulos pertinentes de [304](../../modules/aula304.json), [305](../../modules/aula305.json), [306](../../modules/aula306.json), [307](../../modules/aula307.json), [308](../../modules/aula308.json), [309](../../modules/aula309.json) e [612](../../modules/aula612.json). Apostilas originais não reabertas. Esboços, política de candidato/troca/limpeza, pseudocódigo, fragmento Swing e 26 cenários previstos são complementos autorais. API C conferida; catálogo de apresentação fixo explicitamente derivado de A, não getters inexistentes. Evidência CI C recuperada; nenhum novo fonte Java completo, execução GUI, JVM 8 real, persistência, SQL ou concorrência. Java 8 curricular, contrato B01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
