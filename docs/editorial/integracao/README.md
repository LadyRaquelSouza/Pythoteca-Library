# Inventário estrutural para integração curricular

02/12/2026. LIB-INT-02/04/05/06. Fonte fixada: 1cc8a9a0b090dc5d2967f9feec16ed60d1457139. Leitura dos 84 documentos e 14 planos. Este é um diagnóstico editorial, não contrato de distribuição ou implementação de parser.

## Evidências

[inventario-unidades.json](inventario-unidades.json) registra caminho, blob Git, tamanho informado pela API e contagens observadas por unidade. Blobs identificam revisão, não autenticam publicação. Contagens transcritas de leituras em lotes; ainda não há script reproduzível local neste incremento. Capítulos/atividades contados fora de cercas de três crases; 161 blocos delimitados, todos com fechamento observado; 2592 linhas iniciadas por | fora dos blocos (incluem cabeçalhos e separadores, não são número de tabelas). 1.311.322 bytes de Markdown, mínimo 9761 (bit-a-imagem A), máximo 28429 (biblioteca C). 670 capítulos, 979 atividades avulsas, 14 projetos. Tamanhos não incluem planos e não são orçamento de memória do leitor.

## Variações e riscos de conversão

| Elemento | Observação | Requisito candidato |
|---|---|---|
| Capítulo | A da primeira trilha tem 6; demais 8 | preservar sequência, título e texto, não preencher lacunas |
| Seções não numeradas | Problema condutor, Objetivos, Registro editorial; nem todas as unidades possuem as três | distinguir presença/ausência, não inventar objetivos |
| Atividades | cabeçalhos com letra/número; pistas na mesma linha ou separadas, soluções de referência/possíveis | delimitar campos com revisão, preservar variantes; não exibir solução junto à pergunta por padrão |
| Projeto | primeiras dez F sem atividades numeradas, últimas quatro com 18 cada | projeto e atividades são entidades distintas |
| Entregas | quatro por projeto; decisão-evento F e modelo-objetos F têm duas seções para entrega 3 | identidade da entrega separada da identidade do capítulo, permitir múltiplos segmentos |
| Tabelas | rastros, matrizes, dicionários, rubricas, dados fictícios | preservar cabeçalho, células, ordem, texto e contexto |
| Cercas | java, portugol, sql, sh, text e sem rótulo | preservar bytes/texto e linguagem declarada; sem inferir executabilidade |
| Referências | planos, módulos, outras unidades, documentação pública | distinguir referência curricular de pré-requisito e link externo; resolução controlada |
| Evidência | resultados observados e cenários previstos, limites de execução | manter proveniência e distinção; não transformar CI em nota do aluno |

As 27 fontes Java completas, 21 fragmentos excluídos e 24 entradas aprovadas são inventário do validador anterior, não equivalem aos 161 blocos totais. Classificar exemplos explicitamente com revisão e matriz de capacidades, inclusive dependências entre fontes e GUI não executada. Não tratar SQL/sh como permissão de executar comandos, nem pseudocódigo como programa. Preservar Java 8 curricular, escrita suficiente e prática opcional. Não usar Markdown remoto arbitrário como conteúdo ativo.

## Dependências: insumos dos 14 planos

Notação de trabalho: letras editoriais, não IDs de runtime. Sequência de seis posições A–F; "-" significa sem dependência interna, letras concatenadas indicam conjunto de dependências diretas conforme tabela do plano; intervalos expandidos. Não transformar recomendação pedagógica em bloqueio técnico. Bases acadêmicas, estágios, recomendações adicionais e equivalência de conhecimento devem ser extraídos/revisados separadamente.

| Trilha | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| bit-a-imagem | - | A | A | BC | A | BCDE |
| regra-ao-dado | - | A | A | BC | BCD | ABCDE |
| algoritmo-execucao | - | A | A | BC | BCD | ABCDE |
| dado-documento | - | A | A | BC | D | ABCDE |
| diagnostico | - | A | A | A | BCD | ABCDE |
| caractere-arquivo | - | A | A | ABC | BC | ABCDE |
| numeros-exatos | - | A | A | BC | D | ABCDE |
| logica-circuitos | - | A | A | B | BCD | ABCDE |
| decisao-evento | - | A | AB | BC | BCD | ABCDE |
| modelo-objetos | - | A | A | BC | BCD | ABCDE |
| dado-persistente | - | A | AB | C | ABCD | ABCDE |
| interfaces | - | A | AB | B | ACD | ABCDE |
| entrega-reproduzivel | - | A | AB | AC | BCD | ABCDE |
| biblioteca | - | A | AB | AC | ABCD | ABCDE |

