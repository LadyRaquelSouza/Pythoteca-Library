# Do arquivo ao dado persistente — F. Projeto integrador P01

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas101,103,303,307,308,402,501,505,601,602,608; A–E. Etapa 6. Entrega escrita suficiente; Java opcional.

## Objetivos

- Integrar operações de cadastro, representação, persistência e recuperação em contrato único.
- Distinguir estado em memória, versão gravada e backup verificado.
- Elaborar testes com evidências e critérios de avaliação reproduzíveis.
- Reconhecer limites do modelo e da validação.

## 1. Questão integradora e recuperação das bases

Um inventário fictício de materiais de bancada precisa sobreviver ao encerramento normal do programa e permitir recuperação de versões anteriores. O objetivo não é construir um sistema comercial: é demonstrar, com evidências, que entradas, regras, estados e operações de arquivo formam um contrato coerente.

Recupere 101 e 103 (entrada, processamento, saída, memória e armazenamento), 303 e 307 (referências, encapsulamento, conversões e exceções), 308 (mensagem Salvar não é persistência), 402 e 501 (arquivos, caminhos e recuperação), 505 (proteção), 601 e 602 (serviços de SGBD, esquema e estado) e 608 (integridade). As unidades A–E fornecem os mecanismos autorais de integração. Não é necessário SQL, GUI, NetBeans, outra Multidisciplina ou alterações no sistema.

Entrega escrita suficiente: produzir quatro artefatos identificados, com pseudocódigo e rastros verificáveis. Implementação Java 8 é opcional e deve reutilizar SnapshotP01 e GravacaoP01 originais. Não use dados reais.

## 2. Entrega 1 — contrato e rastros de estado

Especifique item imutável: ID inteiro 1–9999, descrição ASCII de 1–40 caracteres, letras A–Z/a–z, algarismos e espaços simples internos, quantidade inteira 0–999. IDs únicos; descrição pode repetir. Até 20 itens, estado vazio válido. ID não muda; cadastrar exige ausência, atualizar quantidade e retirar exigem existência. Toda operação inválida preserva o estado. Não existe histórico de empréstimos, dinheiro ou edição simultânea.

Distinga M (estado em memória, ou ainda não inicializado), P (snapshot principal, ausente, válido, inválido ou inacessível) e B (versão independente verificada). Estado vazio válido não equivale a ausência. Uma alteração em M não muda P nem B. Defina edição não gravada pela diferença de conteúdo canônico entre M e a última versão conhecida; um M recém-criado com P ausente ainda não possui versão persistida, mesmo quando vazio; após erro inesperado de I/O, a situação de P pode ser desconhecida e exige inspeção.

| Ação sequencial | M | P | B |
|---|---|---|---|
| Criar explicitamente em memória, destino ausente confirmado | vazio | ausente | ausente |
| Cadastrar 1, Cabo USB, 3 | 1:3 | ausente | ausente |
| Salvar com sucesso | 1:3 | 1:3 | ausente |
| Criar backup v001 verificado | 1:3 | 1:3 | 1:3 |
| Atualizar quantidade para 5 | 1:5 | 1:3 | 1:3 |
| Cadastrar ID 1 novamente | 1:5 | 1:3 | 1:3 |
| Falha simulada antes do move | 1:5 | 1:3 | 1:3 |
| Salvar com sucesso | 1:5 | 1:5 | 1:3 |
| Encerrar e reabrir, carregar com sucesso | 1:5 | 1:5 | 1:3 |
| Preservar P em v002 e restaurar v001 | 1:3 | 1:3 | v001=1:3; v002=1:5 |

A última linha pressupõe restauração autorizada e substituição atômica suportada. Não confundir ausência confirmada com falha de acesso. Entregue uma tabela adicional com retirada de item existente, tentativa de retirar inexistente, quantidade zero e rejeição de quantidade negativa. Justifique pré-condições e pós-condições.

## 3. Entrega 2 — representação e validação

Reproduza o contrato P01 v1: UTF-8 estrito, sem BOM, LF inclusive final, cabeçalho P01, registros id;descricao;quantidade, ordem crescente de ID, números ASCII canônicos sem sinal ou zeros iniciais (exceto quantidade zero), sem linhas em branco, no máximo 20 registros e 2048 bytes. Estado vazio é exatamente P01 seguido de LF, quatro bytes. Não confundir extensão com formato.

Exemplo de entrada em memória na ordem 2,1: (2,Adaptador,0), (1,Cabo USB,3). Snapshot resultante (cada linha inclusive a última termina em LF):

