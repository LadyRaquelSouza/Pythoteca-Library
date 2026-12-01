# Do arquivo ao dado persistente — B. Arquivos e localização

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas402,501,602; unidade A. Etapa 2. Prática escrita suficiente, manipulação de arquivos fictícios opcional.

## Objetivos

- Distinguir arquivos, diretórios, nomes, extensões, caminhos e atalhos.
- Resolver caminhos absolutos e relativos em exemplos controlados.
- Prever os efeitos de copiar, mover, renomear e excluir.
- Relacionar formato de arquivo a esquema e estado de dados.
- Preparar um espaço de trabalho seguro para o projeto P01.

## 1. Recuperação: organização não é conteúdo

Na aula 402, o Explorador do Windows organiza arquivos e pastas, permite criar diretórios, copiar, mover e renomear. A aula 501 distingue salvar, salvar como e formatos de documentos. A aula 602 distingue representação, esquema e estado, além dos níveis de modelagem. Caminhos e contrato P01 são aprofundamentos autorais.

Arquivo é uma unidade de dados identificada por mecanismos do sistema de arquivos; diretório organiza entradas que permitem localizar arquivos e outros diretórios. A visão de pasta na interface é uma abstração: não representa necessariamente a posição física dos bytes no SSD. Arquivos podem ter metadados como tamanho, datas e permissões; o conteúdo possui significado segundo seu formato. Data de modificação não prova que um documento está correto ou corresponde à última versão pretendida.

Ordenar a lista de arquivos por nome ou tamanho muda a apresentação, não o caminho nem os bytes. Renomear normalmente altera uma entrada de nome, não converte o conteúdo. Copiar pode criar uma segunda ocorrência com conteúdo inicialmente igual, mas metadados e permissões podem diferir conforme ferramenta e destino.

## 2. Caminhos absolutos e relativos

Um caminho identifica uma localização segundo regras do ambiente. Um caminho absoluto não depende do diretório de trabalho para indicar sua localização inicial; um relativo depende de uma base. Nos exemplos seguintes, a base é explicitamente fornecida. Não deduzir a base a partir do nome do programa ou da pasta visível na interface.

Windows (exemplo fictício, unidade C):
```text
C:\Laboratorio\P01\
    dados\inventario.txt
    copias\inventario-01.txt
    notas.txt
```

Linux (exemplo fictício):
```text
/home/estudante/Laboratorio/P01/
    dados/inventario.txt
    copias/inventario-01.txt
    notas.txt
```

Com base na pasta P01, o relativo dados/inventario.txt (Linux) ou dados\inventario.txt (Windows) indica o arquivo de dados. Com base na pasta dados, o mesmo caminho relativo indicaria outra localização, possivelmente inexistente. O caminho ../notas.txt em Linux, ou ..\notas.txt em Windows, usa o diretório pai. O componente ponto representa o diretório atual. Esses exemplos usam árvores comuns sem links simbólicos. Simplificação lexical não comprova que o caminho exista, seja acessível ou resolva ao mesmo objeto em árvores com links.

No Windows, C:\Laboratorio é absoluto; C:Laboratorio é relativo ao diretório corrente associado à unidade C, não equivale ao primeiro. Caminhos UNC como \\servidor\pasta\arquivo apontam para compartilhamentos e dependem da rede e acesso. No Linux, / começa na raiz; ~ é expansão usual do shell, não parte universal do contrato de caminhos de aplicações. Não confundir /home/estudante com um caminho real do dispositivo da estudante.

Não supor que maiúsculas/minúsculas sejam tratadas da mesma forma em todos os sistemas: Windows frequentemente usa comparação sem distinção de caixa, Linux frequentemente distingue; volume, configuração e tecnologia podem alterar comportamento. Usar nomes simples e consistentes em exemplos portáveis. A recomendação de nomes sem acentos da aula 501 é convenção de portabilidade, não proibição universal de acentos.

## 3. Localização, atalhos e acesso

Na aula 402, atalhos do Explorador apontam para destinos, não são cópias completas. Atalhos convencionais .lnk do Windows são distintos de links simbólicos ou outros mecanismos de referência. Fixar aplicativo na barra de tarefas não instala uma nova cópia. Remover a fixação normalmente não desinstala o aplicativo.

Um arquivo pode existir, mas o caminho utilizado estar errado, o meio estar indisponível ou as permissões impedirem acesso. Um atalho pode ficar inválido após mover o alvo. Abrir um documento por lista de recentes não comprova que a pasta atual seja a pasta dele. Consultar propriedades, nome completo, destino e localização no gerenciador de arquivos ajuda a identificar o fato antes de tentar corrigir.

Existência, legibilidade e autorização para gravar são condições diferentes. Não inferir acesso autorizado só por conhecer o caminho. Não usar privilégios administrativos para contornar erro de acesso em exercício. Não seguir links desconhecidos nem experimentar caminhos de sistema. O projeto P01 trabalha em diretório dedicado, sem links simbólicos ou alterações externas concorrentes; isso delimita o exercício, não constitui proteção universal de caminhos.

