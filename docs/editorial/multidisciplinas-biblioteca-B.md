# Biblioteca de empréstimos — B. Modelo relacional e integridade

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas607,608,610,611,612; A. Etapa 7. Entrega escrita suficiente.

## Objetivos

- Preservar entidades, fatos, cardinalidades e chaves do B01.
- Relacionar domínios e restrições às operações e testes.
- Justificar normalização e decomposição sob hipóteses explícitas.
- Distinguir integridade local, interlinha e de transição.

## 1. Dos fatos às relações

A unidade A especificou as operações e invariantes do B01. As aulas 607,608,610,611 e 612 fornecem identidade, integridade, transformação entre modelos e normalização. Nesta unidade, recuperamos o modelo de cinco entidades de 612 e avaliamos se ele preserva fatos permitidos e rejeita estados proibidos. A finalidade nova é associar cada restrição a operações e testes, não refazer toda a aula.

Uma relação descreve fatos de determinado tipo. Obra identifica o objeto intelectual; Edicao registra uma publicação; Exemplar identifica unidade física; Leitor identifica pessoa fictícia; Emprestimo registra evento temporal. Os nomes sem acentos são convenção do esquema, não regra universal de nomenclatura. Não misturar obra e exemplar: disponibilidade pertence ao exemplar físico e não diretamente ao título.

Considere O1 e O2 intituladas Atlas. A junção por título pode associar exemplares de obras diferentes; a identidade correta é id_obra. L1 e L3 chamados Leitor A também não devem ser fundidos. A aparência de unicidade em amostra pequena não estabelece chave. O modelo preserva cadastros sem empréstimos, edições sem exemplares e obras sem edições, mesmo se a fixture atual não tiver todos esses casos.

## 2. Cardinalidades e identidade do evento

A cardinalidade expressa as quantidades permitidas nas duas direções. Recuperar R1–R6 de A e 612.

| Associação | Origem para destino | Destino para origem | Mapeamento |
|---|---|---|---|
| Obra / Edicao | obra tem 0..N edições | edição tem 1 obra | Edicao.id_obra |
| Edicao / Exemplar | edição tem 0..N exemplares | exemplar tem 1 edição | Exemplar.id_edicao |
| Leitor / Emprestimo | leitor tem 0..N empréstimos | empréstimo tem 1 leitor | Emprestimo.id_leitor |
| Exemplar / Emprestimo | exemplar tem 0..N empréstimos históricos | empréstimo tem 1 exemplar | Emprestimo.id_exemplar |

Todas as FKs são obrigatórias e referenciam PK existente. A relação entre leitor e exemplar ao longo do tempo é muitos-para-muitos mediada por evento Emprestimo. As datas pertencem ao evento, não ao cadastro do leitor ou exemplar. Não substituir por uma lista de exemplares no leitor, nem por relacionamento 1:1 entre exemplar e empréstimo histórico.

Exemplo resolvido: em S6, E1, E4 e E5 referenciam L1/X2; E1 e E4 encerrados, E5 ativo. O par (id_leitor,id_exemplar) não identifica evento. Mesmo acrescentar retirada ao par não basta: E4 e E5 ocorrem no mesmo dia. O identificador próprio preserva eventos distintos sem inventar granularidade de horário. R8 limita o subconjunto sem devolução a um por exemplar, não a cardinalidade histórica. A regra não exige que exemplar algum tenha empréstimo.

## 3. Esquema lógico e dicionário

Esquema de referência preservado de 612:
```text
Obra(id_obra PK, titulo)
Edicao(id_edicao PK, id_obra FK, ano_publicacao, descricao_edicao)
Exemplar(id_exemplar PK, id_edicao FK, patrimonio AK, situacao)
Leitor(id_leitor PK, nome, ativo)
Emprestimo(id_emprestimo PK, id_leitor FK, id_exemplar FK,
           retirada, prevista, devolucao)
```
PK = chave primária, FK = chave estrangeira, AK = chave candidata alternativa. Edicao.id_obra aponta para Obra.id_obra; Exemplar.id_edicao para Edicao.id_edicao; as duas FKs de Emprestimo para suas respectivas PKs. Todos os IDs positivos e imutáveis por entidade; o novo ID de empréstimo deve estar livre. Para o laboratório Java, IDs de entrada estão no intervalo int positivo definido por P03.

| Atributos | Domínio lógico | Obrigatório |
|---|---|---|
| PKs e FKs | inteiro positivo; referência existente quando FK | sim |
| titulo, nome, descricao_edicao | texto não vazio | sim |
| patrimonio | texto não vazio, único, comparação exata | sim |
| ano_publicacao | inteiro 1..9999 ou ausente | não |
| situacao | em_acervo ou baixado | sim |
| Leitor.ativo | lógico verdadeiro/falso | sim |
| retirada, prevista | data válida, ano 0001..9999 | sim |
| devolucao | mesma data válida ou ausente | não |

