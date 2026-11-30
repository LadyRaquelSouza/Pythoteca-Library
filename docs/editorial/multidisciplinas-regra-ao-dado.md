# Da regra de negócio ao dado válido — plano curricular

Registro: 29/11/2026. Estado: seis unidades produzidas e aprovadas editorialmente; integração técnica pendente. Segunda Multidisciplina da carteira, após Do bit à imagem, cuja auditoria foi validada pela CI 46229383242. Conteúdo complementar autoral, não currículo presencial adicional. Fora do manifesto distribuído.

## Fundamentação e fronteiras

Reconsultados objetivos e capítulos dos módulos 202,204,205,602,603,604,605,607,608. Em particular, 602 distingue domínio, requisitos e níveis de abstração; 603 distingue tipo, domínio, formato e obrigatoriedade; 605 trata cardinalidade e participação em contexto temporal; 608 já aborda CHECK/NOT NULL, unicidade, FK, ações referenciais, regras envolvendo várias linhas e testes de estado. Lógica 204 já ensina operadores e fronteiras; 205 já aborda menus e alternativas. Não apresentar esses conceitos como inéditos. A novidade da trilha será a transformação rastreável de regras em condições, mecanismos e testes de estados, com contraexemplos e decisões explícitas. A aula606 é base necessária para a interpretação de relações/tuplas; capítulos relevantes consultados na produção de C e E. Não reabertas apostilas originais.

A trilha Do bit à imagem introduziu domínio, rejeição integral e invariante sequencial em RGB; recuperar esses princípios brevemente, não repetir conversões ou exercícios RGB. Da decisão ao evento aprofundará interação e interface; Do modelo aos objetos tratará correspondência de abstrações; Do arquivo ao dado persistente aprofundará gravação e recuperação; Biblioteca de empréstimos aplicará os conhecimentos em projeto mais amplo. Nesta trilha, foco é integridade, não interface, persistência real ou modelagem completa de sistemas.

## Cenário condutor: inscrições em oficinas

Uma instituição fictícia oferece oficinas com vagas limitadas. Cada participante tem identificador estável; cada oficina tem identificador, capacidade e situação. Inscrições associam participante e oficina. O sistema precisa distinguir intenção de inscrição, inscrição confirmada e cancelada, validar referências, evitar duplicidade e respeitar capacidade. Não utilizar pessoas reais.

Contrato de trabalho inicial (autoral, não regra de instituição real):
- R1. Participante e oficina possuem IDs obrigatórios e únicos; nomes não são identificadores.
- R2. Capacidade é inteiro positivo, obrigatório; situação da oficina é ABERTA ou FECHADA.
- R3. Cada inscrição referencia exatamente um participante e uma oficina existentes; ambos obrigatórios.
- R4. Há no máximo uma inscrição por par participante–oficina; cancelamento preserva o registro e nova inscrição, se permitida, reativa o mesmo vínculo.
- R5. Inscrição possui situação CONFIRMADA ou CANCELADA, obrigatória.
- R6. Apenas inscrições CONFIRMADAS contam para a capacidade; o número de confirmadas de cada oficina não pode excedê-la.
- R7. Confirmar ou reativar exige oficina ABERTA, par existente cancelado ou ainda inexistente e vaga disponível. Fechar oficina impede novas confirmações, mas não invalida confirmações anteriores.
- R8. Cancelar uma inscrição confirmada libera uma vaga; cancelar uma inscrição já cancelada é rejeitado nesta política de exemplo.
- R9. Reduzir capacidade só é permitido se o novo valor positivo não ficar abaixo do total confirmado.
- R10. Excluir participante/oficina com inscrições históricas é rejeitado; preservar referências e histórico. Não usar exclusão em cascata como solução automática.
- R11. Operação rejeitada preserva o estado de dados anterior; mensagem pode mudar. No modelo sequencial, conferir após cada ação concluída.