```text
P01
1;Cabo USB;3
2;Adaptador;0
```

São 31 bytes: 4 + 13 + 14. A leitura deve limitar bytes antes de decodificar, rejeitar UTF-8 malformado, validar estrutura, gramática, domínios, ordem e unicidade, construir candidato isolado e somente então retornar. Não corrigir silenciosamente espaços, CRLF ou zeros iniciais. Comparar bytes canônicos após ida e volta; validade formal não comprova verdade ou atualidade.

Entregue dois snapshots válidos (um vazio), quatro inválidos com motivo diferente e pseudocódigo de validação ou referência explicada ao SnapshotP01 de C. Demonstre que rejeitar a última linha inválida não publica linhas anteriores.

## 4. Entrega 3 — operações e persistência

Use uma estrutura de coleção encapsulada; objetos Item imutáveis podem ser compartilhados, mas devolver uma cópia da coleção impede que o chamador altere diretamente a estrutura interna. Construir uma coleção candidata antes de publicar cada alteração. Em Java opcional, SnapshotP01.Item é imutável e SnapshotP01.codificar verifica o conjunto; não modificar as fontes das unidades C/D.

Pseudocódigo de referência (descritivo, não executável):
```text
CADASTRAR(item):
    exigir M inicializado
    exigir item válido, ID ausente e tamanho(M) < 20
    candidato = cópia de M + item
    validar candidato integralmente
    M = candidato

ATUALIZAR_QUANTIDADE(id, q):
    exigir M inicializado, ID existente e q no domínio
    candidato = cópia de M com novo Item de mesmo ID e descrição
    validar candidato integralmente
    M = candidato

RETIRAR(id):
    exigir M inicializado e ID existente
    candidato = cópia de M sem item de ID informado
    validar candidato integralmente
    M = candidato

CARREGAR:
    resolver edição não gravada com decisão explícita
    candidato = SnapshotP01.ler(P)
    M = candidato

SALVAR:
    exigir M inicializado e destino autorizado
    exigir P ausente confirmado ou versão válida conhecida
    GravacaoP01.salvar(P, M, ação vazia)
    confirmar sucesso e registrar versão conhecida
```

Criação explícita inicia M vazio apenas após confirmar ausência de P no recorte controlado. Carregar distingue ausência, acesso negado e erro de formato; nenhuma falha atribui lista vazia. Se P inválido ou desconhecido, bloquear salvamento ordinário até investigação ou restauração explícita. A verificação do destino não é proteção contra corrida; o modelo é sequencial e sem agente externo. Se uma operação falhar, interromper seu fluxo, preservar M e informar diagnóstico. Não confirmar salvamento antes do retorno normal. Em erro inesperado de movimento, marcar P como desconhecido. Encerrar com edição não gravada exige decisão de descartar, cancelar ou salvar com sucesso; nunca salvar automaticamente por fechar janela.

Explique criação, consulta por ID e listagem (retornar cópias ou valores imutáveis), as três operações de edição, carregar e salvar. Interface textual ou descrição de eventos basta; eventual interface Swing não deve concentrar validação nem inventar confirmação. A revisão de compatibilidade interna fica pendente.

## 5. Entrega 4 — backup e restauração

Defina periodicidade, identificação das versões, local independente e controle de acesso. Uma política fictícia aceitável: ao fim de cada sessão com alterações gravadas, criar versão nova verificada; manter as últimas cinco sessões e uma cópia independente, revisar retenção antes de remover versões. Isso é escolha do laboratório, não regra universal. Explicite perda aceitável e tempo de recuperação pretendido, sem prometer prazos não medidos.

BACKUP: ler e validar P com limite de C; codificar; escrever em caminho novo distinto usando criação exclusiva; reler, validar e comparar bytes canônicos; registrar versão e evidência somente após sucesso. Se houver falha, não declarar cópia utilizável nem apagar versão anterior. Arquivo incompleto não aprovado deve ser isolado. Não confundir hash com autenticidade; referência precisa ser confiável.

RESTAURAR: selecionar versão explicitamente, validar e conferir referência; resolver edição não gravada; preservar P válido em nova versão verificada ou preservar evidência de P inválido quando possível; se preservação necessária falhar, interromper para decisão; chamar GravacaoP01.salvar com candidato; só publicar M e confirmar após retorno normal. B original nunca é destino de gravação. Se falhar antes do move, P anterior permanece nas hipóteses do laboratório; se erro inesperado durante move, investigar P sem publicar M. Não apagar P para contornar falta de suporte.

