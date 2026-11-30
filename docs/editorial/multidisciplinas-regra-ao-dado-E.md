# Da regra de negócio ao dado válido — E. Da regra ao mecanismo e ao teste

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas204 (condições e limites), 602 (revisão de requisitos), 603 (dicionário de dados), 606 (esquema e estado), 607 (chaves), 608 (integridade e operações); unidades B, C e D.
**Áreas:** Lógica de Programação e Modelagem de Dados. SQL apenas ilustrativo; resolução manual suficiente. Concorrência e transações são introduções conceituais, sem exigir implementação.

## Problema condutor

A interface de inscrições verifica se há vaga antes de enviar uma confirmação. Duas pessoas veem a última vaga livre. Ambas recebem autorização e enviam pedidos distintos. As duas inscrições possuem campos válidos, IDs diferentes e referências existentes. O resultado pode exceder a capacidade.

Onde a regra precisa ser protegida? Como demonstrar que a proteção é suficiente, em vez de apenas confiar na mensagem exibida?

## Objetivos

- Relacionar cada regra do contrato a condições, mecanismos e evidências de teste.
- Distinguir validação antecipada, garantia no armazenamento e controle de operações.
- Identificar limites de PK, FK, UNIQUE, NOT NULL e CHECK de linha.
- Rastrear uma intercalação de operações que invalida uma decisão antes correta.
- Distinguir atomicidade de isolamento e explicar a necessidade de coordenação.
- Elaborar testes discriminantes e testes de regressão com estado anterior e posterior.

## 1. Uma regra, várias responsabilidades

A aula602 apresenta os níveis conceitual, lógico e físico. A aula608 já alerta que regras coletivas podem exigir mecanismos adicionais e que o estado pode mudar entre consulta e atualização. Nesta unidade, sistematizamos essa relação.

A regra de negócio descreve o que deve ser verdadeiro. A validação antecipada evita tentativas sabidamente inadequadas e produz retorno útil. O mecanismo de garantia precisa impedir que um estado ou operação proibido seja efetivamente aceito pelos caminhos de escrita considerados. O teste procura evidência observável de que isso acontece.

Exemplo R2: capacidade inteira positiva obrigatória.
- Interface: detectar ausência, interpretar inteiro, rejeitar valor não positivo.
- Modelo: declarar domínio e obrigatoriedade.
- Armazenamento: tipo inteiro apropriado, NOT NULL e CHECK(capacidade > 0), conforme o SGBD escolhido.
- Teste: tentar inserir NULL, 0 e 1; verificar rejeição ou aceitação e o estado resultante, mantendo os demais requisitos satisfeitos.

Não confundir mensagem de erro com mecanismo de integridade. Uma interface pode impedir entrada inválida, mas outra via de gravação pode ignorá-la. Uma restrição persistente também não substitui uma interface que explique o problema adequadamente.

Garantia persistente pressupõe que os caminhos de escrita estejam sujeitos aos mecanismos definidos; não significa proteção contra qualquer alteração privilegiada, falha de hardware ou configuração incorreta.

## 2. Matriz de rastreabilidade R1–R11

Usaremos o esquema da unidade C, com id_inscricao como PK substituta e par participante–oficina como chave candidata alternativa obrigatória. Os mecanismos abaixo são propostas de projeto, não código implementado.

| Regra | Condição/validação de aplicação | Garantia a projetar | Evidência discriminante |
|---|---|---|---|
| R1 | IDs presentes; localizar ou gerar identidade válida | PK de Participante e Oficina; não impor unicidade ao nome | Dois nomes iguais permitidos; ID repetido rejeitado |
| R2 | Capacidade inteira positiva; situação ABERTA/FECHADA | Tipo apropriado, NOT NULL, CHECK de faixa e conjunto | NULL, 0 e situação PENDENTE rejeitados; capacidade 1 e situação válida permitidas |
| R3 | Participante e oficina existentes | FKs obrigatórias (FK + NOT NULL) | Referência inexistente e ausente rejeitadas |
| R4 | Localizar par antes de inserir; reativar vínculo cancelado | UNIQUE do par obrigatório; operação de reativação que preserve ID e par; PK de Inscricao | Segundo ID para mesmo par rejeitado; reativação mantém ID |
| R5 | Situação CONFIRMADA/CANCELADA | NOT NULL + CHECK de conjunto | PENDENTE e NULL rejeitados |
| R6 | Contar confirmadas por oficina; conferir capacidade | Mecanismo coordenado sobre conjunto e alterações relevantes | Terceira confirmação em capacidade 2 rejeitada mesmo com chaves válidas |
| R7 | Abertura, elegibilidade e vaga antes de confirmar | Operação coordenada que valide estado atual; impedir gravação por caminhos que ignorem contrato | Oficina fechada com vaga rejeita nova confirmação e mantém antigas |
| R8 | Vínculo existe e está confirmado | Transição controlada que preserve identidade e altere situação | Cancelar uma vez libera vaga; cancelar novamente rejeita sem mudança |
| R9 | Novo inteiro positivo, menor que atual e >= confirmadas | Validação de domínio e alteração coordenada com contagem | Igual à ocupação permite redução; abaixo rejeita |
| R10 | Alvo existente e sem qualquer vínculo | FK com política de exclusão impeditiva apropriada; operação não apaga vínculos para contornar regra | Exclusão de participante com inscrição cancelada rejeitada |
| R11 | Validar antes de alterar; não anunciar sucesso prematuro | Delimitar operação e tratar falha de modo que efeitos de tentativa rejeitada não sejam confirmados | Comparar dados completos antes e depois de rejeição |

