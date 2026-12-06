# Mapa focal de domínio — Lógica e Java 8, proposta 0.1

06/12/2026. Base Library 80855afab6229982eda14b4b7e002c27c3aca8ea, PR 137 incorporado após CI catálogo 47715821279 e Java 47715821319 aprovados. Complementa revisao-dominio-longitudinal.md e piloto numérico 0.2. Inventário dos seis lotes (175 itens); seleção por disciplines contendo portugol ou java: 72 IDs únicos (24 primários portugol, 33 java, 15 de outras disciplinas). Consulta de títulos, objetivos e capítulos dos 16 módulos 201–205 e 301–311 e leitura dos enunciados/objetivos dos 72 itens. Fontes acadêmicas originais não reabertas nesta rodada; módulos autorais incluem aprofundamentos e não equivalem integralmente ao currículo da professora. Sem nova prática acadêmica, execução de código ou homologação.

## Mapa focal

Atribuição primária única por item neste recorte, não alteração de primary_discipline nem de modules/family. L/J indicam foco analítico, não IDs definitivos de competências. Um item interdisciplinar pode participar de outros mapas (inclusive numérico), mas não se multiplica como evidência nem perde pré-requisitos. A avaliação granular só é admissível com critérios separados e homologados. A coluna lacuna indica menor variedade observada ou tópico sem evidência direta identificada no recorte; não afirma ausência no material de aulas ou em todo acervo.

| Grupo | Foco | IDs rev- | Evidência potencial | Lacuna candidata |
|---|---|---|---|---|
| L01 | Sequência, fluxo e dependências | 0001, 0005, 0091 | Ordenar ações e justificar dependências | Estrutura inicial, saída e diagnóstico de ordem |
| L02 | Tipos, leitura e saída | 0006, 0032, 0063, 0096, 0125 | Distinguir texto, número, variável e literal | Cinco tipos, declaração, alteração e leitura de valores |
| L03 | Atribuição, aritmética e proporção | 0027, 0029, 0061, 0089, 0093, 0164, 0165 | Rastrear estado, expressão, subtotal e percentual | Divisão inteira/real conforme tipo, rastreamento de múltiplas atribuições |
| L04 | Condições, seleção e fronteiras | 0004, 0007, 0030, 0044, 0051, 0058, 0059, 0060, 0092, 0095, 0117, 0126 | Construir condição, distinguir alternativas e testar limites | Mais formas equivalentes, cobertura de ramos, atribuição versus comparação |
| L05 | Escolha/caso e fluxo | 0008, 0031, 0062, 0094 | Rastrear pare, alternativa padrão e seleção combinada | Variação inédita de caso contrário e instruções posteriores |
| J01 | Estrutura, métodos e execução | 0009, 0090, 0098 | Rastrear argumentos/retorno e distinguir níveis de execução | Blocos, sintaxe, tipos, main, diagnóstico de compilação |
| J02 | Projeto, IDE e fontes | 0016, 0097, 0106, 0166, 0167 | Distinguir IDE/JDK/JVM, preservar projeto e selecionar classe | Pacotes, organização e diagnóstico de build versus execução |
| J03 | Objetos, referência e escopo | 0010, 0064, 0127, 0115 | Rastrear referências, identidade e campos | Construtores, this, static versus instância, encapsulamento |
| J04 | Componentes, layout e propriedades | 0033, 0099 | Selecionar componentes e distinguir apresentação de semântica | initComponents, contêiner, layout, código gerado e nome de variável |
| J05 | Eventos, estado e EDT | 0034, 0065, 0128, 0129 | Diagnosticar registro/assinatura e rastrear eventos | Sequência de eventos e distinção de comportamento versus propriedade |
| J06 | Diálogos, retorno e cancelamento | 0035, 0066, 0100 | Interpretar opções e confirmação explícita | showInputDialog, null, tipos de mensagem e fluxo de cancelamento |
| J07 | Conversão, comparação e validação | 0011, 0067, 0130, 0131, 0023 | Distinguir formato/domínio/ausência, curto-circuito e conteúdo textual | Exceções, recuperação, decimais e formatação |
| J08 | Formulário e restauração | 0068, 0132 | Distinguir escolhas independentes e restaurar estado | ButtonGroup, máscara, salvar versus persistir |
| J09 | Seleção e modelos | 0036, 0101, 0133 | Preservar identidade e tratar seleção ausente | Modelo, eventos de seleção, concatenação e soma |
| J10 | Cores e estado visual | 0037, 0110, 0134, 0135 | Distinguir propriedades, contrastar e validar canais | Opacidade, reaproveitamento de método e estado inicial |
| J11 | Lista de compras e invariantes | 0012, 0038, 0069, 0102, 0111, 0114 | Rastrear acumulador, validar e preservar estado | append, formatação, doClick, setEnabled e reinício em sequência |

