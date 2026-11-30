# Auditoria editorial — Da regra de negócio ao dado válido

30/11/2026. CI da unidade F aprovada: 46471289625. Revisão das seis unidades, plano, manifesto e percurso oficial. Módulos-base consultados durante a produção. Conteúdo complementar autoral; não constitui material oficial da instituição.

## Inventário e dependências

| Unidade | Capítulos | Exercícios avulsos | Etapa de elegibilidade | Dependências internas |
|---|---:|---:|---:|---|
| A | 8 | 8 | 3 | Nenhuma |
| B | 8 | 9 | 5 | A |
| C | 8 | 9 | 5 | A |
| D | 8 | 9 | 5 | B, C |
| E | 8 | 9 | 5 | B, C, D |
| F | 8 | 0 | 5 | A, B, C, D, E |

Total: 48 capítulos, 44 exercícios avulsos e um projeto em quatro entregas. Todas as aulas-base existem no manifesto; dependências sem ciclos, B e C independentes entre si após A. Etapas são referências pedagógicas, não bloqueios técnicos. Não exige a primeira Multidisciplina.

## Cobertura pedagógica

| Unidade | Evidências | Aprofundamento |
|---|---|---|
| A | A1–A8: classificação, ambiguidades, escopo, condições, limites, estado/ação, ficha e histórico | Rastreabilidade desde o requisito |
| B | B1–B9: prioridade, domínio/contexto, ausência, lógica ternária, WHERE/CHECK, obrigatoriedade, conjuntos, diagnóstico, transferência | Tabela de decisão e semântica de UNKNOWN |
| C | C1–C9: identidade, chave composta, duplicidade, FK, contagem, contraexemplo, mínimos, estado/ação, transferência | Verificação coletiva e isolamento de propriedades |
| D | D1–D9: invariantes, reativação, inclusão, fechamento, redução, exclusão, efeito parcial, fluxo, transferência | Contratos e preservação em sequências |
| E | E1–E9: garantias, restrições excessivas, intercalação, atomicidade/isolamento, fechamento, evidência, conflito, regressão, transferência | Matriz R1–R11 e coordenação |
| F | Quatro entregas, 13 operações, matriz R1–R11 e rubrica de seis critérios | Especificação verificável em novo estado S1 |

As repetições do cenário são deliberadas: A define sentido, B valida campos, C verifica conjuntos, D transforma estados, E protege e testa, F integra. Não exigir duplicação de exercícios para avançar. Predomínio de atividades abertas é adequado ao objetivo de justificar decisões; formatos interativos futuros poderão variar sem mudar o núcleo.

## Correções desta rodada

- A: distinguir condições de autorização de negócio e disponibilidade de ID na criação; tornar A7 resolvível sem inferir mudança de estado inicial.
- B: explicitar entrada composta apenas por espaços como ausente na política escolhida.
- C: alinhar nomenclatura conceitual à convenção acadêmica e destacar o aspecto de transição de R4.
- D: explicitar obrigatoriedade do novo ID e hipótese de reutilização do mesmo par no exercício sobre pare.
- E: esclarecer hipótese temporal do fechamento concorrente e resultado condicionado ao sucesso de uma confirmação no exercício E9.
- F: ajustar cabeçalho da tabela de decisão, explicitar presença/unicidade de ID e resultados dos diagnósticos.
- Plano: registrar consulta da aula606 em C e E, consolidar estado editorial.

## Verificação técnica

Conferência das tabelas lógicas de três valores (nove combinações e leis de De Morgan), rastreamentos de D e F (24 operações), cobertura integral R1–R11 nas matrizes E e F, contagens e dependências. Verificação adicional por modelo independente de JavaScript: 3078 transições examinadas em quatro níveis de exploração a partir de S0, com 256 estados distintos ao último nível; rejeições preservaram dados e ações aceitas preservaram as propriedades de estado verificadas. Conjunto de ações finito, inclui IDs ausentes/duplicados, alvos ausentes, fechamento, redução e exclusão. Não é prova exaustiva de todos os estados possíveis nem teste de implementação real.

As tabelas de restrição são conceituais. Não foram executados SQL, Portugol, testes reais de concorrência ou integração ao leitor. Não reabertas apostilas originais nem cotejados semanticamente todos os 1.878 exercícios dos módulos. A CI aprovada verifica o repositório, não certifica exatidão pedagógica. A lógica de três valores, atomicidade e isolamento permanecem delimitados ao escopo introdutório.

## Parecer

Aprovada editorialmente, com integração técnica pendente. Preservados os 45 módulos distribuídos e o banco de 149 revisões. Duas trilhas concluídas editorialmente: 12 unidades, 94 capítulos, 77 exercícios avulsos, dois projetos integradores. Próxima prioridade: Do algoritmo ao programa em execução. Manter a carteira de 14 iniciativas e expansões.
