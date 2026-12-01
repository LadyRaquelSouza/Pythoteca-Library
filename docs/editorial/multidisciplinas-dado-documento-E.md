# Do dado ao documento — E. Verificar, versionar e distribuir

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas504 (revisão, comentários, alterações e acessibilidade), 505 (mala direta, proteção e formatos), 607 (identidade), 608 (integridade); unidade D.
**Áreas:** Tecnologia da Informação, Modelagem de Dados e Lógica. Atividades por escrito; não realizar envio, impressão ou distribuição real.

## Problema condutor

A mala direta aparentemente produziu três convites. Entretanto, duas cartas pertencem a D001 e nenhuma pertence a D006. Em outro lote, os três IDs estão corretos, mas duas saudações foram trocadas. Como demonstrar que o resultado corresponde ao contrato, conservar a origem e preparar uma versão apropriada para entrega?

## Objetivos

- Reconstruir a correspondência entre origem, fonte preparada, modelo e documentos.
- Verificar completude, multiplicidade, identidade e conteúdo separadamente.
- Distinguir revisão textual, conferência estrutural e consistência dos dados.
- Identificar versões dos insumos e resultados sem confundir atualização com geração.
- Propor correções localizadas, regerar e conferir resultados.
- Preparar uma entrega individualizada com minimização de dados e revisão de privacidade.

## 1. O que significa um lote correto?

Recuperação de 607 e 608: um identificador distingue ocorrências; integridade preserva restrições declaradas, não garante a verdade de todos os fatos. A aula505 orienta conferir destinatários, filtros e campos antes de distribuir. A aula504 distingue revisão de texto, comentários, alterações e acessibilidade.

O lote L01 foi definido a partir de S0 válido: somente turma A, situação ATIVO e autorização SIM. A fonte preparada contém D001,D002,D006, cada qual uma vez. M01 define conteúdo comum e quatro campos variáveis. Não há autorização de envio real.

Condições para aprovação conceitual do resultado:

- A fonte esperada provém da origem validada e dos critérios declarados.
- Cada ID elegível tem exatamente um documento lógico; nenhum ID indevido aparece.
- Cada documento apresenta os quatro valores corretos do mesmo registro e o conteúdo comum previsto.
- O resultado corresponde às versões pretendidas da fonte e do modelo.
- A conferência não substitui a revisão visual, estrutural e de privacidade dos arquivos reais.

A correspondência um a um entre IDs esperados e documentos lógicos é uma bijeção quando cada ID possui exatamente um documento e cada documento pertence a exatamente um ID esperado. Ter a mesma quantidade é necessário, mas não suficiente. A verificação da bijeção também não basta para provar que o conteúdo de cada documento está correto.

## 2. Matriz de reconciliação

Recupere a fonte de referência L01:

| ID | Nome esperado | Turma | Saudacao esperada na fonte |
|---|---|---|---|
| D001 | Marina Lopes | A | Olá, Marina Lopes |
| D002 | Marina Lopes | A | Prezada Marina Lopes |
| D006 | Joana Luz | A | Prezada Joana Luz |

A matriz de conferência usa os IDs da fonte esperada como referência, e não apenas os encontrados na saída. Registre também os IDs inesperados e os documentos cujo identificador está ausente ou ilegível. A ordem dos documentos pode variar; conferir por ID. A ordem crescente continua convenção de apresentação da trilha, não prova de identidade.

Exemplo de saída hipotética R1: três documentos lógicos, em posições P1,P2,P3, respectivamente D001,D001,D002, com textos individuais corretos para os IDs que apresentam.

| ID esperado | Documentos encontrados | Quantidade esperada | Observada | Diagnóstico |
|---|---|---:|---:|---|
| D001 | P1,P2 | 1 | 2 | Duplicado |
| D002 | P3 | 1 | 1 | Identidade/multiplicidade corretas |
| D006 | nenhum | 1 | 0 | Omitido |

Total esperado 3, observado 3; lote reprovado. P1,P2,P3 são etiquetas de correspondências, não números de página. Não eliminar uma carta duplicada e declarar aprovação: ainda falta D006. Investigar fonte, seleção e escopo da conclusão, corrigir causa e regerar.

Exemplo R2: D001,D002,D006 aparecem uma vez, mas D001 apresenta Prezada Marina Lopes! e D002 apresenta Olá, Marina Lopes!. A matriz de identidade passa; a comparação de valores falha nos dois IDs. O nome igual não explica nem autoriza a troca.

