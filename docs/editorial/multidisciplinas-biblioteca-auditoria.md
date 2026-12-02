# Auditoria editorial — Biblioteca de empréstimos

02/12/2026. PR 96 incorporado em 6667ea24856ba0503277c701db3b7b97d3a86fa9 após catálogo 46888796119 e Java 46888796205 aprovados.

## Inventário A–F

Seis unidades na etapa 7, oito capítulos e 18 atividades numeradas por unidade: 48 capítulos, 108 atividades, um projeto de quatro entregas. Conferidos arquivos, sequência de IDs, pistas e soluções. B01 preserva cinco entidades e R1–R11 de 612; P01–P08 identificam escolhas autorais. Fonte C único completo, D contém fragmento Swing não executável isoladamente. F reúne 42 critérios previstos, 19 linhas de rastreabilidade, rubrica 100 pontos. Os casos das unidades não são somados como testes automatizados independentes.

## Coerência de domínio e limites

A/B: identidade por ID, patrimônio candidato, FKs obrigatórias, histórico 0..N, máximo um ativo por exemplar, normalização sob DFs declaradas. C: cadastro fixo, não importador; referências e estados validados antes de mutação, prioridade explícita, datas ISO e LocalDate Java 8, rejeição sem efeito, devolução preserva fatos, histórico não modificável com elementos imutáveis. D: candidato separado, confirmação positiva e atualidade, revalidação, limpeza sem apagar domínio; API C não oferece projeções genéricas de cadastro, adaptador fixo proposto. E/F: consulta atual com referência explícita, junções por IDs, contagens por unidade, relatório não persistência. S0: dois disponíveis, um ativo e atrasado, um encerrado; S6: um disponível, dois ativos, zero atrasados, três encerrados. Em S6 referência 17/06 dá zero e 18/06 dois atrasados. Rastreabilidade e cobertura não equivalem a prova formal. Simulações auxiliares A/E não executaram todos os casos; não alegar teste de importação arbitrária, GUI, SQL, Office ou concorrência.

## Evidência Java

[CI F](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46888796205), job 143486953999, head 001f661814fb483862a408134c22ab1800dcfea9: OpenJDK 21.0.13.1, alvo 8; 84 documentos, 27 fontes completos, 21 fragmentos excluídos, 24/24 pontos de entrada, R01 42/42, BibliotecaB01 exit=0 e stdout 51 verificacoes B01 aprovadas. SHA-256 43303c73463a7b56992439bee33d0c967aca0511b8ac8a600215c812b8f284b7, idêntico em C/D/E/F. Quatro repetições da mesma suíte de 51 verificações agrupadas, não 204 casos distintos. Java 8 curricular obrigatório; execução em JDK/JVM 8 real e revisão Java/Swing após estabilização da Pythoteca 2 pendentes. Nenhum novo fonte ou mudança do validador nesta auditoria.

## Parecer

Trilha produzida e auditada editorialmente; consolidação sujeita a CI duplo e incorporação deste PR. Não reabertas apostilas originais, nem realizada revisão semântica integral de todas as respostas. Integração técnica, exercícios acadêmicos futuros e expansões preservados. Ver inventário geral em multidisciplinas-consolidacao.md.
