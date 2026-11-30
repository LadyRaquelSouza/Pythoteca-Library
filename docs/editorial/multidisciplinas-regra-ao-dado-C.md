# Da regra de negócio ao dado válido — C. Identidade, vínculos e regras coletivas

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas604 (associações), 605 (cardinalidades), 606 (relações e tuplas), 607 (chaves), 608 (integridade), 204 (condições); unidade A. B é recomendada, não obrigatória.
**Áreas:** Modelagem de Dados e Lógica de Programação. Resolução manual suficiente; não exige SQL executável.

## Problema condutor

Todos os campos de uma inscrição estão preenchidos corretamente. Seu identificador é único, o participante existe e a oficina existe. Ainda assim, a inscrição pode violar a capacidade ou repetir um vínculo já registrado. Como descobrir quais regras foram realmente satisfeitas e quais ainda precisam ser verificadas?

## Objetivos

- Distinguir identidade de registro, identidade de negócio e descrição.
- Representar os vínculos obrigatórios e a unicidade do par participante–oficina.
- Diferenciar cardinalidade histórica e limite de inscrições confirmadas.
- Construir contraexemplos que isolem violações de integridade.
- Formular uma condição coletiva por oficina e relacioná-la à lógica de decisão.
- Distinguir validade de estado e possibilidade de executar uma ação.

## 1. Do relacionamento ao esquema mínimo

As aulas604–607 apresentam associações, multiplicidades, relações e chaves. Recuperamos esses conhecimentos para construir uma representação que permita verificar R1–R6 do contrato das oficinas.

No conceitual, Participante realiza Inscrição; Inscrição vincula-se a Oficina. Os nomes das entidades são substantivos e os relacionamentos recebem verbos no presente, conforme a convenção acadêmica recuperada na aula604. Cada inscrição está associada a exatamente um participante e uma oficina. Cada participante e cada oficina podem estar associados a zero ou muitas inscrições. O par participante–oficina identifica um vínculo que conserva sua situação atual.

Uma escolha de modelo lógico para a trilha:

| Relação | Atributos | Restrições principais |
|---|---|---|
| Participante | id_participante, nome | PK id_participante |
| Oficina | id_oficina, capacidade, situacao | PK id_oficina; capacidade inteira positiva obrigatória; situação obrigatória ABERTA/FECHADA |
| Inscricao | id_inscricao, id_participante, id_oficina, situacao | PK id_inscricao; duas FKs obrigatórias; par único; situação obrigatória CONFIRMADA/CANCELADA |

Os IDs são códigos textuais nos exemplos, não quantidades. O ID da inscrição é uma decisão editorial de implementação lógica, não uma exigência do contrato. Poderíamos escolher a chave composta (id_participante,id_oficina) como PK e dispensar id_inscricao. Na opção adotada, o par é chave candidata alternativa: deve ser único e obrigatório. Nenhum dos componentes isolados precisa ser único.

Não acrescentamos regra de unicidade ou obrigatoriedade para nome sem requisito explícito; os nomes fictícios abaixo são apenas descritivos. Não inventar uma obrigação de ter inscrição para cada participante ou oficina.

## 2. Um estado completo de referência

As tabelas a seguir representam todas as ocorrências do pequeno cenário S0. Nos diagnósticos posteriores, cada alteração é independente e parte de S0, salvo indicação contrária.

**Participante**

| ID | Nome fictício |
|---|---|
| P01 | Pessoa A |
| P02 | Pessoa B |
| P03 | Pessoa C |
| P04 | Pessoa D |
| P05 | Pessoa E |

**Oficina**

| ID | Capacidade | Situação |
|---|---:|---|
| O01 | 2 | ABERTA |
| O02 | 3 | FECHADA |
| O03 | 1 | ABERTA |

**Inscricao**

| ID | Participante | Oficina | Situação |
|---|---|---|---|
| I01 | P01 | O01 | CONFIRMADA |
| I02 | P02 | O01 | CONFIRMADA |
| I03 | P03 | O01 | CANCELADA |
| I04 | P01 | O02 | CONFIRMADA |

S0 satisfaz R1–R6. Todos os identificadores são únicos dentro das respectivas relações, os pares são distintos, as referências existem e as situações são válidas. O03 não tem inscrição, o que é permitido. O02 está fechada, mas sua confirmação anterior é válida: R7 restringe novas ações, não invalida estados anteriores por fechamento.

## 3. Identidade: dois testes que não são equivalentes

A PK id_inscricao protege a identidade do registro. A unicidade do par protege o fato de negócio definido por R4.

Acrescente hipoteticamente I05, P03, O01, CANCELADA a S0. O ID é novo, a situação é válida e ambas as referências existem. Porém, I03 já representa exatamente aquele par. A nova linha viola R4 mesmo que não ocupe vaga.

Compare com I05, P03, O03, CONFIRMADA: o participante já aparece em outra oficina, mas o par é novo, O03 existe, está aberta e possui vaga. Essa adição é compatível com R1–R7 no modelo sequencial.