## 3. Conferir o conteúdo por associação

A matriz seguinte representa a previsão correta, não uma execução Word observada. A identificação deve ser extraída do próprio conteúdo da correspondência, não apenas de seu nome de arquivo ou posição.

| ID | Nome no convite | Turma | Saudação no convite | Resultado textual previsto |
|---|---|---|---|---|
| D001 | Marina Lopes | A | Olá, Marina Lopes! | Conforme |
| D002 | Marina Lopes | A | Prezada Marina Lopes! | Conforme |
| D006 | Joana Luz | A | Prezada Joana Luz! | Conforme |

Além da tabela, conferir as partes fixas: CONVITE — SESSÃO DE ORIENTAÇÃO; frase de convite; data 10/12/2026, horário 14h, local Sala de estudos (instituição fictícia); encerramento Coordenação acadêmica — exercício fictício. O campo turma aparece dentro da frase, a saudação inclui a exclamação externa ao campo e o ID mantém o prefixo e os três algarismos. Nenhum marcador do modelo deve restar sem substituição. Não expor situação, autorização ou dados de outros destinatários.

Verificar valores de origem não equivale a aprovar texto automaticamente. Um nome válido pode ser marcado como erro pelo corretor; não alterá-lo sem evidência. Um texto sem erros ortográficos pode conter ID errado. A aula504 distingue revisão ortográfica/gramatical e revisão de sentido. Alt+F7 é o atalho documentado no manual Bradesco para correção contextual; não presumir equivalência em outros idiomas/editores.

Para este cenário, a comparação textual pode ignorar diferenças de apresentação entre parágrafos da data e horário que C explicitamente admite, mas não pode ignorar valores, rótulos, pontuação requerida ou ordem lógica. Não normalizar zeros, nomes, ou campos de modo que esconda erros. Um teste que compara texto canônico não verifica formatação real.

## 4. Versões e rastreabilidade

Identificar a origem, os critérios, a fonte preparada, o modelo e cada execução de geração. Convenção autoral de exemplo (rótulos, não arquivos efetivamente criados):

| Artefato ou regra | Versão inicial | Função |
|---|---|---|
| Cadastro S0 | S0-v1 | Origem validada de seis registros |
| Critério L01 | L01-c1 | Turma A E ATIVO E SIM |
| Fonte preparada | L01-f1 | Três registros e quatro campos |
| Documento principal | M01-v1 | Texto comum e associações |
| Resultado | L01-r1 | Geração hipotética com f1 e v1 |

Ficha de rastreabilidade: ID do lote; referência de origem e versão; regra de seleção; versão da fonte; versão do principal; escopo escolhido na conclusão; identificação da saída; data da geração, se realizada; ambiente, se realizado; IDs esperados e encontrados; resultados de conferência e pendências. Registrar “não executado” nos campos relativos à execução manualmente prevista.

Cenário independente: a origem corrige legitimamente o nome de D006 de Joana Luz para Joana da Luz, mantendo o mesmo ID e tratamento. Registrar S0-v2, manter L01-c1, derivar L01-f2 com nome Joana da Luz e saudacao Prezada Joana da Luz. M01-v1 pode continuar se o conteúdo comum e as associações não mudaram. Nova saída L01-r2 deve referenciar f2 e v1. A saída antiga r1 permanece vinculada a f1; não a tratar como atual. Comparada ao contrato de f1, a carta antiga pode estar correta; comparada ao contrato de f2, está desatualizada. Não confundir erro original com versão antiga.

Se mudar somente a data do evento, uma nova versão do principal pode ser necessária sem alterar a fonte. A versão do documento não precisa mudar só porque mudou a fonte; o registro da geração associa as versões efetivamente usadas. Não presumir que nome de arquivo, data de modificação ou rótulo de versão isolado prove identidade de conteúdo. Guardar referências e conferir os insumos reais. Não sobrescrever o original ou a única cópia de trabalho.

A aula505 distingue salvamento, exportação, recuperação automática e cópia de segurança. Esta unidade trata rastreabilidade do lote, não um sistema completo de backup ou controle de versões; esses assuntos serão aprofundados em trilhas próprias.

## 5. Testes discriminantes e correção

