# Do dado ao documento — plano curricular

Registro: 30/11/2026. Estado: seis unidades produzidas e aprovadas editorialmente; integração técnica pendente. Quarta Multidisciplina da carteira. CI da auditoria da terceira trilha aprovada (46503743101). Complemento autoral, fora do manifesto distribuído.

## Fundamentação e limites

Reconsultados objetivos, títulos de capítulos e trechos relevantes das aulas202,204,501,503,504,505,603,606,607,608. As aulas202/204 oferecem tipos e condições; 603 distingue domínio, tipo e formato; 606 introduz seleção/projeção e combinação; 607 trata identidade; 608 trata obrigatoriedade e integridade. 501 recupera versões e formatos do Word; 503 trata estilos, modelos e campos; 504 trata revisão, estrutura e acessibilidade; 505 recupera mala direta relatada na aula presencial, com roteiro autoral em Word 2016. Não afirmar que o roteiro reproduz exatamente a demonstração docente. As apostilas originais não foram reabertas nesta rodada; os módulos da Library são a base imediata. Reconsultar capítulos integrais pertinentes antes de cada unidade.

Aprofundamento: contrato de dados para documentos individualizados, origem e cardinalidade da fonte de mesclagem, transformação sem perda de identidade, correspondência de campos, reconciliação de lote e verificação antes de distribuir. A mala direta já é ensinada na aula505; não a reapresentar como novidade. Não exigir Excel, SQL, Python, Java, automação por macro, serviço de e-mail, banco real ou instalação. Não confundir fonte tabular com banco relacional que garante restrições.

Word 2016 desktop PT-BR é a referência acadêmica provisória da Library. Distinguir caminhos clássicos das apostilas antigas e configurações diferentes; não misturar atalhos de versões ou inventar comandos docentes. Writer pode receber nota conceitual de portabilidade, sem prática duplicada obrigatória e sem prometer equivalência literal dos menus. Toda atividade pode ser resolvida manualmente, inclusive previsão de documentos. Prática de mesclagem opcional, exclusivamente com dados fictícios, sem envio ou impressão real. Não alegar execução em Word ou Writer sem evidência.

## Cenário condutor

Uma instituição fictícia prepara convites individuais para uma sessão de orientação acadêmica. Não são inscrições em oficinas da segunda trilha; não há reserva de vaga, transação, confirmação de presença nem regra de capacidade. O problema é transformar uma lista de destinatários em correspondências verificáveis.

Esquema tabular de origem Destinatario(id_destinatario, nome, turma, situacao, autorizacao, tratamento). ID textual obrigatório único, formato D seguido de três algarismos (zeros significativos); nome não vazio obrigatório, não identificador; turma A ou B; situacao ATIVO ou INATIVO; autorizacao SIM ou NAO; tratamento opcional, texto não vazio quando presente. Em dados de treino, ausência é representada por célula vazia e explicitamente interpretada como ausência do tratamento, não como texto NULL. Não converter indiscriminadamente ausências em zero, texto ou falso. Política explicitada em A: nome e tratamento presente não podem conter apenas espaços; tratamento literalmente NULL é reservado como ambiguidade a esclarecer antes da preparação. Cabeçalhos esperados únicos, uma posição por atributo em cada registro; ordem de colunas flexível se associação por nome for preservada.

Regra do lote L01: selecionar somente turma A, situação ATIVO e autorização SIM. A autorização é regra fictícia de elegibilidade para elaborar a correspondência, não consentimento jurídico nem autorização real de disparo. Um documento por ID elegível; ordem de apresentação por ID ascendente como convenção de conferência, não garantia de ordem de uma relação. Campos do documento: id_destinatario, nome e turma; saudação personalizada se tratamento presente, senão saudação neutra. Não expor situação ou autorização no documento. Não inventar e-mail ou endereço. Para facilitar prática Word sem regra de campo condicional, preparar coluna derivada saudacao antes da mesclagem, após seleção e validação. Especificar função: tratamento presente → tratamento + espaço + nome; ausente → Olá, + espaço + nome. O documento acrescenta o sinal de pontuação final de maneira uniforme (ponto de exclamação). A saudação derivada é atributo da fonte de trabalho, não atualização do cadastro original.

Estado S0 (dados fictícios, tratamento vazio indica ausência):

| id_destinatario | nome | turma | situacao | autorizacao | tratamento |
|---|---|---|---|---|---|
| D001 | Marina Lopes | A | ATIVO | SIM | |
| D002 | Marina Lopes | A | ATIVO | SIM | Prezada |
| D003 | Caio Melo | B | ATIVO | SIM | |
| D004 | Lia Reis | A | INATIVO | SIM | |
| D005 | Rui Dias | A | ATIVO | NAO | |
| D006 | Joana Luz | A | ATIVO | SIM | Prezada |