Apresente plano de backup, procedimento de restauração em destino temporário, registro de evidência e limites. Compare com serviços de recuperação de SGBD e AutoRecuperação do Word; não confundir proteção de edição, criptografia, disponibilidade e integridade. Não implementar criptografia própria.

## 6. Matriz de testes e evidências

A matriz é prevista, não executada nesta unidade. Cada teste deve registrar entrada, estado anterior, ação, resultado esperado, estado posterior e evidência. Na entrega escrita, preencher resultados esperados e marcar execução não realizada. Na implementação opcional, registrar resultados observados separadamente e indicar ambiente.

| ID | Caso | Critério esperado |
|---|---|---|
| T01 | Ida e volta, ordem de entrada 2,1 | bytes canônicos iguais; IDs 1,2 |
| T02 | Estado vazio | exatamente 4 bytes; lista vazia válida |
| T03 | 20 itens e tentativa do 21º | 20 aceitos; excesso rejeitado; M intacto |
| T04 | 2049 bytes | rejeição antes de decodificar |
| T05 | ID repetido em M ou snapshot | rejeição sem publicação |
| T06 | IDs fora de ordem no snapshot | rejeição, não reordenar entrada inválida |
| T07 | P ausente | informar ausência; criação somente explícita |
| T08 | UTF-8 malformado (C3 28 hexadecimal) | rejeição |
| T09 | BOM antes de P01 | rejeição |
| T10 | CRLF | rejeição |
| T11 | Última linha sem LF | rejeição integral |
| T12 | ID 01 ou quantidade 00 | rejeição |
| T13 | ID 0, quantidade -1/1000, descrição inválida | rejeição |
| T14 | Atualizar/retirar ID inexistente | M intacto |
| T15 | Falha simulada antes do move | P bytes anteriores; M mantido; temporário limpo se possível |
| T16 | Substituição real suportada | P canônico novo, releitura correta, ausência de temporário |
| T17 | Provedor recusa atomicidade | sem fallback; não confirmar; inspecionar P |
| T18 | Backup em nome existente | não sobrescrever versão |
| T19 | Backup válido diferente da referência | rejeitar verificação |
| T20 | Restauração válida | preservar P anterior, B intacto, M=P candidato após sucesso |
| T21 | Restauração inválida | M/P/B intactos |
| T22 | Restauração falha antes do move | M/P/B de origem intactos; uma nova versão de preservação já concluída pode permanecer; verificar temporários |
| T23 | Erro inesperado de movimento | M não publicado; P sob investigação |
| T24 | Falha de acesso na leitura | não interpretar como ausência ou vazio |
| T25 | Cópia da coleção modificada externamente | estrutura interna preservada |
| T26 | Encerrar com edição não gravada | decisão explícita; sem salvamento automático |

Para T04 usar arquivo fictício de 2049 bytes; o domínio atual restringe snapshots válidos a tamanho menor que 2048, portanto não inventar um snapshot válido exatamente no limite. T17, T23 e T24 podem ser analisados por contrato, sem provocar falhas de sistema ou modificar permissões. T15/T22 podem usar a injeção de D. Para T16 registrar suporte real observado; não substituir teste real por simulação e chamá-lo de sucesso. Limpar somente arquivos próprios em diretório temporário; não testar queda de energia, discos reais ou concorrência.

Exemplo de evidência para T15: antes, M=5 e P=3; lançar IOException antes de mover; esperar M=5, P=3, nenhuma entrada temporária remanescente após limpeza normal. Comparar bytes de P e inventário de entradas, não apenas texto do erro. A unidade D demonstrou esse cenário no CI, mas isso não constitui execução de uma implementação nova de F.

## 7. Atividades de revisão e avaliação

### F1. Estado
M=5, P=3, B=2; atualizar M para 7 muda quais estados?
Pista: Operação em memória.
Solução: Só M=7.

### F2. Identidade
Cadastrar ID existente com descrição diferente é válido?
Pista: ID único.
Solução: Não; M intacto.

### F3. Zero
Quantidade zero exige retirar item?
Pista: Domínio.
Solução: Não; zero é válido.

### F4. Cópia
Por que retornar cópia da lista?
Pista: Referências e encapsulamento.
Solução: Evita alteração externa da estrutura interna; itens imutáveis podem ser compartilhados.

### F5. Formato
P01 sem registros e sem LF é válido?
Pista: Representação exata.
Solução: Não; precisa de LF.

