# Interfaces que comunicam — D. Feedback, erros e escolhas

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas305,306,308; unidade B. Etapa 6. Entrega escrita suficiente; Swing opcional.

## Objetivos

- Comunicar estados, erros e próximos passos sem depender exclusivamente de cor ou diálogos.
- Distinguir conferência, confirmação, cancelamento e reinício no contrato I01.
- Preservar dados diante de decisões negativas e impedir confirmações duplicadas ou desatualizadas.
- Especificar mensagens, precondições, rastros e critérios de teste verificáveis.

## 1. Feedback: tornar o estado compreensível

A aula 305 distingue o evento de sua execução; 306 trabalha mensagens, confirmações e retornos de diálogos; 308 apresenta Exibir Dados, Limpar, Salvar e validação. A integração desses conhecimentos à comunicação do estado I01 é aprofundamento autoral. Recuperamos a seleção de componentes da unidade B; a unidade C oferece aprofundamento de navegação, não pré-requisito obrigatório de D.

Feedback é a informação que permite reconhecer o que aconteceu, o que ainda falta e o que pode ser feito. Uma mensagem de estado persistente no formulário, uma indicação junto ao campo, um alerta e uma pergunta de confirmação têm finalidades distintas. Não transformar toda interação em uma caixa modal que interrompe a tarefa. Alterar um campo pode atualizar o estado sem abrir diálogo; confirmar a exclusão de um registro da sessão pode exigir decisão explícita.

Em I01, preencher não é conferir, conferir não é confirmar, confirmar não é gravar em arquivo. A solicitação é fictícia e permanece exclusivamente em memória durante a sessão. A aula 308 mostra que o botão Salvar da atividade acadêmica apenas anuncia conclusão, sem persistir. Não atribuir à apostila um mecanismo de armazenamento que ela não implementa.

Exemplo: após conferir campos válidos, mostrar "Solicitação conferida. Revise o resumo e confirme." Isso informa o resultado e a próxima ação. Não mostrar "Enviado com sucesso", pois nenhum envio existe. Depois da confirmação efetiva, usar a mensagem definida no contrato: "Solicitação confirmada nesta sessão; não gravada em arquivo".

## 2. Erros corrigíveis e validação completa

O contrato I01 exige material Cabo, Adaptador ou Etiqueta; quantidade exatamente um dígito ASCII de 1 a 9; finalidade Estudo ou Demonstração; preferência independente de resumo visual. A preferência nunca substitui um campo obrigatório. Não aplicar trim, conversão tolerante ou correção silenciosa à quantidade: " 3", "3 ", "+3", "03", "10", "0" e dígitos de outros sistemas de escrita não respeitam o formato escolhido. Esta é restrição didática do cenário, não recomendação universal para entrada numérica.

Conferir deve avaliar todos os campos obrigatórios e reunir erros específicos. Cada mensagem identifica o campo, explica o problema e oferece uma correção. "Dados inválidos" isoladamente não orienta a tarefa. Evitar culpar o usuário ou apagar valores ao detectar erro. Identificar erro por texto, não apenas fundo vermelho, som ou ícone.

| Condição | Mensagem proposta |
|---|---|
| Material ausente ou fora do conjunto | Material: selecione Cabo, Adaptador ou Etiqueta. |
| Quantidade vazia ou fora do formato | Quantidade: informe um único dígito de 1 a 9, sem espaços ou sinais. |
| Finalidade ausente ou fora do conjunto | Finalidade: escolha Estudo ou Demonstração. |

Exemplo resolvido: material ausente, quantidade "10", finalidade Estudo, resumo visual marcado. Informar erros de Material e Quantidade; manter finalidade e preferência; manter as entradas para correção; não criar candidato nem liberar confirmação. Solicitar foco em Material, primeiro inválido na ordem do contrato. Se o pedido de foco não for atendido, as mensagens ainda devem permitir identificar a correção.