Os cenários abaixo são independentes, partem da referência L01/M01 e são hipotéticos. Não são mensagens ou falhas efetivamente observadas no Word.

| Defeito | Evidência que o revela | Ação proposta |
|---|---|---|
| ID D001 aparece como D1 | Comparação exata do identificador | Conferir fonte/importação/campo; preservar zeros |
| Nome e ID trocados | Comparar rótulos e valores em D001 | Corrigir associação no principal |
| D003 incluído indevidamente | Comparar IDs esperados e observados | Conferir critério e fonte usada |
| D001 duplicado, D006 omitido | Matriz de multiplicidade por ID | Investigar combinação/seleção/escopo |
| Saudação ausente em D001 | Campo derivado obrigatório e valor esperado | Corrigir derivação ou associação |
| Resultado de f1 apresentado como f2 | Ficha de versões e texto de D006 | Gerar com fonte e modelo corretos |
| Marcador «nome» presente na saída | Leitura do documento lógico | Conferir inserção funcional do campo |
| Data fixa substituída por outra data | Comparar conteúdo comum de M01 | Corrigir texto ou campo indevido |
| Texto cortado ou sobreposto na página | Inspeção visual do arquivo real | Ajustar layout e revisar todos os resultados |

Não afirmar que esses sintomas identificam causa única. Um ID incorreto pode ter origem na fonte, na importação, no modelo ou em edição posterior. A correção deve seguir a evidência, não uma tentativa aleatória.

Fluxo: registrar esperado e observado; localizar a etapa; verificar hipótese; corrigir a fonte apropriada ou o principal em cópia identificada; validar novamente; regerar lote; repetir conferências. Se uma falha é somente do arquivo exportado, comparar o resultado editável e a exportação. Não editar apenas o PDF ou uma carta isolada e concluir que a origem está corrigida.

## 6. Revisão e preparação para entrega

Recuperação de 504/505: comentários registram observações; Controle de Alterações registra edições que podem ser aceitas ou rejeitadas. Ocultar marcas não remove o histórico. Comparar documentos identifica diferenças, mas não decide automaticamente quais são corretas. A revisão deve ler nomes, códigos, valores, texto comum, estilo e ordem de leitura. Verificação de acessibilidade identifica possíveis barreiras, não certifica acessibilidade completa.

A preparação de uma versão de entrega exige mais do que conformidade textual. Conferir o destinatário correspondente ao conteúdo, evitar entregar um DOCX/PDF agregado contendo convites de terceiros e não compartilhar a fonte de dados ou o principal vinculado. Se dividir um resultado agregado em arquivos individuais, reconferir cada arquivo, seus limites e conteúdo. O exercício não exige criar arquivos reais nem enviá-los.

Examinar comentários, alterações pendentes, propriedades e informações ocultas, inclusive dados de outras pessoas, preservando a versão de trabalho quando necessário. Restringir edição, marcar como final e senha de abertura com criptografia têm finalidades diferentes; PDF não garante confidencialidade nem impossibilidade de edição. Não habilitar macros desconhecidas. Não exigir configurar senha, criptografia ou instalar ferramenta nesta atividade.

DOCX mantém estrutura editável; PDF pode ser escolhido para leitura e distribuição. Conferir paginação, fontes, tabelas, links, campos e legibilidade no resultado exportado. Não pressupor que converter preserva tudo. A proteção da entrega real depende de acesso apropriado e autorização; nosso campo autorizacao é apenas regra fictícia de elegibilidade, não permissão de transmissão.

Checklist de decisão: origem válida; fonte correta; associação de campos; IDs exatamente uma vez; texto comum e valores corretos; versões rastreadas; layout e acessibilidade verificados quando houver arquivo; revisão de comentários/alterações e propriedades; destinatário e escopo de entrega conferidos. Para atividade escrita, marcar itens de arquivo como não verificados, não como aprovados. Aprovação textual prevista não é liberação real para distribuição.

## 7. Atividades de aplicação

Nove atividades autorais opcionais. Casos independentes, sem execução externa obrigatória.

### E1. A quantidade que engana
Resultado com IDs D001,D001,D002. Construa a matriz de multiplicidade.
Pista: inclua também o ID esperado ausente.
Solução: D001=2, D002=1, D006=0. Três documentos, mas um duplicado e um omitido. Reprovar.

