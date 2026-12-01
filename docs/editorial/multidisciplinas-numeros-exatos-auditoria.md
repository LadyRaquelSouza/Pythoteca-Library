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

Registro corrigido: as afirmações anteriores de execução local dos quatro exemplos não têm evidência recuperável suficiente. O [CI 46724744024](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46724744024) compilou diretamente EstoqueSeguro, Fracoes, CompraDecimal e CompraVerificavel com OpenJDK 21.0.13.1 e alvo 8; todos terminaram normalmente, Fracoes com oráculo de saída. Essa execução não comprova a anterior.

O harness adicional Audit.java mencionado anteriormente (591 verificações e 168 combinações) não está publicado e sua execução não está comprovada; retirar esses números do conjunto de resultados validados. Não foi reproduzido no CI.

Referências para consulta futura: [tipos numéricos](https://www.postgresql.org/docs/18/datatype-numeric.html) e [restrições](https://www.postgresql.org/docs/18/ddl-constraints.html). Não há evidência suficiente da reconsulta alegada anteriormente. SQL não executado. Testes matemáticos anteriores não repetidos nesta rodada.

## Parecer

Aprovada editorialmente, sujeita ao CI de consolidação. Apostilas originais não reabertas; bases acadêmicas consultadas pela Library. Não demonstrada eficácia pedagógica, integração ao aplicativo ou compatibilidade de execução em JVM 8. Manifestos e banco transversal não alterados. Acumulado: sete trilhas, 42 unidades, 334 capítulos, 323 atividades avulsas e sete projetos. Próxima prioridade: Da lógica aos bits e circuitos. Carteira e expansões preservadas.

Ver [validação transversal reproduzível](multidisciplinas-validacao-java.md).