Ao editar novamente, remover ou marcar como desatualizadas as mensagens de validação anteriores; não apresentar erro antigo como resultado de nova validação inexistente. Nesta proposta, editar invalida a conferência e limpa as mensagens anteriores, exibindo "Dados alterados. Confira novamente." A próxima ação Conferir recalcula todos os erros. Essa política é escolha de apresentação do laboratório, não regra universal. Não anunciar campo válido sem verificá-lo.

## 3. Resumo candidato, estado atual e registro confirmado

Se todos os campos forem válidos, Conferir cria um resumo candidato com cópia dos valores atuais, incluindo a preferência visual. O resumo textual sempre contém os dados essenciais; o recurso visual é adicional, não canal obrigatório. Conferir não publica registro confirmado.

Qualquer edição posterior efetiva, inclusive alterar a preferência, invalida o candidato, mesmo que a pessoa retorne depois aos valores anteriores. Não reativar confirmação apenas porque os valores voltaram a coincidir. É necessária nova conferência. Ao invalidar C, retirar seu resumo ou identificá-lo explicitamente como desatualizado e não confirmável; a proposta de pseudocódigo retira o resumo. Essa regra evita depender de uma comparação superficial de textos e reforça a intenção explícita de conferir.

Modelo de referência:
- E: entradas atuais e preferência.
- C: candidato conferido ou ausente.
- R: registro confirmado na sessão ou ausente.
- Estado inicial: E vazio/sem escolhas, preferência desmarcada; C e R ausentes.
- Estado de edição: R ausente; C ausente após alteração.
- Estado conferido: R ausente; C representa E válida e nenhuma edição posterior.
- Estado confirmado: R presente; campos e ações de edição/conferência/confirmar indisponíveis; resumo do registro legível.

Esses estados descrevem comportamento e não exigem enumeração Java. Erros e mensagens são informações de apresentação, não novos registros de negócio. Enquanto R existe, Limpar é a única ação de reinício; não liberar novo cadastro por simples edição.

| Ação sequencial | C | R | Feedback |
|---|---|---|---|
| Preencher Cabo, 3, Estudo | ausente | ausente | Confira os dados |
| Conferir com dados válidos | presente (Cabo,3,Estudo) | ausente | Revise o resumo e confirme |
| Alterar quantidade para 4 | ausente | ausente | Confira novamente |
| Retornar quantidade para 3 | ausente | ausente | Confira novamente |
| Conferir novamente | presente | ausente | Revise o resumo e confirme |
| Negar confirmação | presente | ausente | Solicitação não confirmada |
| Confirmar positivamente | consumido | presente | Confirmada nesta sessão, não gravada |
| Tentar confirmar outra vez | ausente | presente, intacto | Já confirmada; limpe para reiniciar |

Consumir C após confirmação é uma escolha de implementação para deixar claro que o candidato não está mais disponível; o resumo de R continua exibido. Não confundir candidato consumido com perda dos dados confirmados.

## 4. Confirmação, cancelamento e autorização

A aula 306 diferencia showMessageDialog, showInputDialog e showConfirmDialog. Uma mensagem com ícone QUESTION_MESSAGE não coleta decisão. showConfirmDialog com YES_NO_CANCEL_OPTION oferece Sim, Não e Cancelar; fechar a janela fornece CLOSED_OPTION. Comparar constantes simbólicas, não tratar zero como confirmação universal em qualquer método. Em YES_NO_OPTION não existe botão Cancelar, embora seja possível fechar a janela.

Em I01, Confirmar exige C atual e válida e R ausente. A pergunta pode ser "Confirmar esta solicitação de Cabo, quantidade 3, para Estudo nesta sessão?". A pessoa deve entender a consequência e reconhecer qual solicitação está autorizando. O resumo permanece disponível. Somente YES_OPTION autoriza a operação. NO_OPTION, CANCEL_OPTION e CLOSED_OPTION preservam E, C e R. Informar que não houve confirmação, sem classificar cancelamento deliberado como erro de entrada.

Fragmento de Swing convencional, Java 8, não executável isoladamente. Pressupõe método de instância de janela, importações javax.swing, um candidato capturado e previamente verificado, métodos auxiliares definidos pelo projeto e tratamento no contexto de eventos adequado:

