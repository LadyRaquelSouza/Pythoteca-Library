# Auditoria editorial — Do modelo aos objetos

01/12/2026. CI da unidade F aprovada (46721084817), seis unidades incorporadas à main. Parecer editorial; integração técnica pendente.

## Inventário

| Unidade | Capítulos | Atividades avulsas | Etapa |
|---|---:|---:|---:|
| A | 8 | 15 | 4 |
| B | 8 | 16 | 5 |
| C | 8 | 16 | 4 |
| D | 8 | 16 | 5 |
| E | 8 | 17 | 6 |
| F | 8 | 0 | 6 |

48 capítulos, 80 atividades com pistas e soluções, um projeto de quatro entregas. 102 verificações estruturais em JavaScript: 12 contagens, 80 verificações agrupadas de pista/solução por atividade, dez IDs de aulas-base no manifesto de 45 módulos. Não equivale a revisão semântica integral de todas as respostas.

## Coerência e limites

A introduz entidade/classe/instância e domínio; B distingue identidade de negócio e referência e introduz coleção; C interpreta as duas convenções de cardinalidade, sem exigir B; D representa funções no vínculo; E distingue integridade, existência, identificação e especialização; F integra três representações. M01 mantém vínculos atuais, IDs positivos únicos por categoria, capacidade 1–3, par único, máximo um coordenador, extremos cadastrados, exclusão restrita. Consulta deriva de uma coleção única de vínculos; cópias estruturais e objetos imutáveis preservam encapsulamento. Sem persistência ou histórico. O esquema relacional explicita restrições que PK/FK sozinhas não garantem, não constitui DDL testado. Os diagramas seguem legenda explícita; o contraexemplo de C é propositalmente invertido, não modelo de referência. A redação desse contraexemplo foi ajustada para sinalizá-lo antes do desenho.

## Execução Java nesta auditoria

OpenJDK 21.0.12.1 Debian. Transcrições compactadas dos quatro blocos completos de A, B e F. Dois comandos de compilação:

- javac --release 8 -encoding UTF-8 CadastroOficina.java TesteOficina.java
- javac --release 8 -encoding UTF-8 DemonstracaoM01.java IdentidadeM01.java

Ambos concluídos sem erros, três avisos de obsolescência do alvo por compilação. javap -verbose confirmou major version 52 nas quatro classes principais.

| Comando | Saída | Verificações |
|---|---|---:|
| java DemonstracaoM01 | Exemplo concluido | 8 (contagem estática das chamadas conferir em main) |
| java IdentidadeM01 | 19 verificacoes aprovadas | 19 |
| java TesteOficina | 5789 verificacoes aprovadas | 5789 |
| Total | | 5816 |

F abrange 43 configurações admissíveis de três participantes e um projeto, 258 tentativas de associação, 129 sequências de retirada/exclusão e sequência adicional de operações. A contagem de verificações inclui preparação de estados, não 5789 casos independentes. Testes com um projeto na enumeração e dois na sequência não cobrem todos os cadastros possíveis. A exclusão de projeto e a rejeição de exclusão referenciada são verificadas na sequência, não exaustivamente. C/D possuem fragmentos de leitura, não compilados isoladamente.

Conferência de transcrição: remover todo caractere de espaço em branco, comparar comprimento e FNV-1a de 32 bits calculado sobre caracteres restantes (não hash criptográfico, não comparação byte a byte; espaços em literais também removidos). Todos os quatro pares de valores coincidiram entre os blocos publicados e os arquivos locais executados.

| Classe | Comprimento normalizado | FNV-1a hexadecimal |
|---|---:|---|
| DemonstracaoM01 | 1257 | 950218ee |
| IdentidadeM01 | 1582 | 85805e6e |
| CadastroOficina | 3462 | a7a08760 |
| TesteOficina | 4394 | 8ccfb800 |

Não houve execução na JVM 8, NetBeans, SQL/SGBD, concorrência ou interface gráfica. Não repetidas todas as verificações JavaScript de produção. Apostilas originais não reabertas; bases recuperadas na Library. Não demonstrada eficácia pedagógica.

## Parecer

Trilha concluída editorialmente, sujeita ao CI da consolidação. Manifestos, runtime, banco transversal e práticas acadêmicas preservados. Acumulado: dez trilhas, 60 unidades, 478 capítulos, 549 atividades avulsas e dez projetos. Próxima prioridade: Do arquivo ao dado persistente.
