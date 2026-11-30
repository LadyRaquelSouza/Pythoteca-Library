# Da regra de negócio ao dado válido — D. Operações que preservam a integridade

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas204 (seleção), 205 (seleção múltipla), 607 (identidade e referências), 608 (inclusão, atualização, exclusão e integridade); unidades B e C.
**Áreas:** Lógica de Programação e Modelagem de Dados. Modelo sequencial, resolução manual suficiente; não exige SQL executável, Java ou estruturas de repetição.

## Problema condutor

Uma oficina lotada recebe um pedido de cancelamento. A vaga liberada permite reativar uma inscrição anterior. Mais tarde, a coordenação fecha a oficina e tenta reduzir sua capacidade. Como descrever cada mudança de modo que o sistema continue respeitando o contrato, e como demonstrar que uma rejeição não altera os dados?

## Objetivos

- Distinguir invariante, pré-condição, efeito e pós-condição.
- Representar transições de inscrição e oficina sem confundir ausência com situação armazenada.
- Formular contratos de confirmação, reativação, cancelamento, fechamento, redução e exclusão.
- Rastrear sequências de ações, preservando identidade e referências.
- Identificar alterações parciais indevidas e distinguir mensagem de efeito real.
- Justificar preservação de integridade em um modelo sequencial.

## 1. Estado válido e mudança válida

Na unidade C, verificamos R1–R6 em estados completos. A aula608 já trata inclusão, atualização, exclusão e ações referenciais; a aula204 ensina a decidir quais instruções executar. O aprofundamento aqui é especificar o que uma ação pode transformar e o que deve permanecer intacto.

- Estado anterior: conjunto de dados antes de uma tentativa.
- Invariante: propriedade exigida nos estados válidos observados, como a unicidade do par ou a capacidade não excedida.
- Pré-condição de sucesso: requisito que deve ser satisfeito antes de aceitar a ação.
- Efeito: alteração que a ação realiza quando aceita.
- Pós-condição: propriedade que deve ser verdadeira depois da ação concluída.

Por exemplo, confirmar uma inscrição exige vaga antes da ação; após ocupar a última vaga, não precisa continuar havendo vaga. A pré-condição não é necessariamente um invariante. A capacidade não excedida, por outro lado, deve continuar verdadeira.

Consideramos que o estado inicial é válido, as ações são processadas uma por vez e não há falhas externas durante a transformação. R11 exige que a rejeição preserve os dados, embora a mensagem de retorno possa mudar. Não estamos demonstrando garantias de um banco real diante de falhas ou concorrência.

## 2. Transições de uma inscrição

Para um par participante–oficina com referências existentes, há três situações relevantes para a decisão:

| Situação observada | Confirmar, se oficina aberta e com vaga | Cancelar |
|---|---|---|
| Sem vínculo | Criar registro CONFIRMADA com ID novo | Rejeitar: vínculo inexistente |
| CONFIRMADA | Rejeitar: já confirmada | Alterar para CANCELADA |
| CANCELADA | Reativar o mesmo registro para CONFIRMADA | Rejeitar: já cancelada |

Sem vínculo significa ausência de registro; não é um terceiro valor da coluna situacao. Não criar registro PENDENTE, nem transformar CANCELADA em NULL. Na reativação, preservar id_inscricao e o par. O histórico mantém o vínculo e o estado atual, não todas as datas ou eventos passados.

Fechar oficina altera sua situação para FECHADA. Não modifica automaticamente inscrições confirmadas. Cancelar uma inscrição confirmada em oficina fechada continua permitido por R8, pois o contrato não exige abertura para cancelar. Reabrir uma oficina não é necessário aos exercícios desta unidade; não estabelecer política adicional sem requisito.

## 3. Contratos de operações

Os seguintes contratos refinam R7–R11. Para toda tentativa, identificadores informados precisam ser interpretáveis e localizar os alvos necessários. Mensagens são exemplos, não parte da identidade dos dados.