```java
// Fragmento: auxiliares de domínio e de interface devem ser implementados.
int resposta = JOptionPane.showConfirmDialog(
        this, mensagemDoCandidato,
        "Confirmar solicitação",
        JOptionPane.YES_NO_CANCEL_OPTION,
        JOptionPane.QUESTION_MESSAGE);
if (resposta != JOptionPane.YES_OPTION) {
    informarNaoConfirmada();
    return;
}
confirmarSeCandidatoAindaAtual(candidatoCapturado);
```

O último método representa uma responsabilidade ainda não implementada: verificar novamente que não existe R, que o candidato capturado continua sendo o candidato atual e válido, e que nenhuma edição posterior ocorreu. A decisão autoriza somente o candidato apresentado. Não confiar apenas no botão desabilitado, nem publicar antes da verificação final. Não executar tarefa longa na EDT; este laboratório não realiza I/O. A implementação futura pode manter operações sequenciais e interface bloqueada durante a decisão, mas ainda deve respeitar as precondições. Não modificar initComponents protegido.

Se o candidato perdeu validade durante a decisão, não confirmar; informar que é necessário conferir novamente. No modelo sequencial normal do laboratório, o diálogo não edita os dados de origem. A checagem final protege o contrato sem pressupor execução concorrente ou equivalência entre Swing e a Pythoteca 2.

## 5. Limpar, recuperar e prevenir operações duplicadas

Limpar restaura o estado inicial definido, não significa apenas apagar textos. Em I01, se qualquer dado, preferência marcada, candidato ou registro estiver presente, solicitar autorização explícita. A pergunta distingue os efeitos: "Limpar os dados preenchidos?" ou, após confirmação, "Remover a solicitação confirmada desta sessão e reiniciar o formulário?". Não insinuar exclusão de arquivo ou cancelamento de envio remoto.

Negar, cancelar ou fechar preserva os valores, o candidato e o registro existentes, inclusive disponibilidade e resumo. Somente resposta positiva reinicia esses estados quando há conteúdo. Se já está vazio e sem candidato/registro, pode manter o estado inicial sem diálogo. Mensagens temporárias de decisão podem mudar, mas não devem contradizer o estado preservado. Após autorização, remover seleções, limpar quantidade, desmarcar preferência, eliminar C/R e erros, restaurar controles, tornar Confirmar indisponível, atualizar estado e solicitar foco em Material. Não prometer foco obtido.

A aula 308 mostra que restaurar valores iniciais depende da regra do formulário: curso volta ao primeiro item naquela atividade e idade a 18. Em I01, combo volta ao índice -1, não ao primeiro material; não importar valores iniciais de outro cenário. ButtonGroup.clearSelection restaura ausência de finalidade. O grupo lógico deve estar acessível ao método responsável.

A interface deve impedir duplicação tanto visualmente quanto por regra. Após sucesso, desabilitar campos e ações de edição/conferência/confirmar e manter R legível. Se um evento de Confirmar ainda for chamado indevidamente, rejeitar sem criar outro registro. Limpar autorizado inicia nova solicitação; não disponibilizar cadastro simultâneo. Separar atualização de componentes durante reinício da edição deliberada: a montagem ou limpeza pode disparar eventos de seleção/texto. Usar uma rotina de atualização coerente e, se necessário, uma guarda temporária restaurada em finally; ao final, atualizar estado uma vez. Não silenciar mudanças do usuário em funcionamento normal. Não pressupor ordem exata de eventos em todo ambiente.

## 6. Laboratório escrito: fluxo, mensagens e evidências

O [planejamento](multidisciplinas-interfaces.md) define o contrato. A [unidade B](multidisciplinas-interfaces-B.md) fornece mapa de controles; C aprofunda navegação. Abaixo, pseudocódigo descritivo, não executável. Uma ação rejeitada não altera estado de negócio; feedback pode informar a razão.