R1–R6 incluem condições de estado, e R4 também exige preservação do vínculo na transição. R7–R11 incluem comportamento de operações. A matriz não reduz uma regra inteira a uma única expressão SQL. R6 precisa ser protegida tanto ao confirmar quanto ao reduzir capacidade. R7 precisa considerar também fechamento concorrente. R10 não é satisfeita se uma operação apagar primeiro as inscrições e depois excluir o alvo.

A rastreabilidade funciona nos dois sentidos: uma regra sem mecanismo ou teste indica lacuna; um teste ou restrição sem regra associada pode revelar requisito não documentado ou imposição desnecessária. Um teste pode verificar várias regras, mas deve indicar quais são suas evidências.

## 3. Limites das restrições de linha

As restrições estudadas nas aulas603,607,608 podem representar aspectos importantes do esquema. Fragmentos ilustrativos, não um script completo:

```sql
capacidade INTEGER NOT NULL CHECK (capacidade > 0)
```

```sql
UNIQUE (id_participante, id_oficina)
```

Na segunda expressão, as colunas já devem ser obrigatórias e possuir as FKs correspondentes. A unicidade do par não exige unicidade de cada coluna isoladamente.

Esses mecanismos não determinam quantas outras inscrições confirmadas existem. Uma restrição CHECK que compara valores de uma única linha não protege por si só a contagem de um conjunto de registros. Não apresentar uma subconsulta dentro de CHECK como solução portátil; o suporte e as garantias variam entre SGBDs.

A garantia de R6 depende de uma estratégia capaz de examinar e modificar o estado relevante de maneira coordenada. Podemos especificar a necessidade sem escolher ainda índices, procedimentos, bloqueios ou nível de isolamento.

## 4. A última vaga: quando o estado muda entre leitura e escrita

Cenário independente de S0: O10 está ABERTA, capacidade 2. Participantes P10, P11 e P12 existem. Existe apenas I10, P10/O10, CONFIRMADA. P11 e P12 não têm vínculo com O10. Há uma vaga livre.

Duas operações A e B pretendem confirmar P11 e P12, com IDs distintos I11 e I12. Ambas usam a decisão observada anteriormente, sem coordenação adicional.

| Passo | Operação | Acontecimento | Confirmadas efetivamente gravadas |
|---|---|---|---:|
| 0 | — | Estado inicial | 1 |
| 1 | A | Consulta: 1 < 2, há vaga | 1 |
| 2 | B | Consulta: 1 < 2, há vaga | 1 |
| 3 | A | Grava I11 confirmada | 2 |
| 4 | B | Grava I12 usando decisão antiga | 3 |

A regra R6 falha. Não há duplicidade de PK nem do par; as referências e situações são válidas. O erro está em usar uma observação que deixou de representar o estado no qual o efeito será aplicado.

Em um modelo coordenado ideal, as decisões conflitantes são tratadas como se uma operação completa precedesse a outra. Se A concluir primeiro, B deve considerar duas confirmações e rejeitar por lotação. Se B concluir primeiro, A é rejeitada. O contrato não escolhe quem ganha a vaga; desempate permanece fora do núcleo.

Também é possível haver uma tentativa abortada e posteriormente reavaliada, dependendo da implementação. Não confundir essa descrição abstrata com garantia automática de uma tecnologia específica.

## 5. Atomicidade não é isolamento

A aula608 apresenta a transação como agrupamento de operações. Aqui introduzimos duas propriedades distintas.

**Atomicidade:** os efeitos persistentes de uma transação são confirmados como unidade ou não são confirmados. Se uma operação precisa realizar duas alterações de dados, uma falha após a primeira não deve deixar metade da operação confirmada. Isso não significa que toda mensagem, impressão ou efeito externo seja automaticamente desfeito.