Regras de desempate, fila de espera, horários, autenticação e acesso simultâneo real ficam fora do núcleo. A unidade A poderá demonstrar como identificar essas lacunas sem inventar requisitos. O modelo não exige inscrição para toda pessoa/oficina, nem obriga ocupação total. O histórico previsto conserva o vínculo e sua situação atual; não registra todos os ciclos de cancelamento/reativação. Se futuramente exigir trilha de auditoria temporal, modelar eventos separadamente.

## Unidades e dependências

| Unidade | Aulas-base diretas | Unidades anteriores necessárias | Última etapa no percurso guiado | Conexão nova |
|---|---|---|---:|---|
| A. Do requisito à regra verificável | 202, 204, 602, 603 | Nenhuma | 3 | Transformar linguagem ambígua em condição verificável; explicitar escopo, quantificadores, exceções e decisões pendentes; distinguir regra institucional de hipótese do projetista. |
| B. Domínio, ausência e decisões | 202, 204, 205, 603, 608 | A | 5 | Construir tabela de decisão com presença, formato, domínio e contexto; distinguir NULL, zero, cadeia vazia e ausência de vínculo; relacionar CHECK e NOT NULL sem exigir SQL executável. |
| C. Identidade, vínculos e regras coletivas | 604, 605, 606, 607, 608, 204 | A | 5 | Contrapor validade de um registro e do conjunto; identidade de negócio, unicidade composta, integridade referencial e mínimos/máximos; elaborar contraexemplos com estados completos. |
| D. Operações que preservam a integridade | 204, 205, 607, 608 | B, C | 5 | Separar pré-condição, efeito e pós-condição; avaliar inclusão, alteração, exclusão e cancelamento; analisar estados permitidos por fase e preservação de invariantes após cada ação. |
| E. Da regra ao mecanismo e ao teste | 204, 602, 603, 606, 607, 608 | B, C, D | 5 | Construir matriz de rastreabilidade regra–camada–mecanismo–teste; comparar proteção de interface e garantia persistente; simular duas decisões sobre estado desatualizado, introduzindo atomicidade conceitual sem implementar concorrência. |
| F. Projeto integrador: inscrições em oficinas | Bases anteriores | A, B, C, D, E | 5 | Produzir contrato, modelo relacional mínimo, tabela de decisão, rastreamento de operações e matriz de testes; revisar evidências por competência. |

Ordem recomendada A→B→C→D→E→F; B e C podem ser estudadas em outra ordem. Elegibilidade indica conhecimento disponível, não bloqueio técnico. A pode iniciar na etapa 3 após aula204 e bases de Modelagem. B–F dependem de conhecimentos alcançados até etapa 5. Não exige Java, Word, SGBD ou compilador.

## Direção de produção

### A. Do requisito à regra verificável
Partir de requisitos incompletos, separar fatos, políticas e restrições; identificar sujeito, condição, escopo, quantificador, ação e evidência. Usar exemplos simples antes de inscrições; comparar pelo menos duas interpretações e registrar pergunta ao responsável. Introduzir formato de ficha de regra com identificador, fonte, decisão e teste. Atividades de reformulação e contraexemplos; não antecipar PK/FK como requisito desta unidade.

### B. Domínio, ausência e decisões
Trabalhar campos obrigatórios e opcionais em cenários explicitamente separados. Introduzir tabela de decisão por etapas: ausência, interpretação, domínio e contexto. Relacionar lógica booleana em Portugol com NULL/UNKNOWN em SQL conceitualmente, ensinando diferenças antes de cobrar; CHECK não substitui NOT NULL. Não executar SQL. Exercícios de combinação de regras, fronteiras e alternativas.

### C. Identidade, vínculos e regras coletivas
Usar pequenos conjuntos de tuplas, distinguindo ID da inscrição e chave de negócio composta. Demonstrar FK válida com capacidade violada, unicidade válida com referência inválida e mínimo não garantido por FK. Ensinar a contar somente confirmadas e verificar regra para cada oficina. Não confundir cardinalidade de vínculo histórico com limite dinâmico de confirmações. Definir esquema relacional mínimo com referências explícitas.

