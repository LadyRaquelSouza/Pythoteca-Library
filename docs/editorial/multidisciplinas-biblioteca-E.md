# Biblioteca de empréstimos — E. Consultas, relatórios e verificação

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas204,505,607,608,611,612; A–D. Etapa 7. Entrega escrita suficiente.

## Objetivos

- Formular consultas com unidade de contagem e identidade explícitas.
- Derivar disponibilidade, atraso e histórico por referência válida.
- Produzir relatório textual e proposta documental verificáveis.
- Relacionar resultados, critérios de teste e evidências sem prometer persistência.

## 1. Uma pergunta, uma unidade de contagem

As unidades A–D definiram regras, modelo, serviço Java e interface. Agora precisamos transformar o estado em informação sem alterar os fatos. A aula 204 fornece condições, 607 identidade e referências, 608 integridade e ausência, 611 dependências e reconstrução, 612 o domínio e testes; 505 trata documentos, mesclagem, proteção e distribuição. A ligação nova é uma consulta verificável que alimenta uma apresentação documental. Não repetir a modelagem inteira ou exigir SQL executado.

Antes de consultar, declarar a pergunta, a unidade contada, a origem, os filtros, os atributos apresentados e a ordem. Quantos exemplares existem? Quantos estão disponíveis? Quantos empréstimos foram registrados? Quantos leitores distintos têm ativo? São perguntas diferentes. Uma obra pode ter vários exemplares; um leitor pode ter vários eventos. Contar linhas de empréstimos não equivale a contar leitores ou exemplares. O conjunto base de cada consulta define quais fatos não podem desaparecer.

B01 utiliza estado atual da sessão, cadastro fixo, referência explícita igual ou posterior a todos os eventos. Não reconstruir fotografia histórica retroativa. O estado S0/S6 é identificado pelo rastro da unidade A, não pela data sozinha, pois operações diferentes podem ocorrer no mesmo dia. Não consultar relógio real nem presumir persistência.

## 2. Junção conceitual por identidade

Uma junção relaciona fatos de acordo com referências declaradas. Para cada empréstimo, seguir id_leitor até Leitor; id_exemplar até Exemplar; id_edicao do exemplar até Edicao; id_obra da edição até Obra. Cada FK obrigatória aponta para exatamente um alvo, portanto uma linha de empréstimo gera uma linha do relatório detalhado nesse caminho. Se referência não existir, o estado inicial é inválido conforme B; não inventar descrição ou descartar silenciosamente o evento.

Exemplo E1: leitor L1 (Leitor A), exemplar X2 (P002), edição D1 (Primeira), obra O1 (Atlas), retirada 2026-06-01, prevista 2026-06-09. E2 também pertence a O1, embora tenha exemplar X1 e leitor L2. X4 pertence à obra O2, de mesmo título. Juntar por título confundiria obras distintas; juntar por nome confundiria L1/L3. Não usar índice de combo como chave.

Projeção é escolher atributos relevantes sem mudar a identidade dos fatos. Filtrar é selecionar fatos que satisfazem condição. Ordenar por ID numérico crescente é política de apresentação determinística; não depender de ordem de inserção nem ordenar textos E10 antes de E2 quando se quer ordem numérica. Para contar todos os exemplares ou obras, partir de seus cadastros, mesmo sem empréstimos; partir somente dos eventos eliminaria X4/O2 sem histórico. Para resumir leitores, manter L3 com zero eventos em S0. Uma associação opcional sem evento não é um empréstimo fictício.

## 3. Filtros e estados derivados

Recuperar R7–R10 e P04 de A/B. Ativo: devolucao ausente. Encerrado: devolucao presente. Atrasado: ativo E prevista < referencia. Disponível: exemplar em_acervo E não existe ativo para aquele exemplar. Um exemplar baixado sem empréstimo continua indisponível. Se um estado inicial admissível tiver exemplar baixado com ativo, continua indisponível; as categorias de apresentação podem usar precedência baixado, emprestado, disponível, sem esconder o empréstimo no relatório de ativos. Não assumir que indisponíveis = ativos em qualquer estado; na fixture há um baixado sem ativo.

