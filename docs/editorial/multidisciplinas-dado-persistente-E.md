# Do arquivo ao dado persistente — E. Proteção, backup e restauração

**Estado:** complemento editorial; fora do manifesto distribuído.
**Bases:** aulas402,501,505,601,608,308; A–D. Etapa 6. Entrega escrita suficiente; prática opcional.

## Objetivos

- Distinguir controle de acesso, proteção de documento, criptografia e recuperação.
- Planejar versões independentes e verificar cópias antes de confiar nelas.
- Restaurar snapshots válidos sem publicar estado parcial.
- Avaliar evidências, falhas e limites de recuperação.

## 1. Proteção não é uma única propriedade

A aula 402 distingue copiar, mover, excluir e atalhos; 501 aborda salvamento e recuperação de documentos; 505 distingue proteção de edição e segurança; 601 apresenta serviços de SGBD; 608 trata integridade; 308 mostra um botão Salvar que apenas anuncia sucesso. O plano de backup P01 abaixo é aprofundamento autoral, não procedimento das apostilas.

Confidencialidade significa restringir divulgação; integridade envolve preservar dados contra alterações indevidas e respeitar suas regras; disponibilidade significa poder acessar o que se necessita quando necessário. Recuperabilidade é a possibilidade de reconstruir um estado aceitável após uma perda. Um arquivo criptografado pode estar indisponível se a chave for perdida; um arquivo disponível pode conter dados inválidos. A unidade D tratou consistência de gravação, não todas essas propriedades.

Exemplo: M contém quantidade 5, P contém quantidade 3 e uma cópia B contém quantidade 2. São três estados distintos; a mensagem do botão Salvar não modifica nenhum deles por si mesma.

## 2. Permissões, documentos e criptografia

Autenticação identifica uma identidade; autorização determina quais operações ela pode realizar. Permissões do sistema de arquivos podem controlar leitura, escrita e acesso ao diretório. No Windows existem permissões e propriedades; no Linux, permissões de proprietário, grupo e outros, além de mecanismos adicionais. A capacidade de apagar ou renomear um arquivo depende também do diretório e do sistema; atributo somente leitura não é defesa universal. Não altere permissões reais nem execute comandos privilegiados neste laboratório.

Restringir edição no Word e marcar como final não equivalem a criptografar. Senha de abertura com criptografia adequada tem objetivo distinto de senha de modificação ou aviso de somente leitura. O caminho clássico documentado na aula 505 não deve ser tomado como universal. Criptografia protege confidencialidade quando aplicada corretamente, não substitui backup, e exige gestão e recuperação segura de chaves. Não implementar criptografia própria no P01.

O formato P01 permanece texto simples UTF-8. Não armazenar informações pessoais, credenciais ou segredos no laboratório. Uma pasta de testes controlada não é uma barreira contra adversários.

## 3. Cópia, versão e independência

Uma cópia de trabalho não se torna automaticamente backup confiável. Um atalho aponta para o original; mover não mantém necessariamente a origem; Lixeira depende de contexto; sincronização pode propagar exclusões e corrupção. AutoRecuperação do Word pode recuperar algumas alterações, mas não garante todas nem substitui salvamentos e cópias. No manual Bradesco 2016 PT-BR, Ctrl+B salva e F12 abre Salvar como; Fernando indica Ctrl+S, e a confirmação docente continua pendente.

Um backup versionado preserva estados identificáveis, por exemplo inventario-v001.txt e inventario-v002.txt. Nunca sobrescrever silenciosamente a versão anterior. Cópia no mesmo disco ajuda contra alguns erros lógicos, não contra perda do disco. Planejar cópias em meios ou locais independentes, com acesso restrito e pelo menos uma cópia protegida de alterações simultâneas; a regra prática 3-2-1 (três cópias incluindo original, dois tipos de mídia, uma fora do local) é orientação, não garantia. Sincronização com histórico e retenção pode integrar um plano se suas condições de restauração forem verificadas.

Exemplo: a versão de ontem tem 3 cabos, a de hoje tem 5. A versão antiga pode ser a correta se a edição de hoje foi acidental. Registrar versão, momento, origem e resultado da verificação; definir periodicidade segundo a perda aceitável e tempo necessário para recuperar.

## 4. Verificar antes de confiar

No contrato P01, ler o snapshot persistido com o leitor limitado de C; validar integralmente; recodificar em bytes canônicos; criar uma cópia em destino novo e distinto. Reabrir com o mesmo leitor, revalidar e comparar bytes canônicos. No formato estritamente canônico isso equivale a comparar o conteúdo original validado, sob as hipóteses de ausência de concorrência. Não ler arquivos externos sem limite.

