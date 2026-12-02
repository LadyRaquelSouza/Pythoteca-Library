# Validação reproduzível dos exemplos Java editoriais

01/12/2026. Evidência primária: [GitHub Actions 46724744024](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46724744024), commit fae4afdb47b05db37acc8f91c18f0d52dddcea22, job 142919481036, OpenJDK 21.0.13.1, alvo --release 8.

O script scripts/validate_editorial_java.py extrai os blocos Java completos dos documentos das unidades em UTF-8, registra SHA-256, compila em diretórios temporários independentes, verifica major version 52 e executa pontos de entrada registrados explicitamente. Inventário divergente falha; novos programas precisam ser classificados. Sem segredos, permissões contents:read, credenciais de checkout não persistidas. Não executar interface gráfica: PainelE01 compilado como dependência de TesteE01; ContadorEventos executado em --teste. Limite por subprocesso e por job. O workflow não altera dados do curso.

## Resultado observado

60 documentos examinados; 22 fontes completas compiladas; 17 fragmentos excluídos; 19/19 pontos de entrada aprovados. Divisao termina com exceção esperada. Alguns exemplos têm oráculo de saída explícito, outros apenas saída normal e verificações internas, portanto não constituem a mesma cobertura. Não converter a contagem de verificações agrupadas em casos independentes.

| Trilha | Pontos de entrada aprovados |
|---|---:|
| Do algoritmo ao programa em execução | 5 |
| Do caractere ao arquivo | 2 |
| Quando os números não são exatos | 4 |
| Da lógica aos bits e circuitos | 2 |
| Da decisão ao evento | 3 |
| Do modelo aos objetos | 3 |

As outras quatro trilhas não apresentam fontes completas registradas no inventário inicial; seus fragmentos e atividades escritas não recebem aprovação Java por extensão.

Resultados efetivamente observados: UlaL01, 1024 combinações válidas e 18 rejeições; ContadorEventos, 32 verificações; ValidacaoE01, 38; TesteE01, 3523; IdentidadeM01, 19; TesteOficina, 5789. DemonstracaoM01 terminou normalmente após suas oito chamadas de conferência. Os SHA-256 de todos os fontes estão nos logs do job.

## Regularização da evidência

Os registros editoriais históricos de execução local não possuem, em todos os casos, evidência independente recuperável. Não utilizar afirmações anteriores de compilação, transcrição, versões ou totais como confirmação retroativa. Este run constitui uma nova execução verificável dos blocos publicados; não comprova que execuções anteriores ocorreram. Harnesses adicionais não publicados (inclusive Audit.java da trilha numérica) não fazem parte deste inventário e seus resultados anteriores não foram reproduzidos aqui. Links técnicos históricos não foram revalidados nesta rodada.

Não há execução em JVM 8 real, NetBeans, SGBD, Portugol, interface gráfica real, concorrência ou teste integral de todos os exercícios. A validação não substitui revisão de conteúdo ou eficácia pedagógica.

## Política de publicação

O CI anterior rejeitou corretamente os dois novos caminhos. A lista de permissão foi atualizada somente para scripts/validate_editorial_java.py e .github/workflows/editorial-java.yml, com testes positivos e negativos. Não se desativou a proteção. Nova validação dos dois workflows necessária após essas mudanças. Integração com runtime continua pendente.


## Atualização após a produção da décima primeira trilha

[CI 46789386008](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46789386008), commit f8c2d7b41746879a4973a7807b8237cff71f22b7, OpenJDK 21.0.13.1: 66 documentos, 24 fontes completas, 17 fragmentos excluídos, 21/21 entradas aprovadas. SnapshotP01 (36 verificações) e GravacaoP01 (9, substituição atômica observada) passam; D compila o fonte original de C via dependência explícita, com SHA-256 idêntico. [Auditoria P01](multidisciplinas-dado-persistente-auditoria.md) registra hashes e limites. E/F são pseudocódigo, não testes executados. Mantidas ressalvas de JVM 8 real, Swing, runtime interno e durabilidade; novo CI da auditoria pendente.