## 4. Operações de arquivo e seus efeitos

| Operação | Efeito esperado se concluída |
|---|---|
| Criar pasta | Nova entrada de diretório |
| Copiar arquivo para destino distinto e livre | Origem permanece, destino recebe conteúdo |
| Mover arquivo para destino distinto e livre | Destino recebe arquivo, origem deixa de existir naquele caminho |
| Renomear arquivo | Nome/caminho muda, conteúdo não é convertido |
| Criar atalho convencional | Nova referência ao alvo, não nova cópia dos dados |
| Excluir arquivo | Entrada removida ou enviada à Lixeira conforme contexto |

A tabela não afirma que toda operação é atômica, preserva todos os metadados ou vence conflitos automaticamente. Mover entre volumes pode envolver copiar e remover. Interrupções e conflitos de nome podem exigir intervenção; conferir origem e destino antes de repetir. Evitar sobrescrever um arquivo por engano. Lixeira não é backup; pode não receber determinados arquivos, e exclusão sem Lixeira não garante apagamento seguro dos dados.

Referência curricular: Windows+E abre Explorador, Ctrl+Shift+N cria pasta no contexto apropriado, Ctrl+C copia, Ctrl+X recorta, Ctrl+V cola, F2 renomeia. Ctrl+Z desfaz apenas quando a operação e o contexto permitem. Delete pode enviar para Lixeira; Shift+Delete pode excluí-la do fluxo de Lixeira. Não praticar exclusão permanente. Em Linux/KDE, usar as ações visíveis do gerenciador de arquivos; atalhos podem ser configurados. Não exigir equivalência exata com Windows.

## 5. Salvar, salvar como e formato

No manual Word 2016 PT-BR (Fundação Bradesco, aula 501), Ctrl+B salva, F12 abre Salvar como, Ctrl+A abre e Ctrl+O cria documento. A fonte Fernando apresenta Ctrl+S para salvar; o padrão EN-US usa Ctrl+S para salvar e Ctrl+O para abrir. A configuração exata usada por Fernando não foi confirmada. Nas questões que cobram o manual 2016 PT-BR, declarar o contexto e preservar os atalhos do manual. Ctrl+A no Explorador seleciona tudo; não transportar significado entre aplicativos.

Salvar atualiza o arquivo associado; Salvar como permite escolher outro nome, local ou formato. Após a operação, conferir qual documento está ativo. Salvar uma cópia pode preservar versão separada antes de edição com salvamento automático. Fechar janela não apaga o arquivo. Recuperação automática e histórico de versões dependem de configuração e não são substitutos garantidos de backup.

DOCX, DOC, ODT, TXT e PDF têm estruturas e capacidades distintas. PDF é útil para distribuição, não garante impossibilidade de edição. Renomear notas.txt para notas.pdf não gera PDF; é preciso conversão pelo aplicativo adequado. TXT não implica codificação única; conhecer a codificação é parte do contrato. Extensão é uma convenção útil, não prova de conteúdo válido. Não habilitar macros ou desativar proteção para abrir arquivos desconhecidos.

## 6. Espaço de trabalho e contrato P01

A aula 602 distingue esquema (definição de estrutura e restrições) e estado (valores atuais). Aplicando a ideia a um arquivo autoral, sem afirmar que ele seja um SGBD, P01 define um formato para guardar o estado de um inventário fictício.

Pasta dedicada P01, com dados/inventario.txt e copias/ para versões verificadas. O caminho do arquivo é uma decisão de implantação, não um atributo de cada material. O esquema define ID, descrição e quantidade; o estado pode mudar sem alterar o esquema. A versão do formato permite decidir se o leitor compreende o conteúdo. Um arquivo vazio em bytes não equivale ao estado válido sem itens.

Exemplo de snapshot (cada linha, inclusive a última, termina com LF):
```text
P01
1;Cabo USB;3
2;Adaptador;0
```

Contrato antecipado para C: UTF-8 estrito, sem BOM, LF inclusive final; cabeçalho P01; registros ordenados por ID; id 1–9999, quantidade 0–999, descrição 1–40 caracteres ASCII com letras, algarismos e espaço simples interno; sem zeros iniciais em números, salvo quantidade zero; máximo 20 itens e 2048 bytes; IDs únicos. O arquivo válido sem itens contém somente P01 e LF. Essas restrições são decisões didáticas do cenário, não regras universais de TXT, UTF-8 ou cadastros reais. Não exigir implementação nem parser nesta unidade.

Prática opcional: em uma pasta nova criada especificamente para o exercício, criar um arquivo fictício de notas com texto simples, copiar para outra pasta com nome distinto, renomear apenas a cópia, conferir nomes e conteúdo e desenhar a árvore resultante. Não substituir arquivo existente; não usar dados pessoais. Não exigir que editor de texto produza snapshot canônico: editor pode usar CRLF, BOM ou inserir outra codificação. Validação de bytes será abordada em C. Para entrega escrita, resolver o mesmo rastreio sem tocar o sistema.

