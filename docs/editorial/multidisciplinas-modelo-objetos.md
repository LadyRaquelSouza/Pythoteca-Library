# Do modelo aos objetos — plano curricular

Registro: 01/12/2026. Décima iniciativa da carteira principal, subtrilha autônoma. CI da auditoria da nona aprovada (46674253528), incorporada à main. Estado: unidades A–F auditadas; CI de consolidação pendente. Complemento editorial fora dos manifestos distribuídos.

## Problema condutor

Como preservar os fatos e regras de um domínio ao representá-lo em um modelo conceitual, em objetos Java e em um esquema relacional? Não há correspondência automática entre entidade, classe, tabela, objeto, linha, chave ou referência. A escolha depende do significado, das operações e das restrições. A trilha é independente das Multidisciplinas anteriores.

## Bases e fronteiras

Reconsultados objetivos e títulos de 303,308,603–610 e trechos pertinentes sobre referências, encapsulamento, atributos, associações, cardinalidades, identidade, chaves, transformação e persistência. Acrescentadas 606 e 608 às bases iniciais da carteira por sua contribuição relacional e de integridade. Apostilas originais não reabertas. Antes de escrever cada unidade, recuperar integralmente capítulos pertinentes.

303: classes, instâncias, campos, construtores, referências, métodos e encapsulamento; 308: formulário não equivale a modelo nem persistência; 603: entidade/ocorrência, atributos, domínio e identificação; 604: associações, papéis, atributos do vínculo, UML aplicada aos dados; 605: mínimos, máximos, direção e escopo temporal; 606: relações, tuplas, esquemas e estados; 607: chaves, unicidade, minimalidade e referências; 608: integridade e exclusões; 609: dependência, especialização e alternativas; 610: transformação e preservação dos fatos.

Coleções Java, comparação por identificador, registros de objetos, métodos de associação e testes de consistência são aprofundamentos autorais. Ensinar antes de cobrar. Não exigir ORM, JPA, SQL executável, banco instalado, Swing, herança em Java, interfaces, streams, equals/hashCode customizados, concorrência ou outra Multidisciplina. Java 8 opcional; pseudocódigo, diagramas e tabelas são suficientes. Não assumir que a classe seja tabela, que referência Java seja endereço físico observável, que null seja SQL NULL com as mesmas regras, que GC represente exclusão de entidade ou que composição UML resulte automaticamente em cascade. Não tratar listas como imposição automática de cardinalidade, unicidade ou integridade.

## Progressão

| Unidade | Bases diretas | Dependências internas | Etapa |
|---|---|---|---|
| A. Entidades, classes e instâncias | 603,303 | Nenhuma | 4 |
| B. Identidade e referências | 603,303,607 | A | 5 |
| C. Associações e cardinalidades | 604,605,303 | A | 4 |
| D. Objetos que representam vínculos | 604,605,606,607,303 | B,C | 5 |
| E. Integridade e alternativas de representação | 303,308,608,609,610 | B,C,D | 6 |
| F. Projeto integrador M01 | 303,308,603–610 | A–E | 6 |

Percurso reconsultado: 603 posição 12 etapa 2; 604/605 posições 19/20 etapa 3; 303 posição 27 etapa 4; 606/607/608 posições 33–35 etapa 5; 308 posição 36, 609/610 posições 39/40 etapa 6. C pode ser estudada antes de B, sem exigir chaves relacionais; ordem editorial A–F mantém continuidade. Dependências pedagógicas, não bloqueios de consulta.

## Contrato de referência M01 — oficina de projetos fictícia

Cenário autoral, sem dados reais: uma oficina reúne participantes em projetos de estudo. O recorte é um cadastro em memória de vínculos atuais, não gerenciamento de empréstimos, persistência ou histórico. Isso evita antecipar o projeto Biblioteca de empréstimos.

Participante: identificador inteiro positivo imutável e nome não vazio após remoção de espaços nas extremidades (trim no exemplo Java). Projeto: identificador inteiro positivo imutável, título não vazio após trim e capacidade inteira 1–3. Participacao: vínculo entre exatamente um participante e um projeto cadastrados, com função de COLABORADOR ou COORDENADOR. Cada participante pode ter zero a muitas participações; cada projeto tem de zero a sua capacidade de participações. No máximo um coordenador por projeto; não há obrigação de existir coordenador. Um par (idParticipante,idProjeto) aparece no máximo uma vez no estado atual, independentemente da função. Nomes e títulos podem repetir. IDs são únicos dentro de cada categoria, não necessariamente entre categorias. Não registrar histórico de retiradas/reingressos: retirar encerra o vínculo atual; reingressar pode criar outro objeto com o mesmo par, sem conservar evento anterior.

