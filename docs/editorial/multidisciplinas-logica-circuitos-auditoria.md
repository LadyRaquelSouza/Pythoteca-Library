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

Registro corrigido: a alegação anterior de recompilação local e total de 3101 verificações não é evidência recuperável suficiente. O [CI 46724744024](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46724744024) extraiu e compilou Mascaras e UlaL01 com OpenJDK 21.0.13.1, alvo 8 e major version 52. Mascaras correspondeu à saída esperada 0,14,14,10,5; UlaL01 terminou normalmente e anunciou 1024 combinações válidas e 18 rejeições aprovadas. A nova execução não confirma retroativamente a anterior. Sem JVM 8 real, NetBeans, Portugol ou simulação eletrônica.

## Parecer

Aprovada editorialmente, sujeita ao CI de consolidação. Apostilas originais não reabertas, referências acadêmicas recuperadas na Library. Não demonstrada eficácia pedagógica ou funcionamento físico. Manifestos, runtime e banco transversal preservados. Acumulado: oito trilhas, 48 unidades, 382 capítulos, 394 atividades avulsas, oito projetos. Próxima prioridade: Da decisão ao evento.

Ver [validação transversal reproduzível](multidisciplinas-validacao-java.md).