| Ação | Pré-condição de sucesso | Efeito | Pós-condição particular |
|---|---|---|---|
| Confirmar/reativar | Referências existentes; oficina aberta; par ausente ou cancelado; confirmadas < capacidade; ID novo obrigatório e único se houver inclusão | Inserir vínculo confirmado ou atualizar situação do existente | Confirmadas aumentam em 1; par único; capacidade respeitada |
| Cancelar | Vínculo existente e confirmado | Alterar situação para CANCELADA | Confirmadas diminuem em 1; mesmo ID e par preservados |
| Fechar | Oficina existente e aberta | Alterar situação para FECHADA | Capacidade e inscrições inalteradas |
| Reduzir capacidade | Oficina existente; novo inteiro positivo, inferior ao atual e >= confirmadas | Alterar somente capacidade | Ocupação permanece; capacidade comporta confirmadas |
| Excluir participante ou oficina | Alvo existente e nenhum vínculo de inscrição, confirmado ou cancelado | Remover somente o alvo | Nenhuma inscrição perde referência |

Fechar uma oficina já fechada é rejeitado no modelo de trabalho desta unidade para distinguir ações que efetivamente mudam o estado de ações sem efeito. Cancelar vínculo ausente e excluir alvo inexistente também são rejeitados. Essas políticas de retorno são decisões editoriais explícitas, não novas regras atribuídas à instituição real. Fechar oficina não exige que esteja vazia. Redução pode ocorrer com oficina fechada porque R9 não exige abertura.

Para toda ação rejeitada, a pós-condição comum é estado posterior igual ao anterior. Para toda ação aceita, as regras R1–R6 devem permanecer satisfeitas. R7–R11 restringem as transições e não são todas inferíveis olhando somente uma tabela final.

## 4. Rastreando o estado de referência

Reutilizamos S0 da unidade C, sem alterar sua estrutura.

Participantes existentes: P01, P02, P03, P04, P05.

| Oficina | Capacidade | Situação |
|---|---:|---|
| O01 | 2 | ABERTA |
| O02 | 3 | FECHADA |
| O03 | 1 | ABERTA |

| Inscrição | Participante | Oficina | Situação |
|---|---|---|---|
| I01 | P01 | O01 | CONFIRMADA |
| I02 | P02 | O01 | CONFIRMADA |
| I03 | P03 | O01 | CANCELADA |
| I04 | P01 | O02 | CONFIRMADA |

As tentativas abaixo são sucessivas; cada uma começa no estado resultante da anterior. Todas as contagens são recalculadas a partir das inscrições.

| Passo | Ação | Resultado e alteração | Confirmadas em O01 | Capacidade O01 |
|---|---|---|---:|---:|
| 0 | Inicialização | S0 | 2 | 2 |
| 1 | Reativar P03/O01 | Rejeita: lotada | 2 | 2 |
| 2 | Cancelar I02 | Aceita: I02 CANCELADA | 1 | 2 |
| 3 | Reativar P03/O01 | Aceita: I03 CONFIRMADA | 2 | 2 |
| 4 | Confirmar P03/O01 | Rejeita: já confirmada | 2 | 2 |
| 5 | Fechar O01 | Aceita: O01 FECHADA | 2 | 2 |
| 6 | Reduzir O01 a 1 | Rejeita: ocupação | 2 | 2 |
| 7 | Cancelar I01 | Aceita: I01 CANCELADA | 1 | 2 |
| 8 | Reduzir O01 a 1 | Aceita | 1 | 1 |
| 9 | Excluir P02 | Rejeita: I02 permanece | 1 | 1 |
| 10 | Excluir O03 | Aceita: sem vínculos | 1 | 1 |
| 11 | Confirmar P04/O01 | Rejeita: fechada (e lotada) | 1 | 1 |

Estado final: todos os cinco participantes permanecem; oficinas O01 (capacidade 1, FECHADA) e O02 (capacidade 3, FECHADA); I01 e I02 canceladas, I03 e I04 confirmadas, mantendo os pares originais. O03 foi excluída. Nenhum novo ID de inscrição foi criado. No passo 11 há mais de uma pré-condição falsa; a mensagem pode priorizar fechamento, conforme política escolhida, sem tornar a outra falha irrelevante.

## 5. Do contrato à decisão e ao efeito

Fragmento conceitual em Portugol após localizar oficina e participante e obter os resultados das verificações. As variáveis lógicas e inteiras já foram declaradas e preenchidas. Não representa um banco nem uma consulta implementada.