A consulta atual de atraso usa referência válida e não anterior ao último evento (P04/P05). Prevista igual à referência não é atraso. Devolução presente impede classificação de atraso atual, ainda que devolução tenha ocorrido depois da previsão. Atraso histórico seria outro indicador, não exigido. Ausência não é zero, texto vazio ou palavra NULL. Em futura leitura SQL, IS NULL testa ausência; comparação comum com NULL não equivale a booleano Java. Nesta unidade a condição é conceitual, não script de banco.

Exemplo resolvido: em S6, E3/E5 têm prevista 2026-06-17 e devolução ausente. Na referência 10/06 e 17/06, zero atrasados; em 18/06, ambos atrasados, sem mudança no histórico. Em S0, E1 atrasado em 10/06; E2 encerrado. Em S6, E1 encerrado apesar de devolução posterior à prevista. A referência de uma consulta pode avançar sem registrar operação; não confundir isso com data de evento. Se D confirma evento posterior à referência visual, ajustar a referência ao último evento antes do resumo e informar a mudança.

## 4. Consultas e contagens de referência

A API do serviço C fornece historico() como fotografia não modificável de objetos imutáveis, disponivel(id), atrasados(ref), resumo(ref), ultimoEvento() e estado(). O resumo retorna texto na ordem livres, ativos, atrasados, encerrados. Cadastro é privado; para esta atividade escrita, usar tabelas fixas de A para junções descritivas. Um adaptador didático opcional pode manter catálogo de apresentação fixo com IDs, conforme D; uma aplicação genérica exigiria projeções públicas adequadas, não acesso a campos privados. Não inventar métodos de consulta já implementados.

Pseudocódigo conceitual (não Java/SQL executável):
```text
validar referencia conforme P04
para cada exemplar em ordem de id:
  consultar se em acervo e sem ativo; emitir uma linha por exemplar
para cada emprestimo em ordem de id:
  localizar leitor, exemplar, edicao e obra pelas referencias
  classificar ativo/encerrado e atraso atual
  emitir uma linha por evento, preservando id
para cada obra em ordem de id:
  contar exemplares ligados por edicao; contar disponiveis
  contar eventos ligados a esses exemplares separadamente
para cada leitor em ordem de id:
  contar eventos e ativos por id_leitor, inclusive zero
```
Não mutar histórico durante consulta; ordenar cópia quando necessário, nunca ordenar internamente para alterar estado do serviço. Conferir igualdade de estado() antes/depois como oráculo didático dos campos variáveis. Valores totais S0 e S6 na referência 2026-06-10:

| Indicador | S0 | S6 |
|---|---:|---:|
| Obras | 2 | 2 |
| Edições | 3 | 3 |
| Exemplares | 4 | 4 |
| Leitores | 3 | 3 |
| Exemplares disponíveis | 2 | 1 |
| Exemplares indisponíveis | 2 | 3 |
| Empréstimos ativos | 1 | 2 |
| Atrasados atuais | 1 | 0 |
| Encerrados | 1 | 3 |
| Histórico de eventos | 2 | 5 |
| Leitores distintos com ativo | 1 | 2 |

Identidades: S0 disponíveis X1/X4, ativos E1, atrasado E1, encerrado E2; S6 disponível X4, ativos E3/E5, nenhum atrasado, encerrados E1/E2/E4. Disponíveis+indisponíveis=4; ativos+encerrados=total de eventos; atrasados<=ativos. Um evento ativo refere exatamente um exemplar e, por R8, cada exemplar tem no máximo um ativo. Não somar atrasados como categoria disjunta. Contar leitores distintos por ID, não nome: em S6 L1/L3 têm o mesmo nome e são dois leitores com ativo.