### F6. Ordem
Snapshot com IDs 2 e 1 deve ser corrigido na leitura?
Pista: Canonicidade.
Solução: Não; rejeitar.

### F7. Limite
Por que verificar 2049º byte?
Pista: Leitura limitada.
Solução: Detecta excesso sem carregar todo arquivo.

### F8. Ausência
Toda IOException permite criar inventário vazio?
Pista: Distinguir causas.
Solução: Não; criação explícita após ausência confirmada.

### F9. Publicação
Última linha inválida, primeira válida. Publicar primeira?
Pista: Candidato integral.
Solução: Não.

### F10. Salvar
Mensagem de sucesso pode anteceder o move?
Pista: Confirmação.
Solução: Não.

### F11. Fallback
Provedor recusa ATOMIC_MOVE; apagar P resolve corretamente?
Pista: Contrato D.
Solução: Não; falhar explicitamente.

### F12. Incerteza
Erro inesperado durante move prova P antigo?
Pista: Limites.
Solução: Não; inspecionar P.

### F13. Versão
Backup v001 existe. Criar outro com mesmo nome?
Pista: Criação exclusiva.
Solução: Não; escolher nome novo.

### F14. Hash
Hash junto da cópia prova autenticidade?
Pista: Referência confiável.
Solução: Não.

### F15. Restaurar
M=7, P=5, B=3; restauração autorizada e bem-sucedida após preservar P. Resultado?
Pista: Publicar após move.
Solução: M=P=3; B intacto; versão preservada=5.

### F16. Falha
Mesmo cenário, falha antes do move. Resultado?
Pista: Modelo controlado.
Solução: M=7, P=5, B=3; eventual versão adicional de preservação já concluída permanece.

### F17. Evidência
Teste relata apenas mensagem de erro. Suficiente?
Pista: Comparar estado.
Solução: Não; verificar bytes, estado e entradas conforme caso.

### F18. Escopo
CI de C/D garante compatibilidade Swing e durabilidade física?
Pista: Ambiente e limites.
Solução: Não; testes específicos e revisão futura necessários.

## 8. Síntese e encerramento

Concluir com relatório que relacione as quatro entregas. Um sistema pode validar itens e ainda destruir o arquivo ao salvar; pode salvar corretamente e ainda não ter backup; pode possuir backup e não conseguir restaurar. A qualidade depende de contratos, mecanismos e evidências coerentes.

Rubrica proposta (100 pontos): entrega 1, 25 (domínio 10, pré/pós-condições 8, rastros 7); entrega 2, 25 (formato 10, validação integral 10, exemplos 5); entrega 3, 25 (edição encapsulada 10, carregar/salvar e tratamento de falhas 15); entrega 4, 25 (backup/restauração 10, matriz e evidências 10, limites 5). A entrega escrita recebe a mesma pontuação possível que a implementação opcional. Não penalizar ausência de execução quando identificada honestamente. Exigir correção antes de considerar domínio demonstrado se solução publica candidato inválido, confunde ausência e corrupção, usa fallback destrutivo, sobrescreve backup silenciosamente ou confirma sucesso indevido; a rubrica não converte riscos críticos em aprovação automática.

Checklist final: quatro entregas identificadas, contrato P01 intacto, casos normais e limites, falhas explícitas, distinção M/P/B, fontes e limitações. Nenhum requisito de Swing, SQL, arquivos reais ou outra trilha. Próxima etapa editorial: décima primeira auditoria transversal A–F.

## Registro editorial

Reconsultados módulos [101](../../modules/aula101.json), [103](../../modules/aula103.json), [303](../../modules/aula303.json), [307](../../modules/aula307.json), [308](../../modules/aula308.json), [402](../../modules/aula402.json), [501](../../modules/aula501.json), [505](../../modules/aula505.json), [601](../../modules/aula601.json), [602](../../modules/aula602.json) e [608](../../modules/aula608.json); apostilas originais não reabertas. Projeto, rastros, rubrica e matriz autorais. 26 casos previstos, não executados nesta unidade; pseudocódigo sem novo ponto de entrada Java. Reutilização de C/D, sem alterar fontes. Auditoria transversal: explicitada a ausência de versão persistida no estado recém-criado e a possibilidade de uma versão adicional preservada após falha de restauração. Sem testes de JVM 8 real, NetBeans, Swing, runtime interno, concorrência, durabilidade física ou permissões reais. Revisão Java/Swing após estabilização da Pythoteca 2 permanece pendente. Manifestos, runtime e banco transversal preservados.