Ausência de ano não é 0; ausência de devolução não é texto vazio, data fictícia ou string "NULL". No esquema lógico, datas são valores de data, não a forma de digitação. P03 e P04 definem formatos de entrada; converter e validar antes da operação. Uma FK obrigatória não é necessariamente única. O patrimônio é candidato alternativo porque a regra garante obrigatoriedade e unicidade, não porque seus exemplos começam com P. Título/nome não são candidatos; descrição e ano não têm unicidade declarada. Não exigir ISBN. Cadastro inicial fixo; não introduzir CRUD obrigatório.

## 4. Restrições e operações em camadas

Separar as condições de uma linha, de um conjunto e de uma transição entre estados. O modelo lógico especifica o que deve valer; uma implementação precisa demonstrar como mantém a regra. PK e FK não substituem verificação de negócio.

| Regra/política | Restrição | Local lógico de verificação |
|---|---|---|
| R1,R2,R3,R5; P01 | identidade e referência | PK, FK obrigatória; domínio e imutabilidade conforme contrato |
| R4,R6 | existência sem dependentes, repetição histórica | não exigir mínimo de dependentes ou unicidade do par |
| R7,P04 | datas existentes, obrigatoriedade e ordem local | domínio, condição entre atributos |
| R8 | no máximo um ativo por exemplar | conjunto de empréstimos sem devolução |
| R9,R10 | leitor ativo/exemplar em_acervo ao iniciar retirada | estado referenciado no momento da operação |
| R11,P02 | patrimônio único, obrigatório, domínios | chave alternativa e restrições de domínio |
| P03 | formato canônico de ID | entrada antes da conversão |
| P05 | cronologia global não decrescente | transição, último evento |
| P06,P07 | rejeição sem efeito, devolução preserva fatos, histórico não excluído | operação de domínio |
| P08 | agente único, sessão em memória | limite de implementação |

Exemplo de contraestado: adicionar E9 L3/X2 com retirada 2026-06-10 e prevista 2026-06-17 ao S0, sem devolução. ID novo, referências e datas válidas; viola R8 porque E1 já está ativo. Exemplo de transição inválida: retirar para L2/X4 em S0; FKs válidas, mas R9 impede retirada. Um cadastro inativo com empréstimo histórico é válido; não criar restrição que proíba toda referência a leitor inativo. A regra de iniciar retirada não pode ser inferida integralmente de uma fotografia do cadastro após mudanças futuras. Na sessão obrigatória os cadastros são fixos.

A retirada valida tudo antes de acrescentar evento; devolução altera apenas devolucao de evento ativo; rejeição não consome ID nem altera último evento. A data de referência da consulta não é armazenada em cada empréstimo. Ativo, disponibilidade e atraso são derivados conforme A. Nenhuma operação de exclusão histórica. O conjunto inicial deve satisfazer domínios, referências, identidade, datas e R8; não inferir a condição histórica de atividade do leitor na retirada a partir de seu cadastro atual.

## 5. Dependências funcionais e decomposição

Considere uma visão mista M que inclui todos os atributos dos cinco cadastros/eventos para cada empréstimo, usando nomes de atributos distintos quando necessário (por exemplo ativo_leitor e situacao_exemplar). Assumindo dados de cadastro atuais e uma linha por evento, as dependências básicas são:

- id_obra -> titulo.
- id_edicao -> id_obra, ano_publicacao, descricao_edicao.
- id_exemplar -> id_edicao, patrimonio, situacao; patrimonio -> id_exemplar (e, por transitividade, os demais atributos do exemplar).
- id_leitor -> nome, ativo.
- id_emprestimo -> id_leitor, id_exemplar, retirada, prevista, devolucao.

Na visão mista, id_emprestimo determina os demais dados através das referências. O nome do leitor depende de id_leitor, que não identifica todos os empréstimos; armazená-lo repetidamente em cada evento gera dependência transitiva inadequada. Sob as hipóteses declaradas, não se assume dependência adicional além das implicadas pelas acima. Nomes/títulos iguais refutam a inversão de suas dependências; o par leitor/exemplar e a data de retirada não identificam evento no S6.