**Isolamento:** trata da interferência entre transações concorrentes, isto é, quais efeitos e estados podem ser observados quando operações se sobrepõem. Diferentes níveis e estratégias oferecem garantias diferentes.

A execução de cada confirmação da seção 4 poderia ser atômica e ainda assim permitir o excesso de capacidade se as duas decisões fossem baseadas em leituras incompatíveis com a garantia necessária. Portanto, agrupar instruções em uma transação não basta, por si só, para demonstrar R6.

Para o modelo conceitual das oficinas, exigimos que decisões conflitantes sobre a mesma capacidade sejam coordenadas, com uma garantia equivalente à avaliação sucessiva das operações relevantes sobre estado válido. A mesma preocupação vale para confirmar enquanto outra ação fecha ou reduz a capacidade da oficina. Não prescrever implementação específica nesta unidade; estudar transações, isolamento, bloqueios e tratamento de conflitos em extensão futura.

## 6. Projetar testes que revelem defeitos

Uma ficha de teste deve incluir ID, regra associada, estado inicial, ação ou entrada, resultado esperado, estado posterior esperado e evidência observada quando efetivamente executada. Antes de executar, resultado esperado é hipótese verificável, não resultado observado.

Reutilize S0 das unidades C e D: O01 aberta, capacidade 2, I01/P01 e I02/P02 confirmadas, I03/P03 cancelada; O02 fechada, capacidade 3, I04/P01 confirmada; O03 aberta, capacidade 1, sem vínculo. P01–P05 existentes. Cada teste abaixo é independente.

| Teste | Regras | Ação | Resultado esperado |
|---|---|---|---|
| T01 | R4,R6,R7,R11 | Reativar I03 em O01 | Rejeitar; I03 permanece cancelada; nenhuma linha muda |
| T02 | R7,R11 | Confirmar P04/O02 | Rejeitar por fechamento, mesmo com vaga; sem novo vínculo |
| T03 | R4,R8 | Cancelar I02 | Aceitar; I02 preserva ID e par, passa a CANCELADA; O01 fica 1/2 |
| T04 | R3,R10,R11 | Excluir P03 | Rejeitar, I03 cancelada continua referenciando P03 |
| T05 | R9,R11 | Reduzir O02 de 3 para 1 | Aceitar, uma confirmação preservada; capacidade passa a 1 |
| T06 | R9,R11 | Reduzir O01 de 2 para 1 | Rejeitar; capacidade e vínculos permanecem |
| T07 | R3,R11 | Confirmar P99/O03 | Rejeitar; cadastro e inscrições inalterados |

T02 distingue uma implementação que verifica abertura de outra que verifica apenas vaga, assumindo que as demais condições são implementadas. T04 distingue uma exclusão que considera todo vínculo de outra que considera apenas confirmadas. T06 distingue validação de positividade de validação contextual.

Testes de regressão repetem casos relevantes após uma mudança de implementação para detectar retorno de defeitos anteriormente corrigidos. Não demonstram ausência de todos os defeitos. Testes de concorrência exigiriam observar resultados de operações sobrepostas em ambiente apropriado; o rastreamento em papel da seção 4 apenas demonstra uma sequência possível no modelo desprotegido.

Em rejeições, comparar todas as informações de domínio afetáveis, não apenas ocupação e mensagem. Uma operação pode manter a mesma contagem e ainda trocar um ID indevidamente.

## 7. Atividades de aplicação

Nove atividades autorais opcionais, com cenários independentes salvo indicação contrária.

### E1. Regra sem garantia
Uma interface rejeita situação PENDENTE, mas uma importação fictícia pode gravá-la diretamente. Identifique a regra, a lacuna e um teste.
Pista: a proteção precisa alcançar os caminhos de escrita.
Solução: R5; validar também no armazenamento por domínio/NOT NULL/CHECK apropriados. Testar importação PENDENTE com demais dados válidos, esperando rejeição e ausência da linha. Não basta repetir teste da tela.

### E2. Restrição sem requisito
Um projetista torna nome de participante UNIQUE porque todos os nomes de S0 são diferentes. A matriz justificaria essa restrição?
Pista: amostra não define identidade.
Solução: R1 exige unicidade do ID, não do nome. Dois participantes de IDs distintos com mesmo nome são contraexemplo de restrição excessiva; o teste deve permitir ambos, mantendo demais requisitos.

### E3. Última vaga
No cenário O10 da seção 4, inverta a ordem de gravação de A e B sem alterar as duas leituras iniciais. Trace contagens e explique se o problema desaparece.
Pista: as duas decisões continuam baseadas na mesma observação.
Solução: ambas leem 1; B grava, total 2; A grava, total 3. A troca de ordem das escritas não resolve a falta de coordenação.