Operações: cadastrar participante/projeto; associar par com função válida; retirar associação existente; excluir participante/projeto somente se existir e não tiver participações; consultar por identificador e listar vínculos. Cadastro duplicado, entrada inválida, referência inexistente, par repetido, capacidade excedida, segundo coordenador e exclusão referenciada rejeitam sem alterar estado. Retirada inexistente rejeita. Sem mudança de função, capacidade ou identificador nesta versão. Não exigir mínimo de participantes ou coordenador. Operações são sequenciais; não alegar atomicidade concorrente.

Representação Java de referência: classes Participante, Projeto e Participacao, campos imutáveis; CadastroOficina é classe de serviço/registro, não entidade de negócio nem tabela obrigatória. ArrayList para três coleções privadas; busca por IDs com laço; cadastrar antes de associar; Participacao referencia objetos canônicos recuperados do registro, não objetos arbitrários com mesmo ID; lista de vínculos é fonte única para contagens e consultas nos dois sentidos. Não manter coleções bidirecionais redundantes. Retornar cópia das coleções quando necessário (cópia superficial suficiente porque objetos de dados são imutáveis no recorte). Ensinar coleção genérica, laço e enum ou constantes antes do exemplo. Não expor mutabilidade que permita contornar guardas. Comparar IDs numéricos para identidade de negócio; == de objetos compara referências; String.equals compara conteúdo. Objetos distintos com mesmo ID podem representar a mesma identidade de negócio fora de um registro; dentro do registro duplicidade é proibida.

Representação relacional de referência (notação de esquema, sem DDL obrigatório):
- PARTICIPANTE(id PK, nome obrigatório)
- PROJETO(id PK, titulo obrigatório, capacidade obrigatória 1–3)
- PARTICIPACAO(id_participante PK/FK, id_projeto PK/FK, funcao obrigatória): PK composta pelo par; FK para respectivas relações.
Domínios de ID positivo, nome/título não vazios, função enumerada. Exclusão restrita quando referenciada. FK e PK composta não bastam para impor capacidade por projeto ou máximo de coordenadores; restrições adicionais exigem estratégia adequada ao SGBD, não implementada aqui. Não declarar esquema automaticamente executável ou equivalente ao código. Representação conceitual: Participante 0..* — Participacao — 0..* Projeto, com cada Participacao ligada a exatamente um de cada; limite de capacidade 1–3 por projeto explicitado como regra dependente de atributo e máximo um coordenador separado. Não confundir multiplicidade 0..3 global com a capacidade individual.

Exemplo de referência: P1 e P2 com nome Lia, P3 Nilo; J1 e J2 com título Oficina, capacidades 2 e 1. Associar P1/J1 COORDENADOR, P2/J1 COLABORADOR, P1/J2 COLABORADOR. Rejeitar P3/J1 por capacidade; P2/J2 por capacidade; P1/J1 repetido. Retirar P2/J1 e tentar P3/J1 COORDENADOR (rejeitar segundo coordenador), depois COLABORADOR (aceitar). Excluir P1 ou J1 rejeita enquanto referenciados. Retirar P1/J2 e excluir J2 aceita. Os nomes repetidos não implicam duplicidade de identidade.

## Direção de produção

### A. Entidades, classes e instâncias
Recuperar 603,303. Separar entidade/ocorrência, classe/instância, atributo/valor, campo/método. Distinguir dados simples, compostos, multivalorados e derivados, conforme requisitos; domínio não equivale a tipo. Classe de serviço ou componente Swing pode não representar entidade. Exemplo de duas pessoas com mesmo nome e IDs diferentes; evitar antecipar chaves formais. Construtores e encapsulamento, validação de domínio com exemplos pequenos; Java opcional e rastreamento escrito.

### B. Identidade e referências
Recuperar 603,303,607. Identidade de negócio versus identidade de objeto, aliases, new, null, == e equals de String; não depender de equals sobrescrito nem hashCode. Chaves candidatas, PK e FK não são referências Java. Ensinar registro canônico, busca por ID, duplicidade, nomes repetidos e IDs por categoria; coleção ArrayList e laço simples como aprofundamento. Verificar duas instâncias independentes e duas referências ao mesmo objeto. Não presumir persistência.

### C. Associações e cardinalidades
Recuperar 604,605,303. Ler regras nos dois sentidos, mínimo/máximo, 1:1, 1:N, N:M, associação opcional/obrigatória, papéis e notações com legenda. Referência simples e coleção são escolhas de representação, não garantias; null não garante participação opcional válida. Limite dependente de atributo, restrições temporais, consulta inversa por varredura e risco de duplicar coleções. Não exigir B nem chaves relacionais para esta unidade.

### D. Objetos que representam vínculos
Recuperar 604,605,606,607,303. Função é atributo da participação, não do participante; par identifica vínculo somente sob regra de unicidade atual. Classe Participacao, referências canônicas, coleção única, projeção nos dois sentidos; comparação com relação associativa. Contrastar histórico e estado atual; se reingresso for histórico, par não basta. Ternário como exemplo de perda de informação ao decompor sem justificativa, sem implementação obrigatória.

