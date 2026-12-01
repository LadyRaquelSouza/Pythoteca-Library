# Auditoria editorial — Da decisão ao evento

01/12/2026. CI da unidade F aprovada (46669904600), seis unidades incorporadas à main. Parecer editorial, integração técnica pendente.

## Inventário

| Unidade | Capítulos | Atividades avulsas | Etapa |
|---|---:|---:|---|
| A | 8 | 14 | 3 |
| B | 8 | 15 | 4 |
| C | 8 | 15 | 5 |
| D | 8 | 15 | 5 |
| E | 8 | 16 | 7 |
| F | 8 | 0 | 7 |

48 capítulos, 75 atividades com pistas e soluções, um projeto de quatro entregas. 100 verificações estruturais em JavaScript: 12 contagens por unidade, 75 verificações agrupadas de presença de pista/solução e 13 IDs de aulas-base no manifesto de 45 módulos. Não é verificação semântica de todas as soluções.

## Coerência

A parte de sequência e condições; B explicita estado, guardas e duração; C conecta objetos e eventos Swing; D valida texto e confirmação; E separa responsabilidades e testa sequências; F integra E01. A escrita é suficiente; Java não obrigatório. O contrato permanece capacidade 8, 17 estados admissíveis, confirmação afirmativa para encerrar/reiniciar, rejeições preservam modelo e campo conforme regra, vagas derivadas, habilitação não substitui guarda. A adaptação textual rejeita sinal, espaços e algarismos não ASCII. Não confundir encerramento com persistência. O modelo independente recebe booleano para confirmação; o painel interpreta códigos JOptionPane. Em F, consulta/limpeza do modelo são verificações de projeção sem mutação, não chamadas de operações próprias; os eventos reais dos componentes são testados separadamente por doClick(0).

## Execução confirmada nesta auditoria

Transcrições dos cinco blocos Java completos publicados em C, D e F, sem comparação byte a byte. OpenJDK 21.0.12.1 Debian. Compilação javac --release 8 -encoding UTF-8 em dois grupos (C/D e F), três avisos de obsolescência por compilação, sem erros. javap confirmou major version 52 nas cinco classes principais.

| Comando | Resultado |
|---|---|
| java -Djava.awt.headless=true ContadorEventos --teste | 32 verificacoes aprovadas |
| java -Djava.awt.headless=true ValidacaoE01 | 38 verificacoes aprovadas |
| java -Djava.awt.headless=true TesteE01 | 3523 verificacoes aprovadas |

Total 3593 verificações Java, conforme contagem dos programas. ContadorEventos anuncia 32 (3 iniciais, 24 no laço, 5 finais). E01 verifica 544 casos parametrizados, extremos de int, gramática e sequências de componentes na EDT. A contagem inclui condições agrupadas, não 3593 casos independentes. A aprovação nesta auditoria não demonstra que execuções anteriores ocorreram. O registro de F foi atualizado com resultados efetivos. Hashes SHA-256 dos arquivos locais transcritos:

- ContadorEventos.java: 0a485ae841860aed2d9c41780156e2c7609f1c90dc7b47f708f941aa3e24e0a1
- ValidacaoE01.java: 34f4c22d73dc33b1e8ff733fe63488c94162aee8dc8a6ba80eafd87f90eabb85
- ModeloE01.java: 79a150afaad2e611d7cb300c4bf4be5bc1eabeaf792b8436551a105ade8df02f
- PainelE01.java: 825762fa95f2824d4f636e602680c1f56c04b6df60aae1ef65a358b945c2b583
- TesteE01.java: e458c22517ffa8880a5a996c7db7bf62ab01261048195dcd0e438a18f0546be6

Não execução em JVM 8, NetBeans, janela gráfica, teclado, mouse, foco ou diálogos reais; confirmações substituídas por respostas controladas. Não avaliação de concorrência, desempenho ou acessibilidade visual. Não repetidas todas as verificações matemáticas de produção. Apostilas originais não reabertas; bases recuperadas na Library. Não demonstrada eficácia pedagógica.

## Parecer

Trilha concluída editorialmente, sujeita ao CI de consolidação. Manifestos, runtime, banco transversal e práticas acadêmicas preservados. Acumulado: nove trilhas, 54 unidades, 430 capítulos, 469 atividades avulsas e nove projetos. Próxima prioridade: Do modelo aos objetos.