### E4. Atomicidade ou isolamento?
Compare: (a) operação fictícia precisa alterar duas informações, mas uma falha deixa somente a primeira confirmada; (b) duas operações completas ocupam a mesma última vaga por leituras anteriores. Qual propriedade está principalmente em questão em cada caso?
Pista: falha parcial versus interferência entre operações.
Solução: a atomicidade em (a); isolamento/coordenação adequada em (b). Atomicidade de cada operação isoladamente não garante proteção contra a intercalação de (b).

### E5. Fechamento concorrente
O10 aberta, uma vaga. A lê abertura e disponibilidade. B conclui o fechamento de O10 antes da gravação da confirmação de A. A grava usando decisão antiga, sem nova verificação nem coordenação. Considere a política deste exemplo, em que o fechamento efetivado impede novas confirmações. Qual regra de transição falha? A contagem pode continuar válida?
Pista: estado permitido e ação permitida são diferentes.
Solução: R7 falha, pois a confirmação ocorre após fechamento no rastreamento proposto; R6 pode permanecer válida (duas confirmadas, capacidade dois). Coordenar confirmação e fechamento; não inferir violação apenas olhando o estado final fechado.

### E6. Teste que observa pouco
Em S0, cancelar I02 produz mensagem de sucesso e ocupação 1/2, mas o programa exclui I02. O teste passou?
Pista: contagem correta não basta.
Solução: não; R4 e R8 exigem vínculo preservado e situação CANCELADA. Conferir existência, ID, par, situação e demais dados. A contagem não distingue exclusão de cancelamento.

### E7. Redução e confirmação
Cenário O10 inicial: capacidade 2, uma confirmação. A pretende reduzir para 1; B pretende confirmar P11. Ambas consultam o estado inicial e consideram suas ações permitidas. Se ambas aplicarem os efeitos sem revalidar de forma coordenada, qual resultado pode surgir? Descreva dois resultados coordenados possíveis.
Pista: proteger a contagem em ambas as operações.
Solução: capacidade 1 e duas confirmadas, violando R6. Se redução preceder confirmação, capacidade 1 e uma confirmada; confirmação rejeitada. Se confirmação preceder redução, capacidade 2 e duas confirmadas; redução rejeitada. Não definir desempate.

### E8. Matriz e regressão
Após corrigir um defeito que apagava inscrições canceladas ao excluir participantes, proponha dois testes independentes em S0 que verifiquem a correção sem impedir exclusões legítimas.
Pista: teste negativo e positivo.
Solução: excluir P03 rejeita e preserva I03; excluir P05 aceita e remove apenas P05, pois não há vínculos. R10 e R11; comparar estado completo. Repetir após mudanças na política de exclusão.

### E9. Transferência para outro domínio
Uma sala de estudo possui capacidade 4, já três reservas confirmadas para uma sessão. Cada pedido individual tem quantidade inteira positiva. Dois pedidos independentes de uma vaga consultam simultaneamente o mesmo total. Proponha regra coletiva, validação antecipada, garantia conceitual e teste.
Pista: a soma dos pedidos confirmados na sessão, não apenas o domínio de cada quantidade.
Solução: total de vagas reservadas confirmadas por sessão <= capacidade; validar quantidade positiva e disponibilidade observada; coordenar decisões conflitantes por sessão, sem depender de observação antiga. Teste com dois pedidos de uma vaga e estado inicial 3/4: no modelo coordenado, no máximo um é aceito; se uma das tentativas concluir com sucesso, o total final será 4, e a outra será rejeitada ou reavaliada sem exceder capacidade. Não escolher SGBD ou mecanismo específico sem requisitos.

## 8. Síntese e continuidade

Uma regra precisa ser compreendida, representada, protegida e testada. A matriz estabelece conexão rastreável entre essas tarefas. Restrições declarativas protegem propriedades específicas; decisões que dependem de múltiplos registros ou momentos precisam de estratégias adicionais. Atomicidade e isolamento não são sinônimos.

Na unidade F, o projeto integrador reunirá contrato, esquema, decisões, rastreamentos e testes em uma variante do cenário, sem exigir código executável. Depois, a trilha inteira será auditada.

## Registro editorial

Reconsultados capítulos das aulas204,602,603,606,607,608, unidade D e plano. Recuperação: condições, modelos, chaves, restrições, operações e introdução a transações. Complemento autoral: matriz R1–R11, distinção entre camadas de garantia, intercalações, separação atomicidade/isolamento, testes discriminantes e regressão. Nove exercícios próprios. Conferência dos rastreamentos em JavaScript; não executado SQL, Portugol ou teste de concorrência em SGBD. Não reabertas apostilas originais. Sem IDs de runtime ou alterações de manifesto.