```portugol
se (nao referenciasValidas)
{
    escreva("Referencia invalida")
}
senao se (nao oficinaAberta)
{
    escreva("Oficina fechada")
}
senao se (jaConfirmada)
{
    escreva("Inscricao ja confirmada")
}
senao se (confirmadas >= capacidade)
{
    escreva("Sem vaga")
}
senao
{
    // Efeito especificado, nao implementado neste fragmento:
    // se existe vinculo cancelado, reativar o mesmo ID;
    // senao criar vinculo com ID novo e unico.
    escreva("Condicoes de negocio satisfeitas")
}
```

A última mensagem não prova que o efeito aconteceu. Ainda é necessário executar a transformação especificada e verificar sua pós-condição. No modelo sequencial, pressupomos que a geração de um ID novo disponível seja verificada antes da inclusão. Não anunciar confirmação realizada apenas porque as condições anteriores passaram.

A estrutura escolha/caso da aula205 pode selecionar a operação (confirmar, cancelar, fechar, reduzir, excluir). Cada caso precisa executar sua própria validação, com pare quando apropriado. Um menu válido não garante ação válida. Não misturar o despacho da ação com a situação armazenada na inscrição.

## 6. Preservação e alterações parciais

Suponha que um algoritmo reduza a capacidade antes de verificar a ocupação. O01 tem capacidade 2 e duas confirmadas; o candidato é 1. Se o algoritmo atribui capacidade=1 e depois mostra "rejeitado", R6 e R11 foram violadas. Uma mensagem de erro não desfaz atribuições.

Também seria inadequado reativar I03 em S0 e somente depois verificar se existe vaga: a mudança criaria três confirmadas. Na nossa solução sequencial, todas as pré-condições de sucesso são verificadas antes do efeito. Em sistemas reais, pode ser necessário coordenar verificações e escritas e desfazer efeitos de falhas; isso será aprofundado conceitualmente em E.

Por que o modelo preserva os invariantes? Partimos de estado válido. Confirmar aumenta a contagem somente se ela era menor que a capacidade; inserir usa ID novo e par ausente, reativar mantém identidade. Cancelar diminui a contagem e preserva referências. Fechar altera somente uma situação permitida. Reduzir conserva capacidade positiva e suficiente. Excluir remove apenas alvos sem inscrições dependentes. Rejeitar mantém o estado. Assim, após cada ação concluída, R1–R6 continuam verdadeiras sob as hipóteses do modelo. Repetir esse raciocínio permite analisar qualquer sequência finita de ações do contrato.

A aula608 já explica ações referenciais. Aqui R10 exige impedir exclusão com dependências, inclusive canceladas. CASCADE poderia manter referências tecnicamente consistentes ao apagar inscrições, mas violaria a preservação do vínculo. SET NULL violaria a obrigatoriedade de R3. A escolha do mecanismo deve seguir o significado da regra; não executar exclusões reais nesta unidade.

## 7. Atividades de aplicação

Nove atividades autorais opcionais. Use S0 da seção 4 como estado inicial independente em cada exercício, exceto sequências explicitamente indicadas.

### D1. Pré-condição ou invariante?
Uma oficina tem uma vaga livre e recebe uma confirmação válida que ocupa essa vaga. A propriedade "há vaga disponível" precisa ser verdadeira depois da operação? Qual propriedade deve permanecer verdadeira?
Pista: distinguir autorização de validade.
Solução: não; a vaga é pré-condição de sucesso. O invariante é confirmadas <= capacidade. A ocupação pode igualar a capacidade.

### D2. Identidade na reativação
Cancele I02 e reative P03/O01. Informe IDs, situações das três inscrições de O01 e ocupação final.
Pista: reativação não cria nova linha.
Solução: I01 CONFIRMADA, I02 CANCELADA, I03 CONFIRMADA, duas confirmadas e três vínculos. I03 mantém seu ID.

### D3. Inclusão de vínculo novo
Em S0, confirmar P04/O03 com novo ID I05. Descreva pré-condições, alteração e pós-condições; tente em seguida confirmar P05/O03.
Pista: O03 tem uma vaga inicial.
Solução: primeira aceita, referências existentes, par ausente, aberta, vaga e ID novo; inserir I05,P04,O03,CONFIRMADA. Ocupação 1/1. Segunda rejeitada por lotação; I05 permanece e não surge novo vínculo.