A primeira trilha recomenda A,B,C,E,D,F, C recomenda B sem exigir, E não exige D. Diagnóstico B/C/D independentes após A; caractere-arquivo permite E antes de D; lógica-circuitos D não exige C; extensão Java de C tem elegibilidade própria. Não inferir precedência por ordenação de arquivo, nem exigir outra trilha inteira. As bases "todas as anteriores", intervalos de aulas e etapas não devem ser expandidas sem revisão explícita. Esta matriz transcreve as tabelas dos planos, não resolve todas as nuances em prosa ou eventuais divergências com unidades; conferir no piloto e antes de conversão integral.

## Próximo incremento

1. Construir inventariador reproduzível em Python padrão, leitura UTF-8 estrita, escopo fechado de arquivos, classificação conservadora de cercas e cabeçalhos, comparação com inventário observado. Testes de casos sintéticos e corpus fixado; não executar os blocos.
2. Revisar variações de delimitação de atividades e projetos em amostras reais; registrar offsets/trechos de origem e erros não silenciosos. Preservar texto original, sem normalização Unicode/trim indiscriminado.
3. Propor modelo semântico versionado para avaliação conjunta, não formato definitivo. Separar dados de leitura, interação, proveniência, capacidades, progresso e publicação. Manter fidelidade por correspondência de origem e testes de perda/duplicação.
4. Piloto Do bit à imagem somente após acordo de contrato; validar campos, dependências, quatro entregas e 33 atividades, renderização e ausência de execução automática.
5. Expandir após homologação. Assinatura experimental e publicação autenticada conforme LIB-INT-01/07; sem modificar manifesto atual.

Limites: leitura estrutural por heurísticas, sem análise completa de Markdown, sem validação semântica integral ou teste de UI; não certifica fidelidade de conversão ainda. Apostilas originais não reabertas. Não altera manuscritos, catálogo, exercícios ou runtime. Referência: [encaminhamentos](../integracao-ecossistema.md).

## Inventariador reproduzível

Executar na raiz: `python scripts/inventory_editorial.py --check`. Sem opção, emite inventário JSON observado em stdout, sem sobrescrever baseline. O check compara caminho, blob Git SHA-1 calculado sobre bytes exatos (identidade de revisão, não assinatura), tamanho e contagens; qualquer divergência exige revisão explícita. Escopo fixo de 84 documentos, rejeita ausência/extra com sufixo de unidade, UTF-8 inválido, BOM/NUL, links simbólicos, arquivos acima de 1 MiB e numeração não sequencial ou cercas não fechadas. O limite de inspeção é local, não limite do futuro aplicativo. Suporta cercas de crases/til com fechamento compatível; não é parser Markdown completo. Não executa conteúdo, não escreve arquivos e não converte acervo. Testes: `python -m unittest discover -s scripts -p 'test_inventory_editorial.py'`. CI de catálogo executa testes e comparação. A política de caminhos públicos foi estendida exclusivamente para os dois documentos desta pasta e os dois scripts nomeados; teste negativo preserva rejeição de outros arquivos. Primeiro CI do PR 100 falhou por dois caminhos não autorizados, sem alteração de conteúdo ou bypass do gate; correção sujeita a novo CI. Baseline histórico preservado. Próximo: delimitação semântica após confirmação dos resultados reais.

## Delimitação semântica candidata

PR 100 incorporado em e236178eb1899aedb3a087192daa41a8a50d8d75, após catálogo 46897262423 e Java 46897262304 aprovados. O CI confirmou 13 testes anteriores, seis novos testes e o inventário exato de 84 unidades. Leitura adicional das 84 unidades: 979 atividades com uma pista e uma solução identificáveis por marcadores, 23 pistas na mesma linha do enunciado (numeros-exatos), 974 rótulos Solução:, quatro Solução de referência: e um Solução possível:. Os 14 projetos contêm 56 entregas lógicas em 58 capítulos de entrega: decisao-evento F e modelo-objetos F dividem entrega 3. Não duplicar entrega por capítulo nem contar subtítulos de rubrica como entregas adicionais.