```text
EDITAR(novos valores):
    exigir R ausente
    se E mudou: atualizar E; invalidar C; retirar resumo candidato anterior; limpar erros anteriores
    se houve mudança: informar necessidade de conferir

CONFERIR:
    exigir R ausente
    invalidar C anterior e retirar seu resumo
    erros = validar todos os campos de E
    se erros existem:
        mostrar erros junto aos campos
        solicitar foco no primeiro inválido
        impedir Confirmar; terminar
    C = cópia válida de E com identidade nova de conferência
    mostrar resumo textual e visual opcional
    disponibilizar Confirmar

CONFIRMAR:
    exigir R ausente e C atual válida
    capturar C
    solicitar decisão sobre C capturada
    se decisão não positiva: preservar E,C,R; informar; terminar
    exigir R ausente e mesma conferência ainda atual e válida
    R = cópia de C capturada; consumir C
    atualizar disponibilidade; mostrar resumo de R
    informar confirmação na sessão, sem gravação

LIMPAR:
    se houver dados, preferência, C ou R:
        solicitar decisão explícita
        se não positiva: preservar E,C,R; terminar
    restaurar estado inicial completo
    atualizar controles e mensagens coerentemente
    solicitar foco em Material
```

A identidade nova de conferência pode ser uma referência a objeto imutável recém-criado; não reutilizar a referência de um candidato invalidado. Uma implementação que use outro mecanismo deve distinguir edição seguida de retorno aos mesmos valores. Não exigir API específica de modelo. Tratar as precondições como rejeição explícita com feedback, não como exceções sem tratamento para erros previsíveis de usuário.

| ID | Caso previsto | Resultado esperado |
|---|---|---|
| D-T01 | Estado inicial; tentar Conferir | três erros obrigatórios; foco solicitado em Material |
| D-T02 | Quantidade 1 e 9, demais válidos | candidato válido nos dois limites |
| D-T03 | Quantidade 0, 10, vazio, espaço, +3, 03, 3 com espaço ou dígito não ASCII | rejeitar cada caso sem alterar entradas |
| D-T04 | Material fora do conjunto ou finalidade ausente/inválida | rejeitar, identificar campos |
| D-T05 | Preferência desmarcada e marcada | ambos válidos com dados válidos; resumo textual suficiente |
| D-T06 | Conferir dados válidos | C presente, R ausente; sem mensagem de confirmação |
| D-T07 | Editar após conferir e retornar aos mesmos valores | C ausente até nova conferência |
| D-T08 | Alterar preferência após conferir | C invalidado |
| D-T09 | Confirmar sem C atual | rejeitar sem diálogo de autorização ou registro |
| D-T10 | Negar, cancelar ou fechar confirmação | E,C,R preservados; sem falso sucesso |
| D-T11 | Autorizar candidato atual | R único, C consumido, resumo legível, bloqueio de edição |
| D-T12 | Tentar confirmar novamente | R intacto; sem duplicação |
| D-T13 | C capturado perde validade antes de efetivar | rejeitar autorização desatualizada |
| D-T14 | Limpar preenchimento; negar/cancelar/fechar | preservar E,C,R e disponibilidade |
| D-T15 | Limpar preenchimento; autorizar | restaurar estado inicial completo |
| D-T16 | Limpar R; negar ou fechar | R e bloqueios preservados |
| D-T17 | Limpar R; autorizar | R ausente, entradas iniciais, ações restauradas |
| D-T18 | Limpar estado inicial sem conteúdo | manter estado inicial; sem perda |
| D-T19 | Pedido de foco falha após erro | mensagens corretivas continuam identificáveis |
| D-T20 | Eventos de atualização durante reinício | estado final coerente; sem candidato ou registro fantasma |

Entregar tabela de transições e mensagens, especificar decisão positiva e não positiva, escrever rastros D-T07, D-T11/D-T12 e D-T16/D-T17. Para cada caso registrar entradas, estado anterior, ação, resultado esperado, estado posterior e evidência. Entrega escrita suficiente: marcar execução não realizada. D-T13 pode ser analisado por contrato, sem simular concorrência como observação real. D-T19/D-T20 exigem ambiente concreto para afirmações de comportamento Swing. Não declarar que uma matriz escrita ou diálogo ilustrado constitui teste executado.

## 7. Atividades de aplicação