Trocar o ID de um registro duplicado não resolve a duplicidade de negócio. Também não declarar UNIQUE separadamente em id_participante e id_oficina: isso proibiria participações em várias oficinas e oficinas com várias pessoas. A regra exige unicidade da combinação.

## 4. Referências e cardinalidades

Uma FK verifica se o alvo existe. Inserir hipoteticamente I05, P99, O03, CANCELADA viola R3, pois P99 não pertence ao cadastro. O par é novo e a situação é permitida, mas isso não substitui a existência do participante.

A obrigatoriedade da FK precisa ser especificada: uma referência ausente não é a mesma coisa que uma referência a um ID inexistente. Ambas são proibidas para inscrições neste contrato.

A direção da associação importa. Cada inscrição deve apontar para exatamente uma oficina existente. Isso não implica que cada oficina precise de inscrição. O03 em S0 demonstra o mínimo zero. Em outro domínio que exigisse pelo menos uma inscrição por oficina publicada, seria necessária uma regra adicional sobre o conjunto e a fase de publicação; a FK sozinha não garante o mínimo inverso.

A cardinalidade 0..N do vínculo histórico não contradiz capacidade finita. Cancelamentos continuam na relação; somente confirmadas ocupam vagas. O01 tem três vínculos e capacidade dois, mas seu estado é válido.

## 5. Contar a informação certa

Para cada oficina o, defina C(o) como a quantidade de inscrições cujo id_oficina é o.id_oficina e cuja situacao é CONFIRMADA. Seja capacidade(o) a capacidade da oficina.

A regra R6 é: para toda oficina, C(o) <= capacidade(o).

Em S0:

| Oficina | Total de vínculos | Confirmadas | Canceladas | Vagas livres |
|---|---:|---:|---:|---:|
| O01 | 3 | 2 | 1 | 0 |
| O02 | 1 | 1 | 0 | 2 |
| O03 | 0 | 0 | 0 | 1 |

Vagas livres = capacidade − confirmadas, desde que o estado seja válido. Vaga livre não significa autorização de confirmar: O02 está fechada.

O predicado de seleção de uma inscrição para a contagem combina duas condições, recuperando o operador e da aula204:

```portugol
logico conta = (oficinaDaInscricao == oficinaAlvo) e
               (situacao == "CONFIRMADA")
```

Fragmento para uma inscrição já obtida, com variáveis declaradas. Não representa consulta ou laço completo. Para contar manualmente, marcar todas as linhas que satisfazem a condição e somar uma unidade por linha. Uma oficina sem linhas correspondentes possui contagem zero.

A condição para validar um estado utiliza <=; a disponibilidade para acrescentar uma confirmação utiliza <. Em O01, 2 <= 2 é verdadeiro, mas 2 < 2 é falso. Estar lotada é válido; aceitar mais uma confirmação não é.

## 6. Contraexemplos que isolam garantias

Em vez de testar tudo de uma vez, construir uma modificação independente de S0 que viole uma regra enquanto as demais regras de estado relevantes permaneçam satisfeitas.

| Alteração hipotética em S0 | Identidade PK | Par único | Referências | Domínio | R6 capacidade |
|---|---|---|---|---|---|
| Acrescentar I05,P03,O01,CANCELADA | V | F | V | V | V |
| Acrescentar I05,P99,O03,CANCELADA | V | V | F | V | V |
| Acrescentar I05,P04,O01,CONFIRMADA | V | V | V | V | F |
| Acrescentar I05,P04,O03,PENDENTE | V | V | V | F | V |
| Acrescentar I01,P04,O03,CANCELADA | F | V | V | V | V |

V/F indicam satisfação das condições verificadas, não autorização para realizar a inserção. Em linhas com situação inválida, a contagem apresentada considera apenas o literal CONFIRMADA; uma contagem dentro do limite não torna a situação válida. Esses são estados propositadamente inválidos, não operações permitidas. As regras de transição R7–R11 e o aspecto de preservação de vínculo de R4 serão analisados na unidade D.

O terceiro contraexemplo mostra a diferença central: PK, unicidade, referências e domínio podem estar corretos, e ainda assim a regra coletiva falhar. Não basta validar cada linha isoladamente.

## 7. Atividades de aplicação

Nove atividades autorais opcionais. Use S0, salvo indicação contrária. Cada alteração hipotética parte do estado original; não acumular casos.

### C1. Identificadores e nomes
P05 passa a ter o mesmo nome fictício de P01. Isso viola R1? E se P05 receber o identificador P01?
Pista: distinguir descrição de identidade.
Solução: nomes iguais são permitidos; IDs iguais violam unicidade da PK. A troca de descrição não cria automaticamente uma nova pessoa.