1FN: valores dos domínios em cada posição, sem listas de empréstimos ou grupos de campos repetidos. 2FN: candidatas simples nas cinco relações e ausência assumida de dependências constantes do conjunto vazio; não há dependência parcial não trivial de atributo não primo. 3FN: cada determinante não trivial das dependências locais declaradas é superchave na relação correspondente, incluindo patrimônio de Exemplar. Portanto as cinco relações satisfazem 3FN sob as hipóteses, não por terem IDs automaticamente. Dependências entre relações através de referências não constituem violação de 3FN dentro de cada relação.

Decomposição ilustrativa da visão M: separar Obra pelo id_obra, Edicao pelo id_edicao, Exemplar pelo id_exemplar e Leitor pelo id_leitor, deixando Emprestimo. A cada separação o atributo comum determina a relação separada, satisfazendo o critério binário sem perda em relação às DFs, no modelo clássico com valores completos. A reconstrução da visão por junções de FKs obrigatórias preserva uma linha por evento válido, inclusive quando a devolução ou o ano estão ausentes: essas colunas não são chaves de junção. A prova de DFs usa hipóteses do modelo, não semântica de igualdade SQL com NULL. As cinco relações também admitem fatos independentes sem empréstimos, que a visão mista original não contém; não alegar recuperar esses cadastros por mera projeção de M. As DFs básicas ficam locais e sua implicação pode ser verificada nas relações separadas, mas as regras temporais/interentidades continuam adicionais. A normalização não substitui R8–R10.

Contraexemplo: juntar empréstimos a leitores por nome pode cruzar L1 e L3; juntar edições a obras por título cruza O1 e O2. A ligação correta utiliza IDs. Não armazenar nome/título histórico de retirada por inferência: o contrato usa cadastro atual fixo; preservar uma descrição no momento do evento seria requisito futuro específico.

## 6. Laboratório escrito: preservar fatos e rejeitar contraestados

Usar a fixture de A e restaurar S0 para cada cenário independente. Não executar SQL ou alterar cadastro real. Identificar a regra e a camada capaz de verificá-la; distinguir conjunto inicial inválido de operação rejeitada em conjunto válido. A tabela contém 18 cenários previstos.

| ID | Cenário | Resultado esperado |
|---|---|---|
| B-T01 | O1/O2 com mesmo título | válido, R1 |
| B-T02 | L1/L3 com mesmo nome | válido, identidade por ID |
| B-T03 | nova obra sem edição em conjunto hipotético | válido, R2; não é CRUD obrigatório |
| B-T04 | L3 sem empréstimo em S0 | válido, R4 |
| B-T05 | repetir id_exemplar em conjunto inicial | inválido, PK/P01 |
| B-T06 | repetir P001 em outro exemplar | inválido, R11 |
| B-T07 | patrimônio ausente ou vazio | inválido, R11/P02 |
| B-T08 | edição com id_obra inexistente | inválido, R2/FK |
| B-T09 | exemplar com id_edicao ausente | inválido, R3/FK obrigatória |
| B-T10 | empréstimo com leitor inexistente | inválido, R5/FK |
| B-T11 | ano de D2 ausente | válido, P02 |
| B-T12 | prevista anterior à retirada | inválido, R7 |
| B-T13 | E9 ativo de X2 adicionado a S0 | inválido, R8 apesar de PK/FKs válidas |
| B-T14 | retirada L2/X4 com datas/ID válidos | rejeitar sem efeito, R9 |
| B-T15 | retirada L1/X3 com datas/ID válidos | rejeitar sem efeito, R10 |
| B-T16 | E1/E4/E5 em S6, par repetido e datas iguais em E4/E5 | válido, R6/P05; apenas E5 ativo |
| B-T17 | devolver E1 sem apagar evento | válido, R7/P06/P07 |
| B-T18 | retirar em 2026-05-31 com outros requisitos válidos em S0 | rejeitar, P05 |

Uma futura implementação SQL pode usar PRIMARY KEY, REFERENCES, NOT NULL, UNIQUE e CHECK para parte das restrições; R8 exige mecanismo adicional sobre subconjunto ativo, como índice único parcial em SGBD que o ofereça, conforme leitura de 612. Não apresentar DDL incompleto como sistema pronto; nesta unidade basta especificação conceitual, sem SGBD escolhido ou concorrência testada. Regras de autorização de retirada e cronologia global exigem estratégia coordenada quando houver múltiplos agentes. Não alegar que um CHECK comum garante restrição interlinha. A comparação exata de patrimônio exigiria configurar semântica adequada de comparação/colação em implementação física; não presumir o comportamento de qualquer banco. Não introduzir restrição de unicidade sobre nome, título ou par leitor/exemplar.