Total por recorte: 31 Lógica e 41 Java. IDs únicos e conjunto exato conferidos por comparação independente com os seis lotes.

## Incidência por módulo

| Módulo | Itens associados |
|---|---:|
| aula201 | 3 |
| aula202 | 5 |
| aula203 | 10 |
| aula204 | 15 |
| aula205 | 4 |
| aula301 | 3 |
| aula302 | 6 |
| aula303 | 4 |
| aula304 | 3 |
| aula305 | 4 |
| aula306 | 3 |
| aula307 | 4 |
| aula308 | 3 |
| aula309 | 3 |
| aula310 | 4 |
| aula311 | 6 |

Incidências não somáveis como total de itens distintos. Todos os 16 módulos têm ao menos uma referência, o que não prova suficiência de cobertura, domínio ou equivalência de formas. Foco por grupo não substitui os objetivos e módulos exigidos pelo item. Lógica em Portugol Studio e Java 8/NetBeans 8.2, com Swing distinguido da linguagem.

## Critérios para futuros instrumentos

- Rastreio: exigir estado intermediário quando essencial, distinguir saída final, ordem e método; não atribuir evidência de execução à análise escrita.
- Expressões/condições: aceitar construções semanticamente equivalentes sob hipóteses explícitas; testar fronteiras, ramos e casos negativos. Um único exemplo correto não demonstra equivalência geral; enumerar domínios finitos apenas quando especificados.
- Java: separar erro de compilação, execução, estado lógico e ambiente; não exigir sintaxe posterior ao Java 8. Para resposta escrita, aceitar soluções compatíveis com APIs/hipóteses e sem afirmar que foram compiladas. No caso de Swing, distinguir compreensão de eventos, layout, EDT e estado de componentes de prática visual efetivamente executada.
- LLM e verificador formal: resultados aritméticos/booleanos podem usar oráculo exato quando contrato e formato permitirem; argumentos, diagnósticos e variantes de código exigem rubrica contextual ou avaliação formal apropriada homologada. Não executar fragmentos de catálogo. Falha técnica/pendência não é erro; não habilitar gabarito sem acerto individual confirmado.
- H1-D01–D05 e validação proporcional mantidos. Nenhuma autodeclaração de domínio, nota, limiar ou certificação a partir do inventário. Reavaliações devem ter cobertura equivalente, assistência registrada, novas instâncias e histórico preservado.

## Fila de expansão candidata — lote 007

Priorizar lacunas em vez de contagem artificial. Propor primeiro revisão escrita independente de runtime: declaração/alteração de variáveis e rastreio, operadores e fronteiras, fluxo escolha/caso; Java main/blocos, construtor/this/static, organização de projeto, cancelamento, estado de formulários, sequência de eventos e lista. Preservar também lacunas numéricas anteriores (símbolos, métodos, fronteiras, transferência); decidir composição do lote após confrontar com fontes acadêmicas acessíveis e banco completo, sem copiar exercícios. Usar rubricas que distingam etapas, justificativa e resultados quando necessário. Não substituir exercícios acadêmicos práticos de Portugol e Java reservados à mantenedora, nem iniciar unidades sobre assuntos fora do escopo já estudado. Revisão Java/Swing operacional após estabilização das capacidades reais; sem afirmar testes de interface.

Próximo: conferir fontes, selecionar escopo do lote 007 e redigir itens autorais de revisão com referências e rubricas; conferir estruturalmente e pedagogicamente antes de incorporar. Instrumentos equivalentes L/J e encaminhamento consumidor depois de lacunas e critérios amadurecerem. Não mudar banco, manifesto, runtime, geradores ou outros repositórios nesta rodada.

## Proveniência do banco

- lote-001: blob 718a38d35713ed8cde9a672749ad0b6d002ae8a6
- lote-002: blob 07c32e39651f0c7bea71e4e1c667c1eef350b381
- lote-003: blob 7847d6ce105aa3d40064337ce10c371fb002387a
- lote-004: blob 012c9c302d05086b504f1620f509e88a0fa9ac4a
- lote-005: blob 099fe200de3263cb3dd12df3b30387470c732611
- lote-006: blob 679517c1ada5cb7e28224cb3ddd94f0e088d1648