### E. Integridade e alternativas de representação
Recuperar 303,308,608,609,610. Validar antes de modificar, exclusão restrita, invariantes e testes de contraexemplo. Dependência de existência não equivale à vida de objeto Java; entidade fraca e identificador parcial, especializações totais/parciais e exclusivas/compartilhadas, papéis versus atributo e herança como possibilidade, não obrigação. Comparar referências e FK, coleção e relação associativa, atributos derivados e redundância. Não exigir código de herança ou SQL; demonstrar restrições não garantidas apenas por PK/FK. Salvar em formulário não é persistir.

### F. Projeto integrador M01
Quatro entregas: contrato e modelo conceitual com legenda; esquema relacional e restrições explícitas; modelo de objetos/pseudocódigo ou Java 8 opcional; relatório de testes. Código de referência independente de interface, com cadastro e vínculos, consultas, rejeições sem mutação e cópias de coleções. Testar nomes/títulos repetidos, IDs por categoria, entradas inválidas, referências inexistentes, par repetido, capacidade, coordenador, retirada, exclusão referenciada, reingresso, consultas inversas e isolamento de registros. Oráculo independente sobre pequeno domínio finito e sequências representativas; registrar exatamente limites, versão e comandos se executar Java. Não alegar teste de SGBD sem execução. Auditoria integral ao final.

## Critérios editoriais

Objetivos, recuperação breve, exemplos resolvidos, atividades com pistas e soluções, síntese, fontes e limites. Manter conteúdo acadêmico e aprofundamento autoral distintos; diagramas com legenda e alternativa textual. Não duplicar superficialmente conteúdos anteriores nem antecipar Biblioteca de empréstimos. Não modificar módulos, manifesto, catálogo, banco transversal ou runtime. Próxima produção A. CI do planejamento pendente.

Conferência preliminar em JavaScript: 60 combinações de tentativa de associação em 15 configurações admissíveis de capacidade, ocupação e coordenadores; as transições autorizadas preservaram os limites. Não inclui referência inexistente, cadastro, retirada, exclusão ou implementação Java; não é prova de equivalência relacional.

CI do planejamento aprovada (46675311295). Unidade A produzida: [Entidades, classes e instâncias](multidisciplinas-modelo-objetos-A.md), oito capítulos, 15 atividades, dicionário parcial M01 e exemplo Java opcional. 100 comparações de domínio amostral em JavaScript; execução Java ainda não confirmada. CI pendente. Próxima produção: B, Identidade e referências.

CI da unidade A aprovada (46675813775). Unidade B produzida: [Identidade e referências](multidisciplinas-modelo-objetos-B.md), oito capítulos, 16 atividades, registro canônico e exemplo IdentidadeM01. 96 comparações amostrais de busca/cadastro em JavaScript; 19 verificações Java previstas, execução ainda não confirmada. CI pendente. Próxima produção C, Associações e cardinalidades.

CI da unidade B aprovada (46676645502). Unidade C produzida: [Associações e cardinalidades](multidisciplinas-modelo-objetos-C.md), oito capítulos, 16 atividades, leitura ER/UML, referências, coleções e limites M01. 160 comparações JavaScript sobre 16 subconjuntos de vínculos. Fragmento Java para leitura, não compilado. CI pendente. Próxima produção: D.

CI da unidade C aprovada (46677440523). Unidade D produzida: [Objetos que representam vínculos](multidisciplinas-modelo-objetos-D.md), oito capítulos, 16 atividades, funções, pares, referências canônicas, histórico e ternários. 774 comparações JavaScript sobre 43 configurações admissíveis; fragmentos Java não compilados. CI pendente. Próxima produção E.

CI da unidade D aprovada (46718175320). Unidade E produzida: [Integridade e alternativas de representação](multidisciplinas-modelo-objetos-E.md), oito capítulos, 17 atividades, exclusões, entidades fracas, especializações e preservação. 580 comparações JavaScript de exclusão referencial e especialização. Sem execução Java ou SQL. CI pendente. Próxima produção F.

CI da unidade E aprovada (46720490842). Unidade F produzida: [Projeto integrador M01](multidisciplinas-modelo-objetos-F.md), oito capítulos, quatro entregas, modelo conceitual, esquema relacional, código Java e testes reproduzíveis. Execução Java ainda não confirmada; sem SGBD. CI pendente. Próxima etapa: auditoria integral A–F.

CI da unidade F aprovada (46721084817). [Auditoria editorial](multidisciplinas-modelo-objetos-auditoria.md): 48 capítulos, 80 atividades, um projeto; 102 verificações estruturais e 5816 verificações Java (incluindo oito chamadas previstas) confirmadas por extração direta no CI 46724744024. Sem JVM 8 ou SGBD. Próxima prioridade: Do arquivo ao dado persistente.

[Validação transversal Java](multidisciplinas-validacao-java.md): evidência reproduzível substitui afirmações anteriores de execução local sem comprovação recuperável.