| Obra | Exemplares | Disponíveis S0/S6 | Eventos S0/S6 |
|---|---:|---|---|
| O1 Atlas | 3 | 1 / 0 | 2 / 5 |
| O2 Atlas | 1 | 1 / 1 | 0 / 0 |

| Leitor | Eventos S0/S6 | Ativos S0/S6 |
|---|---|---|
| L1 Leitor A | 1 / 3 | 1 / 1 |
| L2 Leitor B | 1 / 1 | 0 / 0 |
| L3 Leitor A | 0 / 1 | 0 / 1 |

A junção de S6 produz cinco linhas de eventos, todos da obra O1; não implica cinco exemplares. Se agrupar por título Atlas, obtém-se uma linha descritiva agregada, não duas obras individualizadas; o relatório B01 exige agrupamento por ID. As tabelas foram conferidas por simulação auxiliar de consulta em JavaScript sobre dados fixos S0/S6, não execução SQL nem novo teste Java.

## 5. Do resultado ao documento

A aula 505 distingue documento principal, fonte de dados, mesclagem, proteção, exportação e revisão. Aplicar isso a relatório textual da biblioteca, não automatizar Word ou enviar mensagens. O relatório é uma representação da consulta em um estado identificado, não o armazenamento do domínio. Deve declarar título, versão didática B01, estado S0/S6 ou identificação equivalente, data de referência, critérios, unidade de contagem, ordenação, dados fictícios, origem e limites.

Modelo resolvido de relatório S6, referência 2026-06-10, consulta atual da sessão em memória, ordenação numérica:
 
| Exemplar | Patrimônio | Obra | Situação apresentada |
|---|---|---|---|
| X1 | P001 | O1 Atlas | emprestado |
| X2 | P002 | O1 Atlas | emprestado |
| X3 | P003 | O1 Atlas | baixado |
| X4 | P004 | O2 Atlas | disponível |

| Evento | Leitor | Exemplar | Retirada | Prevista | Devolução | Estado |
|---|---|---|---|---|---|---|
| E1 | L1 | X2 | 01/06 | 09/06 | 10/06 | encerrado |
| E2 | L2 | X1 | 01/05 | 05/05 | 04/05 | encerrado |
| E3 | L3 | X1 | 10/06 | 17/06 | ausente | ativo |
| E4 | L1 | X2 | 10/06 | 10/06 | 10/06 | encerrado |
| E5 | L1 | X2 | 10/06 | 17/06 | ausente | ativo |

Todas as datas abreviadas pertencem a 2026; em relatório independente, preferir ISO completo ou legenda explícita. Total: 4 exemplares, 1 disponível, 2 ativos, 0 atrasados atuais, 3 encerrados, 5 eventos. Não usar somente cor para distinguir situação; apresentar rótulos textuais. Em documento paginado, conferir cabeçalhos, quebra de linhas, legibilidade e totais. Identificar seção sem resultados como "Nenhum empréstimo atrasado na referência", não deixar vazio ambíguo. Não adicionar CPF, endereço, telefone ou dado real.

A mesclagem conceitual de 505 pode gerar um aviso fictício por empréstimo atrasado: fonte selecionada tem uma linha por evento atrasado, campos id_emprestimo, id_leitor, id_exemplar, prevista e referencia; modelo textual "Empréstimo [id_emprestimo], exemplar [id_exemplar], previsão [prevista], referência [referencia]." Marcadores escritos são especificação, não campos reais do Word. S0 gera um aviso de E1; S6 em 10/06 gera zero avisos; não enviar, imprimir ou usar destinatários reais. Se a intenção fosse um aviso por leitor com vários atrasos, definir agregação distinta antes de mesclar. Conferir filtros e prévia, preservar documento editável e opcionalmente exportar PDF; PDF não garante proteção ou acessibilidade. A atividade escrita é suficiente, sem produzir arquivo ou executar aplicativo Office. Exportar relatório não torna o histórico do serviço persistente ou recuperável.

## 6. Laboratório escrito: verificação e rastreabilidade

