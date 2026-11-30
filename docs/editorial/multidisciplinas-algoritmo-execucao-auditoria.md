# Auditoria editorial — Do algoritmo ao programa em execução

30/11/2026. CI da unidade F aprovada (46503098462). Revisão das seis unidades, planejamento, manifesto e percurso oficial. Complemento autoral; não constitui material oficial da instituição.

## Inventário e dependências

| Unidade | Capítulos | Exercícios avulsos | Etapa de elegibilidade | Dependências internas |
|---|---:|---:|---:|---|
| A | 8 | 8 | 3 | Nenhuma |
| B | 8 | 8 | 4 | A |
| C | 8 | 9 | 3 | A |
| D | 8 | 9 | 4 | B, C |
| E | 8 | 9 | 4 | B, C, D |
| F | 8 | 0 | 4 | A, B, C, D, E |

48 capítulos, 43 exercícios avulsos, um projeto em quatro entregas. Todas as bases existem no manifesto e no percurso; dependências sem ciclos. B e C podem ser estudadas em qualquer ordem após A. Nenhuma das outras Multidisciplinas é pré-requisito. Elegibilidade pedagógica não é bloqueio de runtime.

## Cobertura pedagógica

| Unidade | Evidências de aprendizagem | Aprofundamento |
|---|---|---|
| A | A1–A8: contrato, domínio, rastros, negação, fronteiras, ordem, equivalência, abstração física | Equivalência observável e testes discriminantes |
| B | B1–B8: ferramentas, formatos, saída, artefato antigo, falha, classpath, compatibilidade, limites de evidência | Cadeia de construção e execução |
| C | C1–C9: endereço, fronteira, comparação, escrita, destinos, duplicação, indefinição, acessos, transferência | Máquina didática com semântica explícita |
| D | D1–D9: artefatos, chamadas, cópia, referências, parâmetros, escopo, janelas, persistência, investigação | Estado e ambiente de execução |
| E | E1–E9: avisos, sintaxe, lançamento, versões, divisão, lógica, hipóteses, fluxo, regressão | Diagnóstico por evidências |
| F | Quatro entregas, sete cenários, seis critérios | Transferência para contrato 0–15 e limiar 15 |

Progressão intencional: contrato, artefato, instruções, ambiente, diagnóstico, integração. Repetição do classificador tem função distinta em cada unidade; F exige novos limites e justificativa de transferência. Prática externa opcional, sem exigência de GUI, instalação, Python ou ferramentas administrativas.

## Correções

A: declarar encerramento normal como parte do contrato e explicitar rejeição no enunciado A7.
B: corrigir escape Markdown do operador OU Java na tabela comparativa.
C: distinguir preservação de registradores de preservação de todo o estado; declarar interrupção e saída parcial em erro didático.
D: corrigir formulação de escopo do parâmetro e (nunca pertence ao escopo de main).
E: alinhar título E7 às três hipóteses; não pressupor salvamento efetivo no enunciado.
F: fornecer resultados das oito fronteiras com segundo operando fixo; distinguir cenário simulado de falha Java observada.

## Verificação

Nesta rodada, modelo JavaScript independente verificou 853 pares nos dois contratos, incluindo 697 pares válidos rastreados na máquina. Resultados por contrato:

| Domínio | Válidos | Inválidos adjacentes | BAIXA | ALTA |
|---|---:|---:|---:|---:|
| 0–20 | 441 | 88 | 210 | 231 |
| 0–15 | 256 | 68 | 120 | 136 |

Conferidos resultados, registradores, condição, memória[22], PC final, contagem de buscas, duas leituras e uma escrita por caminho. Quatro verificações de defeitos: destino incorreto em ambos os contratos, dupla classificação, posição inexistente. Não são ciclos físicos, nem execução real de CPU. Os testes adjacentes não cobrem todos os inteiros representáveis; justificativa por casos complementa a verificação.

Os registros de produção de B,D,E,F descrevem experimentos de Java 21 com alvo 8. Nesta auditoria não foram repetidos em JVM real; não há comprovação nova independente desses registros. Portugol, NetBeans 8.2, JVM 8, Windows e Garuda continuam sem teste nesta trilha. Não reabertas apostilas originais nem comparados semanticamente todos os 1.878 exercícios dos módulos. A CI verifica o repositório, não certifica conteúdo pedagógico.

## Parecer

Aprovada editorialmente, integração técnica pendente. Três trilhas auditadas: 18 unidades, 142 capítulos, 120 exercícios avulsos e três projetos. Manifesto dos 45 módulos e banco transversal de 149 revisões inalterados. Próxima prioridade: Do dado ao documento. Preservar carteira principal e expansões.