## 7. Atividades de aplicação

### B1. Árvore
Na árvore Linux do capítulo 2, quais são os diretórios filhos de P01?
Pista: distinguir arquivos e pastas.
Solução: dados e copias.

### B2. Absoluto
O caminho /home/estudante/Laboratorio/P01/notas.txt depende da base corrente para sua interpretação inicial?
Pista: começa na raiz.
Solução: não; é absoluto, sem garantir existência ou acesso.

### B3. Relativo
Base /home/estudante/Laboratorio/P01/dados, relativo ../notas.txt. Qual localização lexical?
Pista: subir um nível.
Solução: /home/estudante/Laboratorio/P01/notas.txt, na árvore comum sem links.

### B4. Base
Usar dados/inventario.txt com base P01 e depois base copias produz a mesma localização lexical?
Pista: caminho relativo depende da base.
Solução: não; P01/dados/inventario.txt versus P01/copias/dados/inventario.txt.

### B5. Unidade Windows
C:Laboratorio e C:\Laboratorio são equivalentes?
Pista: separador após os dois-pontos.
Solução: não; o primeiro é relativo à unidade, o segundo é absoluto.

### B6. Caixa
Inventario.txt e inventario.txt devem sempre designar arquivos distintos?
Pista: sistema de arquivos e configuração.
Solução: não; depende do ambiente, manter grafia consistente.

### B7. Atalho
Copiar apenas o atalho de um cadastro garante segunda cópia dos dados?
Pista: referência versus conteúdo.
Solução: não.

### B8. Cópia
Copiar inventario.txt para copias/inventario-01.txt, destino livre. Origem permanece?
Pista: operação concluída.
Solução: sim; conteúdo inicialmente igual, não presumir todos os metadados iguais.

### B9. Movimento
Mover notas.txt para dados/notas.txt, destino livre, concluiu. Onde está o arquivo?
Pista: localização mudou.
Solução: dados/notas.txt; não mais no caminho anterior.

### B10. Ordenação
Ordenar Explorador por data move arquivos para outras pastas?
Pista: apresentação versus estrutura.
Solução: não.

### B11. Extensão
Renomear texto.txt para texto.docx cria documento Office Open XML válido?
Pista: nome não é conversão.
Solução: não.

### B12. Atalho de teclado
Qual atalho salva no manual Word 2016 PT-BR de referência? E Salvar como?
Pista: contexto Bradesco.
Solução: Ctrl+B e F12; outras configurações podem divergir.

### B13. Contexto
Ctrl+A no Explorador e no manual Word 2016 PT-BR significa a mesma operação?
Pista: aplicativo ativo.
Solução: não; selecionar tudo no Explorador, abrir no manual.

### B14. Acesso
Arquivo visível em pasta, mas abertura negada. Prova que arquivo está corrompido?
Pista: existência não garante permissão.
Solução: não; investigar acesso e outras hipóteses, sem elevar privilégios arbitrariamente.

### B15. Esquema
Alterar quantidade 3 para 4 modifica esquema P01?
Pista: definição versus valores.
Solução: não, modifica estado.

### B16. Estado vazio
Arquivo de zero bytes representa inventário vazio válido P01?
Pista: cabeçalho obrigatório e LF.
Solução: não; estado válido sem itens possui P01 seguido de LF.

### B17. Recuperação
Lixeira ou recuperação automática do Word garante retorno de toda versão perdida?
Pista: mecanismos condicionados.
Solução: não; backup verificável e restauração são tratados em E.

### B18. Rastreamento
Em pasta fictícia, criar notas.txt, copiar para copias/notas-01.txt e renomear somente a cópia para revisao.txt. Quais dois caminhos permanecem?
Pista: operações concluídas, destinos livres.
Solução: notas.txt e copias/revisao.txt; nenhum arquivo precisa ser excluído.

## 8. Síntese e continuidade

Um caminho identifica localização sob regras do ambiente, não comprova acesso, validade ou identidade física. Formato e esquema determinam interpretação; operações alteram nomes, localização ou conteúdo conforme seus contratos. Em C, transformaremos registros P01 em bytes, leremos com limite e validaremos um estado candidato antes de disponibilizá-lo à aplicação. Não exigir práticas destrutivas ou configurações privilegiadas.

## Registro editorial

Reconsultados integralmente capítulos pertinentes de [402](../../modules/aula402.json) (1–3), [501](../../modules/aula501.json) (3–5), [602](../../modules/aula602.json) (1,5,6). Apostilas originais não reabertas. Árvores e contrato P01 autorais. Exemplos de caminhos revisados lexicalmente, sem testes reais de Windows/Linux, permissões, links ou Word. Atividade prática opcional e fictícia. Nenhum programa Java completo a registrar; CI duplo pendente. Manifestos, runtime e banco transversal preservados.