Preparar consultas, relatório S0/S6 e matriz que identifique origem de cada resultado. Para cada caso declarar estado anterior, referência, pergunta/operação, resultado esperado, observação ou não executado, evidência e regra. Restaurar fixture em testes independentes; sequência de A mantém efeitos. Reutilizar serviço e verificações C, não duplicar fonte.

| ID | Cenário previsto | Critério |
|---|---|---|
| E-T01 | disponibilidade S0 | X1/X4; 2 |
| E-T02 | ativos/atrasados/encerrados S0 | E1/E1/E2 |
| E-T03 | disponibilidade S6 | X4; 1 |
| E-T04 | ativos/encerrados S6 | E3/E5 e E1/E2/E4 |
| E-T05 | referência S6 em 17/06 | zero atrasados |
| E-T06 | referência S6 em 18/06 | E3/E5 atrasados |
| E-T07 | referência S6 anterior a último evento | rejeitar consulta |
| E-T08 | previsão futura válida | não exigir referência >= previsão |
| E-T09 | exemplar baixado sem ativo | indisponível |
| E-T10 | E1 encerrado após previsão | não atrasado atualmente |
| E-T11 | junção por FKs em S6 | cinco linhas de eventos, todas O1 |
| E-T12 | título Atlas repetido | duas obras distintas por ID |
| E-T13 | L1/L3 com ativo em S6 | dois leitores distintos |
| E-T14 | O2 sem evento | manter 1 exemplar e zero eventos |
| E-T15 | L3 sem evento em S0 | manter zero no resumo por leitor |
| E-T16 | E1/E4/E5 mesmo par | contar três eventos |
| E-T17 | agrupamentos por obra | somas coerentes com totais |
| E-T18 | agrupamentos por leitor | somas coerentes com eventos/ativos |
| E-T19 | consulta sem mutação | estado() antes/depois idêntico |
| E-T20 | retirada rejeitada S2 | relatório S1 permanece válido para mesmo estado |
| E-T21 | confirmação de evento posterior à referência | ajustar referência conforme D |
| E-T22 | relatório vazio de atrasados S6 | mensagem explícita e zero |
| E-T23 | mesclagem fictícia por evento atrasado | 1 aviso S0, 0 S6 em 10/06 |
| E-T24 | revisão documental | origem, referência, unidades, legenda e privacidade |

As 24 linhas são cenários previstos, não testes automatizados novos. A simulação auxiliar conferiu listas, junções e contagens S0/S6 e atraso em 17/18 de junho; não verificou todos os cenários nem executou Word/SQL/Java. E-T01–06, E-T09, E-T16 e parte de E-T20 têm cobertura direta ou parcial nas 51 verificações de C; E-T07 tem rejeição de referência testada. E-T19 exige comparação específica de consulta, não afirmar que todo caminho de relatório foi testado pelo main C. E-T21, E-T23 e E-T24 são especificações de controlador/documento. Evidência recuperada do [CI D 46885936755](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46885936755), job 143476994145: OpenJDK 21.0.13.1, alvo 8, fonte B01 SHA-256 43303c73463a7b56992439bee33d0c967aca0511b8ac8a600215c812b8f284b7, 51 verificações B01 e 24/24 entradas Java aprovadas, R01 42/42. Não equivale a JVM 8 real ou execução de relatórios completos.

Oito critérios de entrega: pergunta/unidade de contagem; junções por IDs; filtros e referência; resultados S0/S6 coerentes; agrupamentos com zeros; relatório claro e privacidade; rastreabilidade e rejeição sem alteração; evidência e limites. Entrega escrita suficiente. A prática opcional pode reproduzir consultas existentes e preparar documento fictício em cópia autorizada, sem instalar ferramentas ou enviar arquivos.

## 7. Atividades de aplicação

### E1. Unidade
Cinco eventos de O1 em S6 significam cinco exemplares?
Pista: Contar fatos distintos.
Solução: Não; O1 tem três exemplares.

