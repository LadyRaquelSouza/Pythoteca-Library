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

Priorizar lacunas em vez de contagem artificial. Propor primeiro revisão escrita independente de runtime: declaração/alteração de variáveis e rastreio, operadores e fronteiras, fluxo escolha/caso; Java main/blocos, construtor/this/static, organização de projeto, cancelamento, estado de formulários, sequência de eventos e lista. Preservar também lacunas numéricas anteriores (símbolos, métodos, fronteiras, transferência); decidir composição do lote após confrontar com fontes acadêmicas acessíveis e banco completo, sem copiar exercícios. Usar rubricas que distingam etapas, justificativa e resultados quando necessário. Não antecipar exercícios práticos colaborativos de Portugol, Java e Python antes da validação dos ambientes, nem iniciar unidades sobre assuntos fora do escopo já estudado. Revisão Java/Swing operacional após estabilização das capacidades reais; sem afirmar testes de interface.

Próximo: conferir fontes, selecionar escopo do lote 007 e redigir itens autorais de revisão com referências e rubricas; conferir estruturalmente e pedagogicamente antes de incorporar. Instrumentos equivalentes L/J e encaminhamento consumidor depois de lacunas e critérios amadurecerem. Não mudar banco, manifesto, runtime, geradores ou outros repositórios nesta rodada.

## Proveniência do banco

- lote-001: blob 718a38d35713ed8cde9a672749ad0b6d002ae8a6
- lote-002: blob 07c32e39651f0c7bea71e4e1c667c1eef350b381
- lote-003: blob 7847d6ce105aa3d40064337ce10c371fb002387a
- lote-004: blob 012c9c302d05086b504f1620f509e88a0fa9ac4a
- lote-005: blob 099fe200de3263cb3dd12df3b30387470c732611
- lote-006: blob 679517c1ada5cb7e28224cb3ddd94f0e088d1648

## Decisão da mantenedora — autoria colaborativa e preparação dos laboratórios (06/12/2026)

Esta decisão substitui as menções anteriores a exercícios práticos acadêmicos de autoria exclusivamente reservada à mantenedora: ela deseja construir os exercícios de Portugol, Java e Python com assistência do ChatGPT. A elaboração colaborativa de exercícios práticos começa somente após comprovação da capacidade correspondente na Pythoteca 2, incluindo execução, interação e avaliação compatíveis com a proposta pedagógica; não confundir isso com elaboração de fixtures técnicas sintéticas necessárias para testar motores. Não antecipar exercícios práticos finais, nem bloquear revisão escrita, leitura e mapeamento editorial independentes.

Java 8 continua referência curricular. Não é objetivo reproduzir uma IDE NetBeans completa. LANG-004 deve permitir interação concreta com componentes pedagógicos (botões, campos, rótulos, listas, escolhas e diálogos), alterar propriedades, observar estado e disparar eventos que executem o código suportado, não uma maquete estática nem respostas simuladas como execução real. A fidelidade ao Swing convencional, APIs, eventos e limitações da emulação deve ser comprovada/documentada; não chamar emulação de Swing desktop real. Preservar isolamento, protocolo restrito e ausência de acesso arbitrário ao leitor. LANG-003 deve demonstrar compilação/execução Java 8 compatível antes de práticas dependentes; LANG-002, Portugol Studio compatível; Python, execução real no motor previsto. Não exigir que todos os motores estejam prontos para iniciar exercícios de uma capacidade já homologada sem confirmar a intenção de faseamento; por ora, manter a elaboração dos exercícios práticos suspensa até revisão conjunta de prontidão dos três ambientes.

Aprendizagem com assistência: permitir formulários/esqueletos iniciais e código de infraestrutura fornecido ou gerado, mas tornar esse código consultável e explicável, com orientação progressiva sobre classe, campos, instanciação, construtor, initComponents, layout, configuração, registro de listeners, callbacks e fluxo de eventos. Distinguir código gerado, código editado e infraestrutura do emulador; não ensinar que tudo é necessariamente escrito manualmente nem exigir reproduzir o código gerado integralmente como pré-requisito. Propor exercícios graduais de leitura, previsão, alteração, depuração e construção, inclusive explicar consequências de mudanças. Para Python, aplicar o mesmo princípio a estrutura, imports, funções/classes quando pertinentes, chamadas e eventuais interfaces/boilerplate; não pressupor GUI Python ou toolkit específico já escolhido. Para Portugol, escrita e interpretação de programas completos conforme currículo, com apoio progressivo. Dicas e gabaritos seguem regras vigentes; assistência não equivale à confirmação acadêmica de acerto.

