# Auditoria editorial — Quando os números não são exatos

01/12/2026. CI da unidade F aprovada (46647960372). Seis unidades incorporadas à main. Parecer editorial, não integração de runtime.

## Inventário

| Unidade | Capítulos | Atividades avulsas | Etapa prevista | Dependências |
|---|---:|---:|---:|---|
| A | 8 | 10 | 4 | Nenhuma |
| B | 8 | 12 | 5 | A |
| C | 8 | 12 | 5 | A |
| D | 8 | 13 | 5 | B,C |
| E | 8 | 12 | 5 | D |
| F | 8 | 0 | 7 | A–E |

48 capítulos, 59 atividades com pistas e soluções (inclusive solução possível de D13), um projeto em quatro entregas e 18 cenários de teste. Confirmadas as nove aulas-base no manifesto de 45 módulos. Etapas recuperadas do planejamento, não revalidadas individualmente no percurso nesta rodada. B e C independentes após A; nenhuma outra Multidisciplina obrigatória.

## Coerência e limites

A apresenta a interpretação de bits antes do overflow de B; C introduz frações e aproximações; D distingue política decimal de formato; E separa domínio e representação; F integra cálculo, estado e testes. Contrato M01 preservado: preço 0–9999,99, quantidade 1–1000, gramática ASCII, desconto 0 ou 10%, HALF_UP por linha, teto 9999999,99. F acrescenta nome obrigatório e lista em memória; não altera M01 nem exercício Swing acadêmico. Consulta do relatório não finaliza compra. Ajuste editorial em F explicita a origem das parcelas do limite candidato. Nenhuma mudança de algoritmo.

## Verificação técnica

Compilados quatro exemplos Java (transcrições equivalentes dos blocos B,C,D,F, com formatação compactada, não comparação textual byte a byte) e harness adicional Audit.java em ambiente OpenJDK 21.0.12.1 Debian, com javac --release 8. Três avisos de obsolescência de source/target por compilação, sem erros. Execução de EstoqueSeguro: cinco linhas conforme previsão; Fracoes: quatro linhas e 14 verificações internas sem falhas; CompraDecimal: seis linhas esperadas; CompraVerificavel: rejeição de formato, total 14,05 com cinco itens e 2,50 após limpeza e nova compra. Separador monetário depende da localização do JDK.

Harness complementar: 591 verificações, incluindo 168 combinações de preço em centavos {0,1,5,9,10,15,99,100,999,1000,999998,999999}, quantidade {1,2,3,99,100,999,1000}, desconto {0,10}. Para cada combinação, limpar, adicionar, comparar total com oráculo long (S=preço×quantidade; desconto 10%: (90*S+50)/100, senão S), conferir uma linha e comparar resultado com CompraDecimal.acrescentar. Casos adicionais: zero, linhas separadas versus agrupadas, zeros iniciais, preço inválido (três casas, NaN, Infinity, vírgula, expoente, cinco casas inteiras, espaço, sinal, algarismo não ASCII), quantidade inválida, ausência, nome vazio ou quebra de linha, teto exato e excesso, limpeza, consulta sem alteração. Em cada rejeição, conferir mensagem, total, quantidade de linhas e relatório anterior/posterior. Todos passaram. São verificações amostrais, não certificação exaustiva do domínio; não executados em JVM 8, Swing, Portugol ou runtime.

Reconsultada documentação oficial PostgreSQL 18 [tipos numéricos](https://www.postgresql.org/docs/18/datatype-numeric.html) e [restrições](https://www.postgresql.org/docs/18/ddl-constraints.html): coerção de escala, precisão, CHECK e NULL, limitações entre linhas. SQL não executado. Os testes matemáticos anteriores foram preservados como registros de produção, não repetidos nesta rodada.

## Parecer

Aprovada editorialmente, sujeita ao CI de consolidação. Apostilas originais não reabertas; bases acadêmicas consultadas pela Library. Não demonstrada eficácia pedagógica, integração ao aplicativo ou compatibilidade de execução em JVM 8. Manifestos e banco transversal não alterados. Acumulado: sete trilhas, 42 unidades, 334 capítulos, 323 atividades avulsas e sete projetos. Próxima prioridade: Da lógica aos bits e circuitos. Carteira e expansões preservadas.