Um hash criptográfico como SHA-256 resume bytes; comparar com digest de referência confiável ajuda a detectar alterações. Hash armazenado junto da cópia e modificável pelo mesmo agente não prova autenticidade. Comparar bytes verifica igualdade, não verdade dos fatos nem atualidade. Validação estrutural identifica violações do contrato, mas não substitui a comparação: dois snapshots diferentes podem ser válidos.

CREATE_NEW rejeita um nome já existente; não garante que uma escrita interrompida deixe uma cópia utilizável. Uma cópia parcial não é backup aprovado. No modelo controlado, preservar versões existentes, registrar tentativa malsucedida e isolar o novo arquivo incompleto para diagnóstico; não o selecionar para restauração. O exemplo escrito abaixo não automatiza a limpeza de um arquivo cujo pertencimento não foi estabelecido.

## 5. Restauração explícita e contrato P01

Escolher conscientemente uma versão, conferir origem e registro de verificação, ler e validar a cópia inteira antes de modificar o destino. Se a cópia é inválida, rejeitar sem mudar M ou P. Se o destino atual é válido, preservar uma versão independente em nome novo antes de substituir; se inválido, preservar evidência separadamente quando possível, sem chamar arquivo inválido de backup aprovado. Se preservação necessária falhar, interromper para decisão explícita. Não sobrescrever um destino de estado desconhecido automaticamente.

Usar a rotina GravacaoP01 de D para preparar temporário e solicitar substituição atômica; não copiar por cima, apagar primeiro ou relaxar o contrato. Só após retorno normal publicar o candidato em M. A falha anterior ao move preserva P no modelo controlado; erro inesperado durante movimento exige inspecionar P. Em nenhum caso de falha publicar o candidato em M. Não prometer durabilidade física. A cópia de origem deve permanecer intacta.

Exemplo resolvido: M=7, P=5, B=3. Após validar B, preservar P=5 em versão independente e restaurar com sucesso, P=3 e M=3; B=3 permanece. Se a restauração falhar antes do move, M=7, P=5 e B=3. A alteração de M não gravada deve ser discutida antes da restauração, para evitar perda silenciosa de edição.

## 6. Laboratório escrito: evidências de recuperação

Entrega escrita suficiente; prática opcional em pasta temporária dedicada com arquivos fictícios, sem links simbólicos, concorrência, arquivos pessoais ou alterações administrativas. Não é necessário Java novo: usar pseudocódigo abaixo e os contratos das rotinas já estudadas. A sintaxe é descritiva, não código executável.

```text
BACKUP(origem, destino_novo):
    candidato = SnapshotP01.ler(origem)
    bytes = SnapshotP01.codificar(candidato)
    criar destino_novo exclusivamente e escrever bytes
    recuperado = SnapshotP01.ler(destino_novo)
    exigir igualdade(bytes, SnapshotP01.codificar(recuperado))
    registrar versão verificada

RESTAURAR(backup_verificado, destino, M):
    candidato = SnapshotP01.ler(backup_verificado)
    conferir referência confiável de verificação
    preservar versão atual ou evidência, conforme política
    GravacaoP01.salvar(destino, candidato, ação vazia)
    M = candidato
    confirmar sucesso
```

Cada etapa que falha interrompe a sequência. Os caminhos de origem, destino e versões são distintos no laboratório; não usar caminhos fornecidos por terceiros. Se houver edição em M, resolver seu destino antes de iniciar. O registro de backup só ocorre após verificação e a publicação de M só após salvamento bem-sucedido.

| Caso | Estado/ação | Resultado esperado |
|---|---|---|
| 1 | P=5 válido; novo B | B=5 verificado; P inalterado |
| 2 | B já existe | Rejeitar nome; B anterior preservado |
| 3 | P inválido | Não aprovar backup |
| 4 | B válido porém diferente da referência | Rejeitar verificação |
| 5 | B truncado sem LF final | Rejeitar restauração; M e P intactos |
| 6 | B=3 válido; M=7, P=5 | Após preservação e sucesso, M=P=3; B intacto |
| 7 | Falha simulada antes do move | M=7, P=5; B intacto |
| 8 | Provedor recusa atomicidade | Sem fallback; M não publicado; verificar P |
| 9 | Erro inesperado no move | M não publicado; investigar P, preservar B |
| 10 | Meio de origem perdido | Recuperação depende de cópia independente acessível |