### D1. Estado
Após editar um campo, é preciso abrir diálogo a cada tecla?
Pista: Feedback não interruptivo.
Solução: Não; atualizar estado e necessidade de conferir.

### D2. Precisão
Conferir dados válidos autoriza informar Enviado com sucesso?
Pista: Operação efetiva.
Solução: Não; C existe, não houve confirmação nem envio.

### D3. Formato
Quantidade 03 representa um valor permitido numericamente. É válida?
Pista: Formato exato.
Solução: Não; exige um dígito ASCII de 1 a 9.

### D4. Correção
Material ausente e quantidade inválida. Qual mensagem deve aparecer?
Pista: Identificar todos os erros.
Solução: Mensagens específicas dos dois campos, preservando entradas.

### D5. Foco
Em qual campo solicitar foco no caso anterior?
Pista: Ordem do contrato.
Solução: Material; não garantir resultado.

### D6. Preferência
Resumo visual desmarcado invalida solicitação válida?
Pista: Independência.
Solução: Não.

### D7. Candidato
Após Conferir com dados válidos, já existe R?
Pista: Conferência versus confirmação.
Solução: Não; apenas C.

### D8. Edição
Alterar 3 para 4 e voltar a 3 revalida C antigo?
Pista: Identidade da conferência.
Solução: Não; conferir novamente.

### D9. Preferência alterada
Marcar resumo visual depois de conferir mantém C atual?
Pista: Qualquer edição efetiva.
Solução: Não.

### D10. Diálogo
showMessageDialog com QUESTION_MESSAGE recolhe decisão Sim/Não?
Pista: Método e retorno.
Solução: Não.

### D11. Autorização
Qual retorno autoriza Confirmar no diálogo proposto?
Pista: Constante simbólica.
Solução: YES_OPTION.

### D12. Fechamento
Fechar confirmação deve limpar entradas?
Pista: Decisão não positiva.
Solução: Não; preservar E,C,R.

### D13. Rechecagem
Por que conferir a atualidade de C após resposta positiva?
Pista: Autorização do candidato apresentado.
Solução: Para impedir confirmação desatualizada.

### D14. Duplicação
Um botão desabilitado substitui a regra R ausente?
Pista: Interface versus domínio.
Solução: Não; verificar precondição.

### D15. Limpar
Qual estado inicial do combo I01?
Pista: Contrato próprio.
Solução: Sem seleção, índice -1 no combo proposto.

### D16. Registro
R existe e usuário nega Limpar. Pode reabilitar edição?
Pista: Preservar estado.
Solução: Não; R e bloqueios permanecem.

### D17. Eventos
Atualizar campos durante Limpar pode disparar ouvintes?
Pista: Mudanças programáticas.
Solução: Sim; coordenar atualização e estado final.

### D18. Evidência
Matriz escrita comprova comportamento Swing no runtime interno?
Pista: Limites de teste.
Solução: Não; são previsões, exigem validação no ambiente.

## 8. Síntese e continuidade

Feedback deve corresponder ao estado efetivo, permitir correção e preservar decisões do usuário. Conferência produz candidato, confirmação produz registro da sessão, Limpar autorizado reinicia o cenário. Mensagens e disponibilidade visual não substituem validação e precondições. Cancelamento não equivale a erro; pedido de foco não equivale a foco obtido; confirmação em memória não equivale a persistência.

Em E, aprofundaremos cor, contraste e redundância de informação, preservando a mesma lógica de estado e sem usar cor como único canal de erro ou sucesso. F integrará as entregas I01. Não é necessário concluir outras Multidisciplinas, instalar NetBeans ou executar GUI para concluir D.

## Registro editorial

Reconsultados capítulos pertinentes de [305](../../modules/aula305.json), [306](../../modules/aula306.json) e [308](../../modules/aula308.json). Apostilas originais não reabertas. Feedback, modelo E/C/R, política de mensagens, pseudocódigo e 20 cenários previstos são aprofundamentos autorais. Um fragmento Java não executável isoladamente, sem nova classe completa ou ponto de entrada. Nenhum teste de GUI, EDT, foco, diálogo, acessibilidade, NetBeans ou runtime interno executado. Contrato I01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