Esperado: D001,D002,D006; três registros selecionados e três documentos. D001 e D002 são pessoas fictícias distintas apesar do nome igual. D003 excluído por turma, D004 por situação, D005 por autorização. Cada exclusão isola uma condição. Os dois nomes iguais demonstram o perigo de remover duplicatas por aparência. Identificadores duplicados, nomes ausentes, situações desconhecidas, turmas ou autorizações inválidas serão introduzidos como casos independentes de falha: política didática de interromper a preparação do lote se a origem viola o contrato e corrigir mediante evidência, sem descartar silenciosamente linhas.

Fonte de mesclagem preparada: id_destinatario, nome, turma, saudacao. A projeção mantém ID; a saudacao é derivação autoral. A projeção relacional clássica elimina tuplas repetidas, enquanto uma seleção tabular de colunas pode preservar linhas; não aplicar DISTINCT por nome. Se futuras fontes combinarem relações, conferir multiplicidade por ID antes de gerar. Não exige joins nem SQL executável.

Modelo textual de referência (marcadores representam campos, não texto literal a digitar no resultado):
CONVITE — SESSÃO DE ORIENTAÇÃO
Destinatário: «nome»
Identificador: «id_destinatario»
«saudacao»!
Convidamos você para a sessão de orientação da turma «turma».
Data: 10/12/2026 | Horário: 14h
Local: Sala de estudos (instituição fictícia).
Coordenação acadêmica — exercício fictício.

Data, horário e local são conteúdo fixo do exercício, não evento real. O identificador é incluído por finalidade pedagógica de reconciliação; em documentos reais considerar necessidade e minimização. Não apresentar a fonte inteira aos destinatários. A unidade E definirá versão da fonte de trabalho, modelo e lote de saída; documentos gerados não são atualização automática do cadastro.

## Unidades e dependências

| Unidade | Aulas-base diretas | Dependências internas | Última etapa no percurso | Conexão nova |
|---|---|---|---:|---|
| A. Do cadastro ao contrato de campos | 202, 603, 501 | Nenhuma | 2 | Dicionário de dados, identidade textual, valor versus apresentação, campos obrigatórios e opcionais. |
| B. Selecionar destinatários sem perder identidade | 204, 606, 607, 608 | A | 5 | Seleção, projeção, preservação de multiplicidade e identificação; critérios de exclusão, origem e contagem. |
| C. Construir um documento parametrizado | 501, 503, 504, 603 | A | 6 | Documento principal, campos, estilos, conteúdo comum e variável, revisão estrutural. |
| D. Da fonte à mala direta | 505, 606, 607, 608 | B, C | 6 | Correspondência de campos, seleção de destinatários, visualização e geração em Word 2016; previsão manual equivalente. |
| E. Verificar, versionar e distribuir | 504, 505, 607, 608 | D | 6 | Reconciliação de registros e documentos, testes discriminantes, revisão, privacidade e versões. |
| F. Projeto integrador: correspondências verificáveis | Bases anteriores | A, B, C, D, E | 6 | Novo lote fictício, contrato, seleção, modelo, mesclagem prevista e relatório de conferência. |

Ordem recomendada A→B→C→D→E→F. B e C independentes entre si após A. A elegível na etapa 2, B na 5, C na 6, D–F na 6. Elegibilidade não é bloqueio técnico. Não exige as Multidisciplinas anteriores; recuperar conceitos necessários localmente.

## Direção de produção

### A. Do cadastro ao contrato de campos
Reconsultar 202/603/501. Distinguir dado, valor apresentado, campo, registro, atributo e marcador. Elaborar dicionário completo S0 com tipos/domínios/obrigatoriedade/identidade, zeros iniciais, valores opcionais e cabeçalhos. Separar ausência do tratamento de valor inválido; não adivinhar tratamento pelo nome. Testar registros independentes e política de interrupção do lote inválido. Antecipar apenas que documentos têm conteúdo fixo e campos; não exigir mala direta.

### B. Selecionar destinatários sem perder identidade
Reconsultar 204/606/607/608. Rastrear a conjunção dos critérios L01, tabela de decisão e justificativa de exclusão por ID. Diferenciar seleção de registros, escolha de colunas e transformação derivada; manter a identidade durante projeção. Comparar fonte de trabalho correta com deduplicação indevida por nome e condição OU. Mostrar que uma combinação hipotética de destinatário com contatos pode multiplicar linhas; exigir regra de escolha de contato ou nova granularidade, não impor DISTINCT como correção universal. Sem necessidade de SQL ou fórmulas de planilha. Produzir fonte de trabalho completa com três registros e saudações esperadas.

### C. Construir um documento parametrizado
Reconsultar 501/503/504. Separar texto comum, campos, valores, estrutura e estilo. Criar contrato de correspondência entre os quatro campos e a fonte de trabalho; conferir que cada marcador existe, sem exigir que todos os atributos do cadastro apareçam. Distinguir marcador de mala direta de campo automático de data e de texto literal. Modelar estrutura acessível e revisão de conteúdo; evitar inserir data variável se a data do evento é fixa. Prever documentos com campos preenchidos manualmente. Não exigir procedimentos específicos de mesclagem antes de D. Não transformar aparência do título em prova de estrutura.

