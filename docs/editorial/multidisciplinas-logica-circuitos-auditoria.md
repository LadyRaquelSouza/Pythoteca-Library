# Auditoria editorial — Da lógica aos bits e circuitos

01/12/2026. CI da unidade F aprovada (46658575784), seis unidades incorporadas à main. Parecer editorial, sem integração técnica.

## Inventário

| Unidade | Capítulos | Atividades avulsas | Etapa | Dependências |
|---|---:|---:|---|---|
| A | 8 | 13 | 3 | Nenhuma |
| B | 8 | 14 | 4 | A |
| C | 8 | 16 | 4 (Java: 5) | A |
| D | 8 | 14 | 4 | B |
| E | 8 | 14 | 4 | B,C,D |
| F | 8 | 0 | 4 (Java: 5) | A–E |

48 capítulos, 71 atividades avulsas com pistas e soluções, um projeto de quatro entregas. Sete aulas-base (104,105,107,108,202,204,307) presentes no manifesto de 45 módulos. Etapas recuperadas do planejamento já conferido no percurso. B e C independentes após A; D não exige C. Não exigir outra Multidisciplina, simulador ou compilador. Java opcional após 307.

## Coerência e ajustes

A distingue valor lógico, condição e fluxo; B traduz funções em redes; C aplica funções por posição; D ensina transporte; E combina seleção e soma; F integra contrato, rede, rastreamento e testes. L01 mantém quatro bits sem sinal, seletor 00/01/10/11 para AND/OR/XOR/ADD, carry zero nas operações lógicas e A+B=R+16*C em ADD. A extensão textual de F valida gramática antes de converter; não atribui validação textual a uma porta. Ajuste dos diagramas B para indicar entradas distintas nas laterais das caixas. Nenhum algoritmo alterado.

## Verificação

73 verificações agrupadas em JavaScript, incluindo inventário de capítulos e atividades, linhas de tabelas extraídas de A, B, D, E e casos de referência de F. A primeira tentativa de verificação confundiu tabelas de seis colunas diferentes em B; corrigida a seleção por capítulo, todas as 73 comparações passaram. Não constitui revisão automatizada de todas as soluções ou de todas as tabelas. Bases confirmadas no manifesto. Reconsultada JLS SE 8 capítulo 15 (https://docs.oracle.com/javase/specs/jls/se8/html/jls-15.html) como referência para operadores.

Recompilados os blocos Java de C e F transcritos do conteúdo publicado, sem comparação byte a byte, com OpenJDK 21.0.12.1 Debian: javac --release 8 -encoding UTF-8 Mascaras.java UlaL01.java. Três avisos de obsolescência do alvo, nenhum erro; javap confirmou major version 52 em ambos. Mascaras produziu 0,14,14,10,5 e passou 11 verificações internas. UlaL01 produziu "1024 combinacoes validas; 18 rejeicoes aprovadas" e "R=0000 C=1": 3072 comparações de saídas e percurso textual, 18 rejeições. Total de 3101 verificações Java reexecutadas. Não são novos casos além dos testes internos publicados. Não execução em JVM 8, NetBeans, Portugol ou simulação eletrônica. Não repetidas integralmente as verificações JavaScript de produção.

## Parecer

Aprovada editorialmente, sujeita ao CI de consolidação. Apostilas originais não reabertas, referências acadêmicas recuperadas na Library. Não demonstrada eficácia pedagógica ou funcionamento físico. Manifestos, runtime e banco transversal preservados. Acumulado: oito trilhas, 48 unidades, 382 capítulos, 394 atividades avulsas, oito projetos. Próxima prioridade: Da decisão ao evento.
