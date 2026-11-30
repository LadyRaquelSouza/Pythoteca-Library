# Da regra de negócio ao dado válido — F. Projeto integrador: inscrições em oficinas

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** unidades A–E desta trilha. Não acrescenta pré-requisitos acadêmicos.
**Áreas:** Lógica de Programação e Modelagem de Dados. Projeto opcional, realizável por escrito, sem exigir SQL executável, Java, Portugol ou SGBD.

## Problema condutor

Uma instituição fictícia oferece oficinas e precisa de uma especificação verificável de seu sistema de inscrições. A coordenação quer evitar duplicidade, respeitar vagas, preservar vínculos cancelados e impedir alterações inconsistentes. O produto desta atividade é uma especificação de sistema, não um aplicativo pronto. Organize o trabalho em quatro entregas, podendo realizá-las em sessões separadas. Consulte as soluções depois de tentar.

## 1. Contrato e cenário de trabalho

Preservar R1–R11 do plano e das unidades anteriores: identidade obrigatória e única; capacidade inteira positiva e situação de oficina ABERTA/FECHADA; referências obrigatórias existentes; par participante–oficina único, com reativação do mesmo vínculo; situação CONFIRMADA/CANCELADA; somente confirmadas ocupam vagas, sem exceder capacidade; confirmação exige abertura, elegibilidade e vaga; cancelamento altera uma confirmação sem apagar o vínculo; redução positiva, inferior à capacidade atual e não inferior à ocupação; exclusão de alvo com qualquer inscrição proibida; rejeição preserva dados.

O estado inicial S1 é completo e diferente de S0. Participantes:

| ID | Nome fictício |
|---|---|
| P11 | Pessoa A |
| P12 | Pessoa B |
| P13 | Pessoa A |
| P14 | Pessoa D |
| P15 | Pessoa E |

| Oficina | Capacidade | Situação |
|---|---:|---|
| O11 | 3 | ABERTA |
| O12 | 2 | FECHADA |
| O13 | 1 | ABERTA |

| Inscrição | Participante | Oficina | Situação |
|---|---|---|---|
| I11 | P11 | O11 | CONFIRMADA |
| I12 | P12 | O11 | CONFIRMADA |
| I13 | P13 | O11 | CANCELADA |
| I14 | P11 | O12 | CONFIRMADA |

Políticas de D permanecem: fechamento repetido, cancelamento de vínculo ausente e exclusão de alvo inexistente são rejeitados; redução pode ocorrer com oficina fechada. Não implementar reabertura, fila de espera, autorização ou histórico de eventos. Não usar pessoas reais.

## 2. Entrega 1 — requisitos e decisões

A coordenação acrescenta a frase ambígua "Quem desistiu pode voltar, se ainda houver lugar". Compare duas interpretações: criar uma nova inscrição ou reativar o vínculo anterior. Explique qual é compatível com R4 e quais perguntas permaneceriam abertas se fosse necessário registrar cada evento de desistência e retorno.

Produza três fichas de regra (R4, R6 e R7), contendo ID, fonte fictícia, sujeito, escopo, condição ou efeito, evidência positiva e contraexemplo. Indique explicitamente que R4 possui aspecto de estado e transição; R6 é invariante; R7 condiciona ações. Use dados de S1 ou estados hipotéticos claramente identificados. Não atribua ao responsável respostas que não foram fornecidas.

## 3. Entrega 2 — modelo e tabela de decisão

Especifique as três relações do modelo de C, seus atributos, PKs, FKs obrigatórias, chave alternativa do par e domínios relevantes. Justifique os nomes repetidos de P11/P13 e os dois vínculos de P11. Determine a multiplicidade nos dois sentidos e a ocupação inicial de cada oficina. Explique por que uma FK não impõe ocupação mínima nem protege capacidade.

Construa tabela de decisão para Confirmar, com esta prioridade editorial: referências válidas, oficina aberta, par elegível, vaga, ID novo disponível quando necessário. Diferencie criar, reativar e rejeitar. Indique quais condições deixam de ser avaliadas após a primeira falha; não confunda não avaliado com falso.

Para Reduzir capacidade, suponha O11 inicialmente com capacidade 3 e duas confirmadas. Classifique as entradas independentes "", "dois", "0", "3", "1" e "2" nas etapas de B. Trate texto vazio como ausência na interface, não como automaticamente NULL no banco. Dê os fragmentos ilustrativos de restrições para capacidade obrigatória e situação de inscrição. Explique se CHECK isolado da capacidade rejeita NULL e por que não protege R6.

