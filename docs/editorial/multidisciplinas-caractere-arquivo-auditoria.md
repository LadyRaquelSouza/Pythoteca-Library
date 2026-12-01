# Auditoria editorial — Do caractere ao arquivo

01/12/2026. CI da unidade F aprovada (46639504869). Revisadas as seis unidades publicadas, planejamento, manifesto e percurso guiado. Aprovação editorial, não integração de runtime.

## Inventário e dependências

| Unidade | Capítulos | Exercícios avulsos | Etapa | Dependências internas |
|---|---:|---:|---:|---|
| A | 8 | 10 | 4 | Nenhuma |
| B | 8 | 10 | 4 | A |
| C | 8 | 10 | 4 | A |
| D | 8 | 10 | 5 | A, B, C |
| E | 8 | 10 | 4 | B, C |
| F | 8 | 0 | 5 | A–E |

48 capítulos, 50 exercícios avulsos com pistas e soluções, um projeto integrador com quatro entregas, seis registros, sete testes de contrato/codificação, seis casos de suporte e seis critérios. Todas as aulas-base existem no manifesto e percurso. B/C independentes após A; D/E independentes entre si após suas respectivas bases. Nenhum pré-requisito de outra Multidisciplina. Elegibilidade pedagógica não é bloqueio técnico.

## Coerência pedagógica

A distingue numeral, código e interpretação; B distribui bits e valida UTF-8; C separa sequência, apresentação e equivalência; D aplica a Java; E trabalha contratos de arquivo; F integra os conhecimentos. C não exige executar o algoritmo de B, E não exige Java. A base acadêmica e complementos são diferenciados. Atividades escritas suficientes, prática Java opcional, Word 2016 PT-BR como referência dos módulos, sem exigir Writer. Não atribuir a toda implementação de Portugol ou fonte as propriedades demonstradas em Java. Não normalizar automaticamente dados originais. Preservar originais; não executar conversões por adivinhação.

## Ajustes editoriais

A: perguntar explicitamente sobre interpretação do padrão de bits. B: distinguir primeiros bytes inválidos e continuação de sequência, explicitar fronteiras. C: precisar distinção entre ligatura gráfica, sequência e extração de texto. D: restringir comparação de identidade por == ao contexto de referências String. E: esclarecer tratamento de assinatura inicial conforme contrato. F: eliminar ambiguidade da comparação sem acento, precisar descrição da marca combinante e distinguir preservação da origem de gravação em destino novo. Nenhum código Java modificado.

## Verificação independente

100 verificações agrupadas em JavaScript, incluindo bases, inventário, pistas/soluções, tabelas numéricas extraídas de A, fronteiras e prefixos de B, oito entradas UTF-8 inválidas, normalização, pares UTF-16, convenções de E, interpretação ISO-8859-1, inventário extraído de F, lote completo e variantes, chaves e nove casos de aceitação/rejeição no modelo de campo. Confirmados 57 bytes, seis registros, seis valores exatos e cinco chaves NFC; variantes independentes CRLF 62, BOM 60, NFC 56. O modelo também aceita ponto e vírgula interno, U+FEFF não inicial e espaço isolado, conforme contrato declarado. Não repetida nesta auditoria a conferência exaustiva de 1.112.064 valores escalares realizada na produção de B; não certificadas todas as sequências inválidas.

Recompilados os dois programas copiados dos blocos publicados em D e F no ambiente OpenJDK 21.0.12.1 Debian, usando javac --release 8 -encoding UTF-8. Três avisos de obsolescência da opção alvo, sem erros. javap confirmou major version 52 de ambos. Execução de TextoUnicode produziu as 13 linhas de referência e Intercambio as 15 linhas de referência, conferidas com as saídas documentadas. Não executados em JVM 8, NetBeans ou Swing. Os programas não manipulam arquivos reais de dados, não validam gramática genérica de importação e não testam renderização.

## Parecer

Aprovada editorialmente. Não reabertas apostilas originais nem testados Word, Writer, Portugol, fontes, Windows ou Garuda. Não realizada comparação semântica exaustiva com os 1.878 exercícios acadêmicos. Não houve integração técnica. Manifesto de 45 módulos e banco transversal de 149 exercícios preservados.

Acumulado: seis trilhas auditadas, 36 unidades, 286 capítulos, 264 exercícios avulsos e seis projetos. Próxima prioridade: Quando os números não são exatos. Carteira e expansões preservadas.