Nos casos 6 a 9, pressupor decisão explícita sobre edição não gravada e preservação da versão anterior. Para cada caso registrar entrada, estado anterior, ação, resultado esperado, estado posterior e evidência necessária. A tabela é matriz prevista, não execução. Um teste de restauração em destino temporário não prova resistência a todos os defeitos ou disponibilidade do sistema real. O SGBD pode oferecer ferramentas próprias de backup, recuperação e autorização; um snapshot simples não reproduz transações, logs de recuperação ou coordenação multiusuário.

## 7. Atividades de aplicação

### E1. Propriedades
Um arquivo criptografado cuja chave foi perdida está necessariamente disponível?
Pista: Diferencie sigilo e acesso.
Solução: Não; confidencialidade não garante disponibilidade.

### E2. Autorização
Identificar usuário garante que ele pode editar qualquer arquivo?
Pista: Identidade versus permissão.
Solução: Não; autorização limita operações.

### E3. Diretório
Somente leitura no arquivo garante que nunca será removido?
Pista: Considere o diretório.
Solução: Não; exclusão depende também do diretório e do sistema.

### E4. Word
Marcar como final equivale a criptografia?
Pista: Aviso versus proteção de conteúdo.
Solução: Não.

### E5. Chaves
Criptografar dispensa backup?
Pista: Perda de arquivo ou chave.
Solução: Não; cópias e recuperação segura de chaves continuam necessárias.

### E6. Atalho
Criar atalho preserva uma cópia independente?
Pista: Referência.
Solução: Não; depende do alvo.

### E7. Lixeira
Lixeira garante recuperação de toda exclusão?
Pista: Contexto e configuração.
Solução: Não.

### E8. AutoRecuperação
AutoRecuperação do Word substitui backups?
Pista: Intervalo e tipo de falha.
Solução: Não; pode recuperar apenas parte das alterações.

### E9. Atalhos Word
Qual atalho de salvar consta no manual Bradesco e qual em Fernando?
Pista: Contextos acadêmicos distintos.
Solução: Ctrl+B no Bradesco; Ctrl+S em Fernando; confirmação docente pendente.

### E10. Versões
Por que não sobrescrever v001 ao criar v002?
Pista: Erro lógico posterior.
Solução: Para preservar um estado anterior recuperável.

### E11. Independência
Duas cópias no mesmo disco protegem contra perda física desse disco?
Pista: Falha comum.
Solução: Não.

### E12. Sincronização
Sincronizar sem histórico impede propagação de corrupção?
Pista: Mudanças replicadas.
Solução: Não.

### E13. Verificação
Dois snapshots válidos com quantidades 3 e 5 são iguais?
Pista: Validade versus conteúdo.
Solução: Não.

### E14. Hash
Hash modificável junto da cópia prova autoria?
Pista: Referência confiável.
Solução: Não.

### E15. Nome
Destino de backup já existe. Sobrescrever automaticamente?
Pista: CREATE_NEW.
Solução: Não; rejeitar ou escolher nova versão explícita.

### E16. Cópia inválida
B termina sem LF. Restaurar parte válida?
Pista: Validação integral.
Solução: Não; rejeitar sem publicar candidato.

### E17. Rastro
M=7, P=5, B=3. Após restauração bem-sucedida com preservação prévia, quais valores?
Pista: Publicar depois do move.
Solução: M=3, P=3, B=3; versão preservada contém 5.

### E18. Falha
Mesmo rastro, falha antes do move. Quais valores e qual limite da conclusão?
Pista: Hipótese controlada.
Solução: M=7, P=5, B=3; erro inesperado durante move exige inspeção distinta.

## 8. Síntese e continuidade

Proteção é um conjunto de responsabilidades: limitar acesso, preservar integridade, preparar cópias independentes e comprovar recuperação. Cópia existente não equivale a cópia verificada. A restauração é uma operação explícita que reutiliza os contratos de C e D; não publica estado inválido nem confirma sucesso antes da gravação. Em F, integraremos cadastro, persistência e plano de recuperação do P01 sem exigir Swing, banco ou mudança de ambiente.

## Registro editorial

Reconsultados capítulos pertinentes de [402](../../modules/aula402.json), [501](../../modules/aula501.json), [505](../../modules/aula505.json), [601](../../modules/aula601.json), [608](../../modules/aula608.json) e [308](../../modules/aula308.json). Apostilas originais não reabertas. Plano de recuperação e exemplos autorais; dez casos previstos, não executados. Pseudocódigo deliberadamente não executável; nenhum novo ponto de entrada Java. Contratos P01 e fontes C/D preservados. Não testados: permissões reais, mídia independente, criptografia, queda de energia, JVM 8 real, NetBeans, Swing ou runtime interno da Pythoteca 2. Manifestos, runtime e banco transversal preservados.