### D. Operações que preservam a integridade
Estabelecer estado inicial válido, pré-condições, transformação e pós-condições. Rastrear confirmação, cancelamento, reativação, fechamento, redução de capacidade e exclusão. Distinguir regra de estado (invariante) de regra de transição; oficina FECHADA pode manter confirmações antigas. Identificar efeitos de rejeições e inconsistências parciais. Modelo sequencial, não transação implementada.

### E. Da regra ao mecanismo e ao teste
Construir matriz de rastreabilidade por R1–R11; domínio/NOT NULL, PK, UNIQUE, FK, CHECK e regras envolvendo conjunto ou operação. Distinguir validação antecipada de entrada e mecanismo de garantia; não afirmar CHECK de linha garante contagem entre registros. Mostrar em cenário fictício duas pessoas observando a mesma última vaga e por que verificação local isolada não garante integridade sob concorrência. Introduzir necessidade de coordenação/atomicidade conceitual, deixando transações, isolamento, locks e SQL específico para extensão. Criar testes discriminantes com estado anterior, ação, resultado e estado posterior.

### F. Projeto integrador
Caso diferente ou variante controlada do cenário, sem repetir literalmente soluções anteriores. Entregas: ficha de regras e ambiguidades resolvidas; esquema mínimo e restrições; decisões e operações rastreadas; matriz de testes e autoavaliação. Solução de referência separada, critérios observáveis e indicação de unidades para recuperação. Projeto escrito suficiente; não exigir implementação.

## Critérios de aprovação

Cada objetivo novo deve ter explicação e aplicação. Separar regra institucional fictícia, hipótese de trabalho e decisão de implementação. Garantir que todo teste use estado inicial coerente, salvo quando explicitamente diagnóstico de estado inválido. Conferir contagens, referências, chaves, condições e resultados por modelo executável independente quando útil, sem confundir com teste de SGBD ou Portugol. Registrar fontes consultadas e limitações. Manter exercícios próprios separados do banco transversal e não atribuir IDs de runtime. Após concluir as seis unidades, auditar a trilha em conjunto. A divisão em seis unidades é proposta editorial, ajustável conforme produção.

Unidade A publicada: [Do requisito à regra verificável](multidisciplinas-regra-ao-dado-A.md), oito capítulos numerados e oito atividades autorais. CI do planejamento aprovada (46320768509). Unidade B publicada: [Domínio, ausência e decisões](multidisciplinas-regra-ao-dado-B.md), oito capítulos e nove atividades. CI da unidade A aprovada (46321787178). Unidade C publicada: [Identidade, vínculos e regras coletivas](multidisciplinas-regra-ao-dado-C.md), oito capítulos e nove atividades. CI da unidade B aprovada (46461498541). Esquema de trabalho: PK substituta de Inscricao e par participante–oficina como chave candidata alternativa obrigatória; manter nas unidades D–F. Unidade D publicada: [Operações que preservam a integridade](multidisciplinas-regra-ao-dado-D.md), oito capítulos e nove atividades. CI da unidade C aprovada (46462762594). Modelo sequencial preserva o esquema de C; rejeição de alvo ausente e fechamento repetido são políticas editoriais de retorno. Unidade E publicada: [Da regra ao mecanismo e ao teste](multidisciplinas-regra-ao-dado-E.md), oito capítulos e nove atividades. CI da unidade D aprovada (46463972078). Matriz R1–R11 completa; introdução conceitual distingue atomicidade e isolamento, sem implementar concorrência. Unidade F publicada: [Projeto integrador](multidisciplinas-regra-ao-dado-F.md), oito capítulos, quatro entregas e treze operações rastreadas. CI da unidade E aprovada (46465707153). Produção inicial concluída: 48 capítulos numerados, 44 exercícios avulsos e um projeto. Auditoria integral concluída: [relatório editorial](multidisciplinas-regra-ao-dado-auditoria.md). CI da unidade F aprovada (46471289625). Próxima trilha: Do algoritmo ao programa em execução.