### E2. Junção
Qual caminho liga empréstimo a obra?
Pista: FKs.
Solução: Emprestimo→Exemplar→Edicao→Obra pelos IDs.

### E3. Identidade
Agrupar por Atlas preserva as duas obras individualmente?
Pista: R1.
Solução: Não; agrupar por id_obra.

### E4. Leitores
Quantos leitores distintos têm ativo em S6?
Pista: L1/L3.
Solução: Dois, mesmo nome.

### E5. Zeros
O2 sem eventos desaparece do relatório de acervo?
Pista: Conjunto base.
Solução: Não; partir de Obra/Exemplar.

### E6. Disponibilidade
X3 baixado sem ativo está disponível?
Pista: R10.
Solução: Não.

### E7. Atraso
Ativo com prevista igual à referência está atrasado?
Pista: Anterior estrita.
Solução: Não.

### E8. Encerrado
E1 devolvido após prevista conta como atrasado atual em S6?
Pista: Devolução presente.
Solução: Não.

### E9. Referência
Em S6, referência 18/06 resulta em quantos atrasados?
Pista: E3/E5.
Solução: Dois.

### E10. Cronologia
Referência anterior ao último evento é admitida?
Pista: P04.
Solução: Não.

### E11. Contagem
Ativos 2, encerrados 3, atrasados 0: total?
Pista: Categorias disjuntas.
Solução: 5 eventos.

### E12. Subconjunto
Ativos 1 e atrasados 1 em S0 significam dois ativos?
Pista: Atraso é subconjunto.
Solução: Não; um.

### E13. Ordem
Ordenar E10 e E2 como texto garante ordem numérica?
Pista: IDs.
Solução: Não; ordenar por valor numérico.

### E14. Consulta
Consultar relatório pode registrar empréstimo?
Pista: Sem mutação.
Solução: Não.

### E15. Mesclagem
Quantos avisos por evento atrasado em S0 na referência?
Pista: Filtro.
Solução: Um, E1.

### E16. Privacidade
É necessário CPF para relatório B01?
Pista: Minimização.
Solução: Não; apenas atributos do contrato.

### E17. Documento
PDF do relatório prova histórico persistido?
Pista: Representação versus armazenamento.
Solução: Não.

### E18. Evidência
CI headless aprovado demonstra mesclagem Word executada?
Pista: Escopo.
Solução: Não; relatório e mesclagem permanecem previstos.

## 8. Síntese e continuidade

Uma consulta preserva identidade, filtra fatos e projeta atributos para responder a pergunta definida. Um relatório precisa declarar unidade de contagem, estado, referência e origem. Atraso é subconjunto de ativos; histórico não desaparece após devolução. Dados de obras e leitores sem eventos devem permanecer quando a consulta parte desses cadastros. Documento é representação, não persistência.

Em F, reuniremos requisitos, modelo, objetos/operações, interface, consultas, testes e documentação no projeto integrador B01, com quatro entregas e rubrica. A escrita permanece suficiente. Java 8 curricular, teste real em JVM 8 e revisão futura Java/Swing preservados; SQL, JDBC, concorrência, automação documental e persistência fora do núcleo.

## Registro editorial

Reconsultados capítulos pertinentes de [204](../../modules/aula204.json), [505](../../modules/aula505.json), [607](../../modules/aula607.json), [608](../../modules/aula608.json), [611](../../modules/aula611.json) e [612](../../modules/aula612.json). Apostilas originais não reabertas. Consultas, agrupamentos, relatório, mesclagem fictícia e 24 cenários previstos são complementos autorais. Conferência auxiliar em JavaScript sobre S0/S6 e referências de atraso; não execução de Java, SQL ou Word nesta unidade. Evidência CI D recuperada; fonte C e validador preservados. Nenhum novo programa completo, arquivo exportado, envio, GUI, persistência, concorrência ou JVM 8 real. Java 8 curricular, contrato B01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