### D4. Fechar não é cancelar
Feche O01 e cancele I02. Depois tente reativar P03/O01. Qual o estado de O01 e das inscrições?
Pista: abertura é exigida para confirmar, não cancelar.
Solução: fechamento e cancelamento aceitos; reativação rejeitada. O01 FECHADA, capacidade 2, I01 confirmada, I02 e I03 canceladas; uma vaga livre, indisponível para nova confirmação enquanto fechada.

### D5. Limite de redução
Partindo de S0, tente reduzir O02 para 0, depois para 1, depois para 2, sucessivamente. Classifique cada tentativa e indique capacidade após cada uma.
Pista: a operação é redução, não ajuste em qualquer direção.
Solução: 0 rejeitado por domínio, capacidade 3; 1 aceito, capacidade 1 e uma confirmada; 2 rejeitado por não ser redução, capacidade 1. O fechamento não impede a redução no contrato atual.

### D6. Excluir sem perder história
Compare excluir P03 e excluir P05, independentemente. Explique por que excluir P03 em cascata não cumpre a política.
Pista: I03 existe mesmo cancelada.
Solução: P03 rejeitado por R10; P05 aceito, pois não tem vínculo. Cascata apagaria I03 e destruiria informação exigida. FK sem dependência não impede exclusão de P05.

### D7. Erro de atualização parcial
O algoritmo altera I03 para CONFIRMADA em S0 e, ao detectar excesso, somente escreve "Sem vaga". Que regras foram violadas? Proponha correção no modelo sequencial.
Pista: conferir estado, não só mensagem.
Solução: R6, R7 e R11; três confirmadas em O01 e alteração indevida após rejeição. Verificar capacidade e demais pré-condições antes de alterar; preservar I03 cancelada. Em sistema real, coordenação e tratamento de falhas também podem ser necessários.

### D8. Seleção de operação
Um menu usa escolha/caso para cancelar ou confirmar o mesmo par, com os dados necessários já disponíveis. Ao selecionar cancelar, o caso correspondente não possui pare e a execução prossegue para confirmar. Mesmo que ambas as ações tenham validação própria, qual problema pode ocorrer? Use I01 em S0.
Pista: uma segunda ação não solicitada pode ser válida.
Solução: cancelamento de I01 libera vaga; a confirmação subsequente do mesmo par pode reativá-la, anulando o efeito solicitado. Corrigir fluxo com pare e testar o estado final após uma única ação. Não confundir validade de cada transição com fidelidade à intenção.

### D9. Transferência: armários compartilhados
Em um cenário separado, cada armário admite no máximo um uso ATIVO e mantém usos ENCERRADOS. Uma operação encerrar altera ATIVO para ENCERRADO, sem excluir registro. Escreva pré-condições e pós-condições para iniciar e encerrar, assumindo pessoa e armário existentes, IDs únicos e que cada novo uso tem ID novo. Dê uma tentativa rejeitada.
Pista: a quantidade de ativos, não o histórico total, determina disponibilidade.
Solução de referência: iniciar exige zero ativos e ID novo; cria um ATIVO e preserva histórico, passando a um ativo. Encerrar exige uso existente ATIVO; muda situação, preserva ID e reduz ativos a zero. Iniciar outro uso quando já existe ativo é rejeitado, sem alteração. Esse cenário registra cada novo uso separadamente; não impor a política de par único das oficinas a um domínio diferente.

## 8. Síntese e continuidade

Um estado correto não garante que qualquer operação seja permitida. Pré-condições, efeitos e pós-condições transformam regras em contratos verificáveis. A integridade depende da sequência das ações e da preservação das informações após rejeições.

Na unidade E, relacionaremos cada regra R1–R11 a mecanismos e testes, distinguindo validações de interface de garantias persistentes. Investigaremos também o problema de duas decisões tomadas sobre a mesma vaga disponível.

## Registro editorial

Reconsultados capítulos das aulas204,205,607,608, unidade C e plano. Recuperação: decisões, despacho de ações, identidade, atualização e ações referenciais. Complemento autoral: contratos de transição, rastreamento sequencial, demonstração de preservação, diagnósticos de efeito parcial. Nove atividades próprias; sem IDs de runtime. Políticas de rejeição para alvos ausentes e fechamento repetido explicitadas como escolhas editoriais. Não reabertas apostilas originais, não executado Portugol ou SQL; modelo de estados conferido em JavaScript, sem alegar atomicidade real.