### C2. Chave composta
Um projetista propõe tornar id_participante único em Inscricao. Cite duas linhas de S0 que seriam indevidamente incompatíveis. Corrija a proposta.
Pista: uma pessoa pode participar de oficinas diferentes.
Solução: I01 e I04, ambas P01, seriam proibidas. Usar unicidade do par (id_participante,id_oficina), não do participante sozinho. Ambos obrigatórios.

### C3. Duplicidade sem ocupação
Acrescentar hipoteticamente I06,P03,O01,CANCELADA. Identifique a regra violada e calcule a ocupação resultante.
Pista: a inscrição cancelada permanece um vínculo.
Solução: viola R4 por repetir I03. O01 permanece com duas confirmadas e capacidade dois, logo R6 isoladamente permanece satisfeita.

### C4. Referência obrigatória
Compare I06,P05,O99,CANCELADA e I06,P05,NULL,CANCELADA. Qual regra falha em ambos e qual é a diferença?
Pista: alvo inexistente versus ausência.
Solução: ambos violam R3. O99 é referência sem alvo; NULL não fornece o vínculo obrigatório. Não corrigir criando oficina fictícia.

### C5. Contagem seletiva
Calcule C(O01), C(O02), C(O03) e o total de vínculos de cada oficina em S0. Explique por que contar todas as linhas de O01 dá uma conclusão incorreta sobre R6.
Pista: situação faz parte da seleção.
Solução: confirmadas 2,1,0; vínculos 3,1,0. Contar canceladas como vagas ocupadas produziria falsa violação em O01.

### C6. Contraexemplo isolado
Acrescente uma única linha hipotética que viole R6 em S0 sem violar unicidade, referências ou domínio. Especifique todos os quatro campos.
Pista: usar pessoa existente ainda sem vínculo com O01.
Solução: I06,P04,O01,CONFIRMADA. ID novo, par novo, referências existentes e situação válida; O01 teria três confirmadas para capacidade dois. R7 também impediria essa ação; o isolamento solicitado refere-se às regras de estado.

### C7. Mínimo e máximo
Um colega afirma que O03 é inválida por não possuir inscrições, porque Inscricao exige oficina obrigatória. Explique o erro e apresente uma regra hipotética que realmente tornaria essa ausência inválida.
Pista: ler a associação nos dois sentidos.
Solução: obrigatoriedade da referência em cada inscrição não exige inscrição em cada oficina. R1–R6 permitem O03 vazia. Uma política diferente poderia exigir pelo menos uma inscrição confirmada antes de publicar uma oficina; precisaria definir fase e mecanismo adicional.

### C8. Estado versus ação
O02 possui capacidade três e uma confirmação. Sua situação é FECHADA. R6 está satisfeita? Uma nova confirmação de P05 seria permitida segundo R7?
Pista: disponibilidade e abertura são condições distintas.
Solução: 1 <= 3, estado válido; 1 < 3, há vaga; entretanto R7 rejeita confirmação por fechamento. A confirmação anterior permanece válida.

### C9. Transferência: empréstimos de equipamentos
Em um domínio fictício separado, Emprestimo(id,exemplar_id,pessoa_id,situacao) possui PK e FKs obrigatórias, situação ATIVO ou DEVOLVIDO. A política permite vários empréstimos históricos do mesmo exemplar, mas no máximo um ATIVO. Construa um estado com dois registros de IDs diferentes, referências existentes e domínio válido que viole essa política. Formule a condição coletiva.
Pista: contar apenas ativos para cada exemplar.
Solução: supondo exemplar E1 e pessoas P1,P2 existentes, (L1,E1,P1,ATIVO) e (L2,E1,P2,ATIVO) violam a regra embora as chaves e domínios estejam corretos. Para todo exemplar, quantidade de empréstimos ATIVO <= 1. Não impor unicidade global de exemplar_id, pois eliminaria o histórico. Não se exige mecanismo SQL nesta etapa.

## 8. Síntese e continuidade

Identidade, domínio, referências e regras coletivas protegem propriedades distintas. Um conjunto válido precisa satisfazer todas as regras aplicáveis. Definir a contagem correta e o escopo é tão importante quanto escrever a condição. Estados propositadamente inválidos são ferramentas para testar a suficiência das garantias.

Na unidade D, começaremos com estados válidos e estudaremos quais operações podem transformá-los sem perder integridade, incluindo cancelamento, reativação, fechamento, redução e exclusão.

## Registro editorial

Reconsultados módulos604,605,606,607,608 e objetivos/estrutura de 204, além do plano. Recuperação: associações, cardinalidade, tuplas, chaves, referências e integridade. Complemento autoral: esquema de trabalho, contraexemplos isolados por propriedade, contagem seletiva por oficina e distinção entre validade do estado e autorização da ação. Nove exercícios próprios. O esquema com ID substituto e par alternativo é escolha editorial; não é a única solução. Não reabertas apostilas, não executados SQL ou Portugol. Verificação independente dos estados em JavaScript; não é teste de SGBD. Sem IDs de runtime ou alteração do banco transversal.