### D. Da fonte à mala direta
Reconsultar o capítulo integral 505 sobre mala direta, 606/607/608 e C. Apresentar roteiro autoral do Word 2016 desktop: documento principal, Correspondências, Iniciar Mala Direta, Selecionar Destinatários, Inserir Campo de Mesclagem, Visualizar Resultados, Concluir e Mesclar com edição de documentos individuais quando disponível. Verificar cabeçalhos e origem, não confiar na inferência automática de formato. Usar fonte preparada já filtrada, explicitar que filtros adicionais devem preservar exatamente o lote; não aplicar critérios duas vezes inadvertidamente. Digitar Nova Lista ou Usar Lista Existente conforme o ambiente; não exigir Excel. A coluna saudacao previamente derivada evita ensinar regras de campos condicionais não verificadas. Distinguir visualização de geração final, documento principal de resultado e um documento lógico por registro de quantidade física de arquivos/páginas. Não enviar e-mail nem imprimir. Se Word indisponível, usar solução manual equivalente de conferência.

### E. Verificar, versionar e distribuir
Reconsultar 504/505/607/608. Matriz de reconciliação ID esperado→documento lógico→valores de campos→resultado; contagem igual não prova bijeção (duplicar um ID e omitir outro conserva total). Testes discriminantes para campo trocado, ID truncado, destinatário excluído, saudação ausente, documento antigo, paginação e marcador não substituído. Identificar versão da fonte de trabalho, modelo, critérios e lote; preservar original, corrigir cópia e regerar o lote quando necessário. Conferir documentos individuais, comentários/alterações, metadados, destinatário e formato de entrega; não presumir que PDF, restrição de edição ou impressão garantam confidencialidade. Não realizar distribuição real. Distinguir esta trilha de persistência, segurança e entrega reproduzível.

### F. Projeto integrador
Usar novo lote de correspondência fictícia, com critérios e campos declarados e nomes repetidos; incluir ausência opcional e origem inválida em cenário independente. Quatro entregas: dicionário e validação; seleção e fonte preparada; modelo e documentos previstos; reconciliação, diagnóstico e rubrica. Solução separada, resultados completos e testes discriminantes. Prática Word opcional e sem dados reais. Projeto não exige automação, envio, impressão ou outros softwares. Após seis unidades, auditoria integral.

## Critérios de aprovação

Objetivos, explicações, exemplos, exercícios com pistas/soluções, síntese e registro de fontes/limites por unidade. Conferir computacionalmente quando pertinente seleções, derivação e reconciliação, distinguindo modelo independente de execução Word/Writer. Preservar terminologia acadêmica e distinção de versões. Atividades avaliam transformação verificável, não apenas cliques ou repetição de atalhos. Não atribuir IDs de runtime, alterar manifesto ou misturar com banco transversal. Registrar limitações de fonte e teste.

Unidade A publicada: [Do cadastro ao contrato de campos](multidisciplinas-dado-documento-A.md), oito capítulos e nove atividades. CI do planejamento aprovada (46536235128). Contrato estrutural e política de ausência/ambiguidade explicitados; S0, doze alterações isoladas e três testes estruturais conferidos por modelo independente. Unidade B publicada: [Selecionar destinatários sem perder identidade](multidisciplinas-dado-documento-B.md), oito capítulos e nove atividades. CI da unidade A aprovada (46537475915). Fonte L01 preparada com D001,D002,D006 e quatro colunas; condições, filtros defeituosos, multiplicidade, conteúdo e lote vazio/inválido conferidos em modelo independente. Unidade C publicada: [Construir um documento parametrizado](multidisciplinas-dado-documento-C.md), oito capítulos e nove atividades. CI da unidade B aprovada (46538059664). Modelo M01 especificado, quatro campos mapeados, três previsões completas e testes de associação/parametrização em modelo independente; nenhuma mesclagem Word executada. Unidade D publicada: [Da fonte à mala direta](multidisciplinas-dado-documento-D.md), oito capítulos e nove atividades. CI da unidade C aprovada (46538933422). Roteiro Word 2016 baseado em 505, fonte L01/modelo M01, três previsões e verificações de seleção/associação; execução Word não realizada. Unidade E publicada: [Verificar, versionar e distribuir](multidisciplinas-dado-documento-E.md), oito capítulos e nove atividades. CI da unidade D aprovada (46539639730). Matriz de reconciliação, versões, testes discriminantes e revisão de entrega; treze verificações independentes (incluindo estrutura editorial), sem execução Word. Unidade F publicada: [Projeto integrador: correspondências verificáveis](multidisciplinas-dado-documento-F.md), oito capítulos e quatro entregas. CI da unidade E aprovada (46541017306). S1/L02/M02, quatro documentos previstos, oito cenários e vinte verificações independentes incluindo estrutura editorial; sem execução Word. Produção inicial concluída: 48 capítulos, 45 exercícios avulsos e um projeto. Auditoria concluída: [relatório editorial](multidisciplinas-dado-documento-auditoria.md). CI da unidade F aprovada (46541876062). Próxima trilha: Diagnóstico sem adivinhação.
