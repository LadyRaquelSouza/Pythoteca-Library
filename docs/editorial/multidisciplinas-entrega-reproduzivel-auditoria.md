# Auditoria editorial — Do projeto à entrega reproduzível

02/12/2026. PR 88 incorporado após catálogo 46803439881 e Java 46803439918 aprovados; main 527f73d0c500cf6fac489d412da92afc26e8994e. Parecer editorial, não integração técnica.

## Inventário e coerência

| Unidade | Capítulos | Atividades | Etapa |
|---|---:|---:|---:|
| A | 8 | 18 | 4 |
| B | 8 | 18 | 5 |
| C | 8 | 18 | 5 |
| D | 8 | 18 | 6 |
| E | 8 | 18 | 6 |
| F | 8 | 18 | 7 |

48 capítulos, 108 atividades, um projeto integrador com quatro entregas. Conferidos IDs sequenciais, pistas, soluções, referências a 302,304,402,501,505 e inventário de blocos Java. Único fonte completo em C, reutilizado por D–F sem duplicação. A identifica origens e saídas; B declara requisitos; C constrói e verifica; D documenta e distribui; E diagnostica; F integra. Escrita suficiente em todas as unidades, prática opcional. F contém 21 vetores de argumentos e 15 cenários adicionais, 36 IDs, sem contar como novas execuções. Esta auditoria não equivale a reabertura das apostilas ou revisão semântica integral de cada resposta.

## Contrato e validador

R01, versão didática 1.0.0, entrega.Classificador, exatamente um argumento ASCII 1–9, faixas 1–3 BASICA, 4–6 INTERMEDIARIA, 7–9 AVANCADA, prefixo FAIXA:, stdout com quebra de linha, stderr vazio e status 0. Entrada inválida: stdout vazio, stderr ERRO: informe um digito de 1 a 9 com quebra de linha e status 2. Sem GUI, rede, persistência ou dependência externa obrigatória. Fontes e documentação editável separados de classes e JAR. Perfil JDK 8 sem --release; perfil adicional JDK 21 com --release 8. Não substituir Java 8 curricular, orientação expressa da estudante.

Comparado scripts/validate_editorial_java.py com a revisão anterior a C (ac61640dc8130985c8c86e315706408b097d74fb): CASES e GUI_ONLY permanecem idênticos; oráculos anteriores de execução mantidos. Inventário reconhece nome qualificado; R01 registrado explicitamente, com caminho de fonte por pacote e verificador dedicado. Não é suporte genérico irrestrito a projetos Java com múltiplos pacotes/dependências. Compilação em pasta temporária com espaço, alvo 8, formato de classe principal 52, inspeção de arquivo JAR sem entradas duplicadas, manifesto Main-Class, igualdade dos bytes da classe compilada e empacotada no mesmo build, 21 vetores em cada modalidade. Oráculo exato de texto após normalização de quebras de linha, status e canais; não é comparação binária de stdout. A matriz inclui todos os dígitos válidos, ausência/excesso, vazio, 0,10,03,+3,-3, espaços e dígito não ASCII. Primeira execução 46798956449 falhou porque o verificador rejeitava avisos javac em stderr; correção 8702c00 passou a verificar status e manter diagnósticos, sem alterar fonte ou oráculos de execução. A auditoria não modificou o validador.

## Evidência observada

[CI F 46803439918](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46803439918), job 143195392859, commit 1a668b496d4f393fee516a6319a286a5b10c48c6, OpenJDK 21.0.13.1: 78 documentos, 26 fontes completas, 20 fragmentos excluídos, 23/23 entradas aprovadas. R01 javac exit 0, 42/42 execuções aprovadas. SHA-256 do fonte 51eb45fcd59df7cf1664826af622222bfcc9d691bfc014f1aaf67fb5bfbdc108, idêntico nas quatro execuções aprovadas C–F.

| CI | SHA-256 do JAR daquela execução |
|---|---|
| 46799230223 | e089098c4d91b5a58e9b0b2f7527001214cf51dcf2cc9f7ceff96068b1fabbb6 |
| 46800223714 | 4310470faae9b765d565b51ac799f19629ac4f15766de5cfe0bea5063902a2ea |
| 46801118063 | 200a6fbba71a15c137779e4f8ef6824810e275ce0fd971a860d3ddf0be6a3e0f |
| 46803439918 | ffeca7ed631af1713475a7fb9d472d4116e47e20d464adea470eb983ff1d94c9 |

Hashes distintos demonstram bytes distintos, não causa específica. Todos os oráculos funcionais aprovados, sem promessa de reprodução binária. Artefatos temporários não distribuídos; não afirmar inspeção comparativa de entradas entre builds. Atualizado registro de C para refletir CI final aprovado em vez de pendente, fonte Java preservado. Referências Oracle permanecem vinculadas em B/C; não reabertas nesta auditoria. Não houve teste em JDK/JVM 8 real, PowerShell, máquina independente, NetBeans, GUI ou runtime interno. Pendência transversal: validar Java 8 real quando ambiente autorizado estiver disponível, sem substituir referência curricular; revisar Java/Swing no ambiente Pythoteca 2 estabilizado, incluindo exercícios acadêmicos futuros. CI atual não certifica essas condições.

## Parecer

Trilha auditada editorialmente, sujeita a CI e incorporação desta consolidação. Acumulado: 13 trilhas, 78 unidades, 622 capítulos, 871 atividades avulsas, 13 projetos. Próxima prioridade: Biblioteca de empréstimos. Expansões, manifestos distribuídos, runtime, banco transversal e exercícios acadêmicos pendentes preservados.