Entregar esquema com PK/FK/AK, cardinalidades nas duas direções, dicionário, DFs e justificativa 3FN, matriz regra/camada, resultados previstos dos 18 cenários e justificativa de preservação histórica. Oito critérios: cinco entidades preservadas; cardinalidades corretas; identidade e referências; domínios e ausência; DFs/normalização sob hipóteses; regra de ativo separada da cardinalidade; operações e rejeições rastreáveis; limites de implementação declarados. Nenhuma ferramenta externa obrigatória.

## 7. Atividades de aplicação

### B1. Identidade
O1/O2 têm o mesmo título. Qual atributo deve identificar cada obra?
Pista: R1 e PK.
Solução: id_obra; título não é único.

### B2. Cardinalidade
Uma obra sem edição viola R2?
Pista: Mínimo na direção obra→edição.
Solução: Não; 0..N.

### B3. Referência
Uma edição pode apontar para duas obras no B01?
Pista: Direção inversa.
Solução: Não; exatamente uma obra.

### B4. FK
id_edicao em Exemplar deve ser único?
Pista: Vários exemplares por edição.
Solução: Não; obrigatório e referencial, mas pode repetir.

### B5. Alternativa
Que atributo além do ID identifica exemplar?
Pista: R11.
Solução: patrimonio, candidato obrigatório e único.

### B6. Ausência
Ano ausente deve ser representado por 0?
Pista: Domínio.
Solução: Não; ausência é distinta de zero.

### B7. Evento
O par leitor/exemplar identifica empréstimo?
Pista: R6, sequência S6.
Solução: Não; eventos podem repetir par.

### B8. Empate
Acrescentar data de retirada ao par distingue E4 e E5?
Pista: P05.
Solução: Não; ambos no mesmo dia. Usar ID próprio.

### B9. Subconjunto
R8 torna exemplar→empréstimo histórico 1:1?
Pista: Ativos versus histórico.
Solução: Não; 0..N históricos, máximo um ativo.

### B10. Contraestado
E9 novo e referências válidas para X2 ocupado é válido?
Pista: R8.
Solução: Não; duplicaria ativo.

### B11. Transição
Toda referência a leitor inativo deve ser proibida?
Pista: R9 versus histórico.
Solução: Não; proibir nova retirada, preservar fatos históricos.

### B12. Dependência
id_leitor determina nome. Nome determina ID?
Pista: L1/L3.
Solução: Não; nomes podem repetir.

### B13. Normalização
Copiar nome atual do leitor em toda linha de empréstimo é necessário?
Pista: Dependência transitiva.
Solução: Não; recuperar por ID na junção.

### B14. Junção
Juntar obra e edição pelo título é seguro?
Pista: Referência declarada.
Solução: Não; juntar id_obra, que distingue O1/O2.

### B15. 1FN
Guardar lista de IDs de empréstimos no cadastro de leitor substitui relação de eventos?
Pista: Domínio e grupos repetidos.
Solução: Não; conservar uma linha por evento e FKs.

### B16. 3FN
Ter PK garante automaticamente 3FN?
Pista: Determinantes não triviais.
Solução: Não; analisar DFs e candidatas.

### B17. Derivação
Criar coluna independente disponivel resolve R8?
Pista: Estado redundante.
Solução: Não; derivar de situação e ativos, garantir restrição sobre eventos.

### B18. Concorrência
PK/FK e teste sequencial garantem duas retiradas simultâneas seguras?
Pista: Regra interlinha e agente único.
Solução: Não; coordenação adicional fora do núcleo.

## 8. Síntese e continuidade

Modelar é preservar fatos, identidade e restrições. O esquema de B01 distingue cinco relações, guarda eventos históricos e calcula estados derivados. PK, FK e domínio protegem parte da integridade, mas não garantem sozinhos regras sobre vários registros, condições de início ou cronologia global. A análise de 3FN depende das DFs declaradas; decomposição sem perda e preservação de dependências não são a mesma propriedade.

Em C, converteremos essas regras em objetos, operações e resultados verificáveis, preservando o contrato de A/B e a ordem de validação que será ensinada antes de cobrar. Java 8 curricular permanece obrigatório como referência, com eventual exemplo headless condicionado à validação. SQL, persistência, JDBC, concorrência real e execução Swing interna não são requisitos desta etapa.

## Registro editorial

Reconsultados capítulos pertinentes de [607](../../modules/aula607.json), [608](../../modules/aula608.json), [610](../../modules/aula610.json), [611](../../modules/aula611.json) e [612](../../modules/aula612.json). Apostilas originais não reabertas. Esquema, cardinalidades e regras recuperados de 612/A; dicionário refinado pelas políticas B01, matriz de restrições, análise de DFs/decomposição e 18 cenários previstos são aprofundamentos autorais. Nenhum SQL, SGBD, Java completo ou concorrência executado. Java 8 curricular, contrato B01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