### E2. Identidade sem conteúdo
Os três IDs estão corretos e únicos, porém D001 e D002 recebem saudações trocadas. A bijeção é satisfeita? O lote é correto?
Pista: distinguir correspondência de valores.
Solução: sim, bijeção por ID; não, conteúdo incorreto para os dois. Corrigir a associação/derivação com evidência e reconferir.

### E3. ID truncado e excluído
A saída contém D1,D002,D003, em vez de D001,D002,D006. Liste ausentes e inesperados sem corrigir automaticamente.
Pista: compare códigos exatos.
Solução: ausentes D001,D006; inesperados D1,D003. D1 não satisfaz o formato. D003 é ID válido na origem, mas inelegível. Conferir causas; não completar zeros automaticamente.

### E4. Versão de origem
Após correção legítima de Joana Luz para Joana da Luz, quais versões mudar segundo a seção 4? Qual saudação esperada?
Pista: preservar ID e separar regra, fonte, modelo e resultado.
Solução: S0-v2, L01-f2 e L01-r2; L01-c1 e M01-v1 permanecem se inalterados. D006: Prezada Joana da Luz! no convite.

### E5. Data fixa alterada
O evento fictício muda de 10/12/2026 para 11/12/2026, sem mudança na fonte. O que precisa ser atualizado?
Pista: data pertence ao principal.
Solução: criar M01-v2 com nova data e nova saída que referencie f1 e v2 (partindo do cenário inicial); manter origem, critério e fonte se inalterados. Conferir todos os convites. Não confundir com o cenário independente de E4.

### E6. Ocultar não é remover
Um documento tem comentários e alterações pendentes ocultos na visualização. Está pronto para entrega?
Pista: aula504.
Solução: não há evidência suficiente. Revisar comentários e alterações, aceitar/rejeitar de forma fundamentada e remover informações de revisão desnecessárias na cópia de entrega, preservando a versão de trabalho. Conferir novamente.

### E7. Um PDF para três pessoas
O resultado agregado foi exportado para PDF e contém os três convites. O estudante propõe compartilhar o arquivo inteiro com cada destinatário. Avalie.
Pista: formato e escopo de acesso são distintos.
Solução: não compartilhar o agregado como correspondência individual. Preparar somente a parte destinada a cada pessoa, conferir limites, identidade e informações ocultas. PDF não é garantia de confidencialidade. Não enviar nada neste exercício.

### E8. Revisão incompleta
Os valores textuais estão corretos, mas não houve arquivo Word nem exportação efetiva. Como registrar o resultado?
Pista: separar previsto, observado e não verificado.
Solução: conformidade textual prevista; execução Word não realizada; layout, paginação, acessibilidade e metadados não verificados. Não declarar aprovação de arquivo inexistente.

### E9. Transferência: lote vazio
Uma origem válida não possui elegíveis. O resultado contém uma carta de lote anterior. Qual decisão?
Pista: zero esperado; versão e identidade.
Solução: reprovar a saída, pois qualquer carta é inesperada; identificar resultado antigo e registrar lote válido vazio, sem gerar convite. Origem inválida seria interrupção, não lote vazio aprovado.

## 8. Síntese e continuidade

Reconciliação significa demonstrar correspondência entre o que deveria ser produzido e o que foi encontrado, por identidade, multiplicidade, conteúdo e versão. Revisão documental acrescenta estrutura, legibilidade e privacidade. Nenhuma contagem, ferramenta ou formato isolado substitui essas evidências.

Na unidade F, aplicaremos o fluxo completo a um novo conjunto fictício, produzindo contrato, seleção, fonte, modelo, previsões e relatório de conferência. A prática externa seguirá opcional.

## Registro editorial

Reconsultados capítulos pertinentes de 504,505,607,608, plano e trechos de B/C/D. Recuperação: revisão, comentários, comparação, proteção, formatos, identidade e integridade. Complemento autoral: matriz de reconciliação, versões, testes e critérios de entrega. Nove exercícios próprios. Verificação independente em JavaScript de multiplicidade, conteúdo, versões, ID truncado, destinatário indevido, marcador, data, lote vazio e cenários de saída. Não executado Word/Writer, não testados layout, acessibilidade, metadados, exportação ou proteção reais. Não reabertas apostilas originais. Sem envio, impressão, IDs de runtime ou alteração de manifesto/banco transversal.