Verificação documental em Pythoteca-2 main: docs/development/LANG-001.md (blob 334ad066c3fed283296df92275d9e23a7106f868), LANG-002.md (c70da651cdcfcc210e6b16264ead10818f6c09ed), docs/integration/pythoteca-library/README.md (77c036e24cff95d455f2e4299adab1f4d3fae437) e REVIEW-001.md (51023a764c188263bb2a9e39bc64cb30837da07c). LANG-002.8 relata prova fixa JS no executor e corpus de conformidade, não motor Portugol incorporado/homologado. LANG-003/004 aparecem como propostas em LANG-001; arquivos próprios nesses caminhos não localizados. Python tem regressões experimentais documentadas, mas prontidão completa para exercícios não foi auditada nesta rodada. Matriz LIB-INT-05 e revisão Java/Swing continuam necessárias. Registrar e reconciliar esta decisão no consumidor ao retomar LANG-001–004, inclusive redação antiga de reserva exclusiva. Sem alterar motores, escolher compilador/toolkit, autorizar execução real ou declarar homologação nesta rodada. Prioridade Library preservada enquanto houver trabalho independente útil; quando a elaboração prática for a próxima frente, mudar para Pythoteca 2 e resolver capacidades antes de retornar aos exercícios.

### Complemento da mantenedora — continuidade dos experimentos e autoria (06/12/2026)

A Swingteca é o nome de trabalho da engenhoca pedagógica Swing; segundo a mantenedora, permanece no brainstorm, sem implementação específica. Recuperar as provas anteriores antes de reiniciar investigação. Portugol: LANG-002.5 registra aprovação explícita de Portugol Mobile (erickweil/portugolweb) como candidato prioritário, Design Líquido em reserva e Studio oficial como referência; LANG-002.7–8 registra corpus de 22 critérios com gate aprovado, separação de eco/saída, e prova fixa JavaScript em WebView no executor Android sem INTERNET (PR 34, 5ef3aaa415ed5a505818b84779321ac9d5128fd0). Não reabrir seleção sem impedimento concreto; adoção final/licença GPL, integração da VM, entrada interativa, cancelamento e contenção continuam pendentes. A prova fixa não é execução de código arbitrário Portugol.

Java: testes reais de compilação/execução editorial no workflow editorial-java.yml (Temurin 21, javac --release 8; scripts/validate_editorial_java.py), incluindo classes, métodos, eventos/modelos, validação e empacotamento. Entrada gráfica PainelE01 compilada, não lançada. LANG-001 possui testes JVM de contrato; nenhuma prova de compilação/execução de programas Java escritos pelo estudante no executor Android localizada nesta consulta, sem negar a possibilidade de registros adicionais. Não confundir alvo Java 8 com JVM 8 real. Buscar evidências anteriores ao retomar LANG-003, sem repetir testes sem necessidade.

Python: Pythoteca-2 ARCH-002c/d1/d2 tem commits 705253b5128732c62597d74d25f950117ad0800, 364a17961693afcfcc995be0e573f016a08e5e3c, f608a594c98e53e1ec6ed59a7a83d82ef2f41944 (provas de execução, exceções/rede, watchdog). No repositório legado Pythoteca localizados commits 8d94fe30cd8cf7a1be425c49a5c99971a7cc9987, cd34a92792edf16b5280afd9eae4691fc5d05519 e f358673271fb1e955057529588c9e332aaa304c0 de experimento gráfico e múltiplos eventos; consulta de histórico, sem revalidar código ou resultados. A mantenedora esclarece que o ensaio de Python ficou como rascunho por ora: recuperar e revisar o material existente antes de criar novo, sem importar automaticamente para o catálogo vigente ou tratar o rascunho como currículo final. Exercícios práticos das três linguagens serão construídos com assistência, analogamente aos questionários, após verificação das capacidades. Não substituir aprendizado por respostas prontas. Atualização de estado documental, não nova implementação nem homologação.