## 4. Entrega 3 — operações e rastreamento

Parta de S1. Execute mentalmente a sequência abaixo sem reiniciar entre passos. Registre aceitação ou rejeição, motivo, mudança efetiva, ocupação/capacidade de O11 e situação da oficina. Após cada rejeição, verifique que todos os dados permanecem iguais ao estado anterior. Na inclusão de vínculo novo, usar o ID informado.

| Passo | Ação |
|---|---|
| 1 | Confirmar P14/O11 com I15 |
| 2 | Reativar P13/O11 |
| 3 | Cancelar I11 |
| 4 | Reativar P13/O11 |
| 5 | Reduzir O11 para 2 |
| 6 | Cancelar I15 |
| 7 | Reduzir O11 para 2 |
| 8 | Fechar O11 |
| 9 | Cancelar I12 |
| 10 | Confirmar P15/O11 com I16 |
| 11 | Excluir P14 |
| 12 | Excluir P15 |
| 13 | Excluir O13 |

Apresente o estado final completo das três relações. Justifique a preservação da identidade, referências, capacidade e histórico. Não tratar mensagem como prova de alteração nem confundir oficina fechada com oficina vazia.

## 5. Entrega 4 — matriz e testes

Associe todas as R1–R11 a um mecanismo conceitual e a pelo menos uma evidência de teste, usando o esquema da entrega 2. As evidências podem compartilhar um teste, desde que a propriedade observada seja explícita. Acrescente casos independentes de S1 para: ID duplicado; par duplicado com ID novo; referência inexistente; situação inválida; NULL em capacidade; exclusão permitida e proibida. Diferencie tentativa de operação de diagnóstico hipotético de um estado inválido.

Estude também a última vaga de O11 no estado S1 original. Duas pessoas sem vínculo, P14 e P15, pretendem confirmar com IDs I15 e I16. Ambas leem a mesma ocupação antes de qualquer gravação. Trace a execução desprotegida e duas ordens coordenadas possíveis. Explique por que atomicidade individual não basta, qual interferência precisa ser controlada e quais resultados finais são aceitáveis. Não escolher vencedor, tecnologia ou nível de isolamento sem requisito.

Escreva a ficha de dois testes discriminantes: um deve revelar cancelamento implementado como exclusão; outro deve revelar redução que verifica somente positividade. Inclua estado inicial, ação, resultado esperado, estado posterior esperado e regra. Deixe resultado observado como não executado se trabalhou apenas por escrito.

## 6. Solução de referência

### Entrega 1

Reativar o vínculo existente é compatível com R4; inserir outro registro do mesmo par viola unicidade. Se for necessário guardar cada evento, perguntar quais eventos, datas, autoria e finalidade de retenção são necessários; isso não é resolvido pela situação atual.

R4: sujeito par participante–oficina; no máximo um vínculo, reativação conserva ID. Evidência: I13 reativada mantendo ID após haver vaga; contraexemplo: novo I16 para P13/O11 enquanto I13 existe. R6: para cada oficina, contagem de confirmadas <= capacidade. S1 tem O11 2/3; contraexemplo hipotético de quatro confirmadas com pares e IDs distintos em O11. R7: confirmar exige referências existentes, abertura, par elegível e vaga; evidência P14/O11 em S1; contraexemplo de ação: confirmar P14/O12, que está fechada com vaga. A fonte das três fichas é o contrato fictício, e não decisão de instituição real.

### Entrega 2

Participante(id_participante PK, nome); Oficina(id_oficina PK, capacidade, situacao); Inscricao(id_inscricao PK, id_participante FK obrigatória, id_oficina FK obrigatória, situacao). UNIQUE(id_participante,id_oficina) e obrigatoriedade de ambos. IDs obrigatórios, capacidade inteira positiva e situações conforme R2/R5. Cada inscrição tem exatamente um participante e uma oficina; cada participante/oficina pode ter zero ou muitas inscrições. Nomes iguais permitidos e P11 pode ter vínculos em oficinas distintas. Ocupação O11 2/3, O12 1/2, O13 0/1. Vínculos históricos: 3,1,0. A FK protege existência da referência, não o número de dependentes.