`python scripts/inspect_editorial_boundaries.py --check` verifica candidatos no corpus fixado; sem opção emite JSON de diagnóstico com intervalos de bytes UTF-8 [início,fim) no stdout. Cada atividade é repartida em cabeçalho, enunciado, marcador de pista, pista, marcador de solução e solução, com recomposição exata dos bytes. Marcadores em cercas são ignorados para delimitação, mas seus bytes permanecem no conteúdo; rótulos/espaços/quebras preservados. Rejeita campos vazios, marcadores ausentes, repetidos ou invertidos, sequência de entregas incompatível e divergência do inventário. Testes sintéticos: Unicode/CRLF, pista inline, solução multilinha, marcadores em código, ambiguidade e entrega repartida. CI de catálogo acrescenta testes e oráculo dos totais sem remover gates existentes. A allowlist admite somente os dois scripts novos nomeados.

São candidatos estruturais, não comprovação de que cada intervalo possui significado pedagógico correto. A heurística não interpreta Markdown completo, marcadores citados em prosa/inline code, rubricas ou critérios dentro de seções; casos ambíguos exigem revisão e futura delimitação explícita. Não exibir diretamente a saída como conteúdo, não publicar intervalos como IDs de progresso, não usar offsets após mudança de bytes. A recomposição verifica ausência de perda dentro de cada atividade, não cobertura integral de todos os capítulos. Próximo: revisar fronteiras de capítulos, registros, critérios e projetos, estabelecer política de fidelidade e elaborar proposta de modelo semântico para acordo interprojetos. Nenhum manuscrito, manifesto, runtime ou contrato de publicação alterado. CI deste incremento pendente.

## Partição integral e avaliação

PR 101 incorporado em 25fcaff617898ca4c087b488c308d2a3ff77972f após CI duplo 46900352127/46900352165. Cinco testes de fronteiras aprovados; 979 atividades, 23 pistas inline, 974/4/1 variantes de solução, 58 seções de entrega confirmadas. `python scripts/inspect_editorial_sections.py --check` verifica agora partição integral por título/metadados, problema e objetivos quando presentes, capítulos e registro editorial final; sem opção emite diagnóstico de offsets UTF-8. Reconstrói todos os bytes de cada unidade, vincula cada atividade a um capítulo único e registra links explícitos de módulos no registro editorial, sem inferir pré-requisitos. Ausência de objetivos/problema separado não significa falta de conteúdo; metadados e prosa conservados. Rejeita seção desconhecida, título/registro ausente, duplicatas de seções especiais, corpo vazio e atividade fora de capítulo. Quatro testes sintéticos preparados e verificação do corpus acrescentada ao CI, ainda pendentes de execução. Allowlist restrita aos dois scripts adicionais.

### Avaliação dos projetos: revisão dos 14 F

| Grupo | Trilhas | Localização/forma |
|---|---|---|
| Autoavaliação qualitativa | bit-a-imagem, regra-ao-dado, algoritmo-execucao, dado-documento, diagnostico, caractere-arquivo | capítulo 7, seis critérios em tabela com evidência e retomada; sem nota obrigatória |
| Critérios em prosa | numeros-exatos, logica-circuitos, decisao-evento, modelo-objetos | capítulo 7, critérios/reflexão, perguntas ou referência de solução; não fabricar pontuação |
| Rubrica pontuada | dado-persistente, interfaces, entrega-reproduzivel, biblioteca | rubrica em prosa (100 pontos, quatro entregas de 25); preservar subcritérios e condições essenciais |

Os seis primeiros projetos possuem capítulo 6 de solução de referência; outros incorporam orientação e código opcionais aos capítulos. Não inferir visibilidade de uma seção inteira por palavra 'solução' ou 'avaliação'; capítulos podem combinar explicação, tarefa e resposta. Critérios, evidência mínima, retorno a unidades e solução são papéis distintos; rubrica pontuada não implica correção automática. As últimas quatro F também possuem atividades numeradas de revisão, não fundir com entregas. Revisão dos 14 F e amostras de metadados A confirma variações: bases com listas, intervalos e referências complementares, áreas em linha própria ou junto à base, estágio e modalidade em prosa. Referências explícitas no registro são citações, não conjunto completo de bases. Resolver bases/dependências por plano e revisão humana, sem extrair todos os números da prosa como IDs. Preservar registro editorial como proveniência e evidência, não conteúdo de exercício nem indicação de progresso.

A partição integral é candidata e não analisa Markdown completo, não decompõe rubricas em critérios individuais, nem resolve links ou referências acadêmicas semanticamente. Não altera documentos-fonte. Próximo incremento: proposta de modelo semântico versionado, regras de fidelidade, identificação estável e representação de rubricas com revisão explícita, confrontada com os contratos existentes antes de conversão.