| Prioridade | Condição observada | Decisão |
|---|---|---|
| 1 | Referências inválidas | Rejeitar |
| 2 | Oficina não aberta | Rejeitar |
| 3 | Par já confirmado | Rejeitar |
| 4 | Sem vaga | Rejeitar |
| 5 | Par ausente e ID novo ausente ou não único | Rejeitar |
| 6 | Nenhuma falha, par cancelado | Reativar mantendo ID |
| 7 | Nenhuma falha, par ausente e ID novo presente e único | Criar confirmado |

Pressupõe estado inicial válido; a situação de vínculo existente é CONFIRMADA ou CANCELADA. Após a primeira falha, etapas posteriores não são necessárias para a decisão; o ID novo só se aplica à criação.

Entradas de redução: ausência, interpretação, domínio, não caracteriza redução, ocupação, aceita. A última reduz para 2, independentemente dos outros casos. Fragmentos SQL ilustrativos:

```sql
capacidade INTEGER NOT NULL CHECK (capacidade > 0)
situacao VARCHAR(12) NOT NULL
    CHECK (situacao IN ('CONFIRMADA', 'CANCELADA'))
```

São duas definições de coluna separadas, não script completo. CHECK(capacidade > 0) isolado avalia NULL como UNKNOWN, não falso; NOT NULL é necessário. CHECK de linha não conta inscrições de outras linhas.

### Entrega 3

| Passo | Resultado e efeito | O11 ocupação/capacidade | O11 situação |
|---|---|---|---|
| 0 | Inicial | 2/3 | ABERTA |
| 1 | Aceita: cria I15 CONFIRMADA | 3/3 | ABERTA |
| 2 | Rejeita: lotada | 3/3 | ABERTA |
| 3 | Aceita: I11 CANCELADA | 2/3 | ABERTA |
| 4 | Aceita: I13 CONFIRMADA | 3/3 | ABERTA |
| 5 | Rejeita: ocupação | 3/3 | ABERTA |
| 6 | Aceita: I15 CANCELADA | 2/3 | ABERTA |
| 7 | Aceita: capacidade 2 | 2/2 | ABERTA |
| 8 | Aceita: FECHADA | 2/2 | FECHADA |
| 9 | Aceita: I12 CANCELADA | 1/2 | FECHADA |
| 10 | Rejeita: fechada | 1/2 | FECHADA |
| 11 | Rejeita: I15 preservada | 1/2 | FECHADA |
| 12 | Aceita: exclui P15 | 1/2 | FECHADA |
| 13 | Aceita: exclui O13 | 1/2 | FECHADA |

Estado final:

| Participante | Nome |
|---|---|
| P11 | Pessoa A |
| P12 | Pessoa B |
| P13 | Pessoa A |
| P14 | Pessoa D |

| Oficina | Capacidade | Situação |
|---|---:|---|
| O11 | 2 | FECHADA |
| O12 | 2 | FECHADA |

| Inscrição | Participante | Oficina | Situação |
|---|---|---|---|
| I11 | P11 | O11 | CANCELADA |
| I12 | P12 | O11 | CANCELADA |
| I13 | P13 | O11 | CONFIRMADA |
| I14 | P11 | O12 | CONFIRMADA |
| I15 | P14 | O11 | CANCELADA |

Todos os IDs e pares permanecem únicos; os alvos excluídos não possuíam vínculos; nenhuma rejeição modifica dados; O11 e O12 têm uma confirmação cada. Não existe I16.

### Entrega 4

| Regra | Mecanismo a projetar | Evidência esperada |
|---|---|---|
| R1 | PK obrigatória de pessoa/oficina | P11/P13 nomes iguais válidos; ID repetido rejeitado |
| R2 | Tipo, NOT NULL, CHECK de faixa/conjunto | Capacidade NULL ou zero e situação PENDENTE rejeitadas |
| R3 | FKs obrigatórias | I17 com P99 inexistente ou referência ausente rejeitada |
| R4 | UNIQUE do par obrigatório; reativação controlada | Novo I17 repetindo P13/O11 rejeitado; passo 4 mantém I13 |
| R5 | NOT NULL e CHECK de conjunto | Situação PENDENTE ou NULL rejeitada |
| R6 | Coordenação de contagem e alterações por oficina | Passo 2 rejeitado; última vaga concorrente não excede 3 |
| R7 | Verificar condições atuais na operação | Passo 10 rejeitado apesar de vaga; passo 8 preserva confirmadas |
| R8 | Transição de situação sem excluir vínculo | Passo 3 preserva I11, libera vaga; repetir cancelamento rejeita |
| R9 | Domínio e verificação coordenada da ocupação | Passos 5 e 7 diferenciam redução insuficiente e válida |
| R10 | FK com exclusão impeditiva e política de preservação | Passo 11 rejeita, passos 12/13 aceitam |
| R11 | Delimitar operação, tratar falhas e não confirmar efeito rejeitado | Comparar estado completo antes/depois de cada rejeição |

Casos adicionais em S1: tentativa de criar participante P11 repetido; diagnóstico de linha I17/P13/O11/CANCELADA (par duplicado); I17/P99/O13/CONFIRMADA (referência inexistente, rejeitar); I17/P14/O13/PENDENTE (situação inválida, rejeitar); tentativa de alterar capacidade de O13 para NULL (rejeitar); excluir P13 rejeita por I13, excluir P15 aceita. O ID repetido e o par duplicado também devem ser rejeitados; em todos os casos rejeitados, S1 permanece inalterado. Nos diagnósticos de restrição, considerar inserção hipotética pelos caminhos de escrita protegidos e demais valores válidos, não afirmar que essas são operações autorizadas da interface.

Última vaga: as duas leituras observam 2/3. Sem coordenação, duas gravações resultam 4/3. Em avaliação coordenada, P14 primeiro leva a 3/3 e P15 é rejeitada; ordem inversa aceita P15 e rejeita P14. Conflitos podem exigir abortar e reavaliar em implementação real. Atomicidade individual não impede decisões baseadas em estado antigo; é preciso controlar interferência entre as operações relevantes. Não há regra de prioridade no contrato.

Teste discriminante 1: S1, cancelar I12; sucesso esperado; I12 permanece com ID e par originais, CANCELADA, O11 1/3, demais dados intactos. R4/R8. Se I12 desaparecer, falha mesmo que a contagem seja correta.
Teste discriminante 2: S1, reduzir O11 a 1; rejeição esperada, capacidade permanece 3, confirmadas 2, todos os demais dados intactos. R6/R9/R11. Um algoritmo que verifica somente positividade permitiria a redução indevida. Ambos são expectativas, não testes executados em SGBD.

## 7. Rubrica de autoavaliação

Marque demonstrado, precisa revisar ou ainda não realizado. Não exige nota nem bloqueia o percurso.

| Critério | Evidência | Retomar |
|---|---|---|
| Requisitos verificáveis | Ambiguidade resolvida e fichas com escopo/evidência | A |
| Decisões e ausência | Tabela coerente, distinção NULL/CHECK/NOT NULL | B |
| Identidade e referências | Esquema, cardinalidades, par único, contagens corretas | C |
| Transições | Sequência e estado final coerentes, rejeições preservadas | D |
| Garantias | Matriz completa e limites de mecanismos declarativos | E |
| Testes e concorrência | Casos discriminantes, rastreamento das ordens, atomicidade distinta de isolamento | E |

Se faltar evidência, retomar a unidade indicada e refazer apenas a parte necessária. Outras soluções de apresentação são aceitas se preservarem o contrato e justificarem suas decisões. Não exigir implementação nem pesquisa de tecnologia específica.

## 8. Síntese e transferência

A especificação conecta requisitos, domínios, vínculos, decisões, operações e evidências. Uma regra não está garantida simplesmente porque foi descrita, nem porque uma condição isolada é verdadeira. A garantia precisa acompanhar todos os caminhos de alteração relevantes.

Essa abordagem será reutilizada em Do modelo aos objetos, Da decisão ao evento, Do arquivo ao dado persistente e Biblioteca de empréstimos, sem reensinar integralmente esta trilha. O próximo passo editorial é auditar as seis unidades em conjunto.

## Registro editorial

Reconsultados plano e objetivos/estrutura das cinco unidades anteriores. Projeto autoral em quatro entregas, cenário S1 distinto, treze operações sequenciais, matriz de onze regras e seis critérios de autoavaliação. Conferência independente de estado, decisões e contagens em JavaScript; não executado SQL ou Portugol nem testada concorrência real. Não reabertas apostilas originais. Projeto distinto dos 44 exercícios avulsos, sem IDs de runtime, sem alteração de manifesto ou banco transversal.
