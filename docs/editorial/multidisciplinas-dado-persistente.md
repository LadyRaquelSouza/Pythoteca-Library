# Do arquivo ao dado persistente — planejamento

Registro: 01/12/2026. Décima primeira iniciativa da carteira principal. Complemento editorial, não catálogo distribuído. Estado: unidades A–F incorporadas; auditoria editorial publicada, CI da consolidação pendente. CI da décima auditoria e CI Java aprovados (46725236827 e 46725236686), PR 65 incorporado.

## Questão condutora

Como transformar um estado mantido em memória em informação recuperável depois do encerramento de um programa, sem confundir uma mensagem de sucesso, a existência de um arquivo e a efetiva preservação de dados válidos? Distinguir persistência normal, consistência, durabilidade diante de falha, disponibilidade, confidencialidade e recuperação. Não pressupor que um arquivo persistente seja indestrutível ou que uma cópia seja backup suficiente.

## Bases e progressão

Bases da carteira: 101,103,402,501,505,601,602,608,308. Acrescentadas 303 (estado, referências, encapsulamento) e 307 (conversões, validação, exceções) para sustentar os exemplos Java. Objetivos, títulos e trechos pertinentes reconsultados na Library; apostilas originais não reabertas. Antes de redigir unidades, recuperar capítulos pertinentes integralmente. Java NIO, codificação estrita, formato de snapshot, substituição atômica, testes de falha e recuperação são aprofundamentos autorais; ensinar antes de cobrar. Não exigir JDBC, SQLite, SQL, serialização nativa de objetos, concorrência, permissões administrativas ou outra Multidisciplina.

| Unidade | Bases diretas | Dependências internas | Etapa |
|---|---|---|---|
| A. Memória e persistência | 101,103,601 | nenhuma | 2 |
| B. Arquivos e localização | 402,501,602 | A | 2 |
| C. Gravação e recuperação | 303,307,402,601,602 | A,B | 5 |
| D. Consistência durante a gravação | 303,307,608 | C | 5 |
| E. Proteção, backup e restauração | 402,501,505,601,608,308 | A–D | 6 |
| F. Projeto integrador P01 | 101,103,303,307,308,402,501,505,601,602,608 | A–E | 6 |

Posições conferidas no percurso: 101=1,402=3,501=5,601=6 (etapa 1); 103=8,602=11 (etapa 2); 303=27 (etapa 4); 307=32,608=35 (etapa 5); 308=36,505=41 (etapa 6). A e B não exigem Java. Entrega escrita suficiente; prática em pasta temporária opcional. Windows/Word conforme fontes acadêmicas, Linux como complemento, sem exigir mudanças de sistema.

## Contrato P01 — inventário de materiais de bancada fictício

Recorte autoral distinto de reservas, oficina de projetos e Biblioteca de empréstimos. Um inventário mantém itens de estudo fictícios: id inteiro 1–9999, descrição ASCII de 1–40 caracteres (letras A–Z/a–z, algarismos e espaço simples interno; sem espaço inicial/final, sem espaços consecutivos), quantidade inteira 0–999. IDs únicos; descrições podem repetir. Máximo 20 itens; estado vazio válido. ID não muda; quantidade pode ser atualizada; cadastrar e retirar itens mediante existência/ausência apropriada. Operações inválidas não alteram estado. Sem dinheiro, dados reais, histórico, empréstimos ou edição simultânea.

Formato de snapshot P01 v1, propositalmente restrito para estudar mecanismos e não CSV/JSON completo. UTF-8 estrito, sem BOM, LF obrigatório inclusive final. Cabeçalho literal P01; cada registro id;descricao;quantidade em linha separada; ordem crescente de id, sem duplicatas, números decimais ASCII canônicos (sem sinal ou zeros iniciais, exceto quantidade zero). Estado vazio exatamente P01 seguido de LF. Sem linhas em branco. Tamanho máximo 2048 bytes; rejeitar excedente antes da decodificação, leitura limitada. Descrição ASCII é escolha didática, não recomendação para nomes reais ou limitação do UTF-8. Versões futuras podem ampliar domínio e migrar explicitamente. Exemplo:

```text
P01
1;Cabo USB;3
2;Adaptador;0
```

Carregar: ler até limite+1; decodificar UTF-8 com reporte de erros; verificar cabeçalho, LF, gramática, domínios, ordenação, unicidade e quantidade de registros; construir estado candidato isolado; publicar somente após validação integral. Arquivo ausente é condição distinta de arquivo vazio/corrompido/inacessível; iniciar estado vazio somente por operação explícita de criação, não por catch genérico. Rejeição preserva estado em memória. Não interpretar dados inválidos como lista vazia ou salvar automaticamente sobre arquivo inválido.

Salvar: validar e serializar estado completo em ordem canônica; escrever em arquivo temporário único no mesmo diretório do destino; fechar canal antes de mover; solicitar Files.move com ATOMIC_MOVE, respeitando que existência do destino e substituição dependem do provedor (REPLACE_EXISTING pode ser ignorado com ATOMIC_MOVE). Se substituição atômica não suportada ou recusada, falhar de forma explícita; não usar fallback que apaga primeiro ou copia sobre destino. Limpar temporário de propriedade da operação quando possível, sem apagar o destino. Falhas de I/O podem exigir inspeção do estado do arquivo; não prometer preservação universal diante de qualquer erro, queda de energia ou falha do meio. Sucesso de move não equivale a durabilidade contra desligamento abrupto. force/fsync e sincronização de diretório serão discutidos como aprofundamento, não promessa portátil de durabilidade. Usar apenas pasta de teste dedicada, arquivo normal controlado pelo próprio programa, sem links simbólicos, concorrência ou adversário alterando caminhos; essas condições são fronteiras do modelo, não garantias de segurança de produção.

Backup: cópia independente de snapshot previamente validado, em destino novo e distinto; nunca sobrescrever cópia anterior silenciosamente. Verificar bytes ou hash e revalidar conteúdo; hash sem fonte confiável não prova autenticidade. Cópia no mesmo disco ajuda contra algumas falhas lógicas, não perda física; discutir mídia/local independente, acesso e periodicidade. Restaurar por operação explícita: validar backup integral, preservar cópia anterior quando possível, gravar via mesma rotina segura, confirmar somente após sucesso, depois atualizar estado em memória; se falhar, não publicar candidato. Simular corrupção apenas em arquivos fictícios temporários. Não exigir mexer em ACL, chmod, discos ou arquivos pessoais.

## Unidades e critérios

### A. Memória e persistência
Reconsultar 101 operações fundamentais, 103 hierarquia/RAM/armazenamento e 601 dado/contexto/SGBD. Rastrear edição, estado em memória, gravação, fechamento e reabertura. Diferenciar RAM, cache, armazenamento secundário, arquivo e dado; evitar equiparar memória virtual a persistência de aplicação. Reconhecer diferença entre salvar documento, salvar como, recuperação automática e backup sem antecipar toda B/E.

### B. Arquivos e localização
Recuperar 402 arquivos/pastas/operações, 501 novo/abrir/salvar/formatos/recuperação e 602 esquema/estado. Caminhos absolutos/relativos, diretório de trabalho, extensão versus conteúdo, arquivo versus atalho, copiar/mover/renomear. Exemplo Windows acadêmico e Linux complementar; não presumir sensibilidade a maiúsculas universal. Descrever pasta temporária e contrato P01; caminho não é autorização. Não usar comandos destrutivos.

### C. Gravação e recuperação
Recuperar 303 estado/escopo, 307 conversões/exceções, 402 arquivos, 601 metadados e 602 esquema/estado. Contrato canônico P01; bytes UTF-8, domínio, parse completo, candidato, ausência e erro distintos. Introduzir Path/Files e CharsetDecoder estrito, leitura limitada, try-with-resources como complemento Java 8. Distinguir arquivo de banco/SGBD e não repetir toda trilha de Unicode. Exemplo completo registrado no CI se produzido; fragmentos explicitamente marcados.

### D. Consistência durante a gravação
Recuperar 303 encapsulamento, 307 exceções, 608 integridade e inclusão/atualização. Contrato de operações, escrita temporária, fechamento, move atômico condicionado ao provedor, falhas antes/depois da substituição, diferença entre consistência e durabilidade. Simular falhas determinísticas com operações controladas; não matar processo ou desligar computador. Não alegar atomicidade multi-arquivo, transações de banco ou garantia contra energia. Explicitar condição de confirmação de sucesso.

### E. Proteção, backup e restauração
Recuperar 402 operações/exclusão, 501 recuperação, 505 proteção/segurança, 601 serviços de SGBD, 608 integridade, 308 salvar não é persistir. Distinguir permissões de sistema, proteção de documento, criptografia, confidencialidade e integridade; sem comandos privilegiados. Backup versionado, cópia independente, verificação e restauração em destino temporário. Comparar arquivo de aplicação e serviços de SGBD sem exigir banco. Recuperação automática do Word não substitui backup; respeitar divergências de versão dos atalhos.

### F. Projeto integrador P01
Quatro entregas: contrato e rastros de estado; formato e validação de snapshots; pseudocódigo ou Java 8 opcional de cadastro/persistência; relatório de testes e plano de backup/restauração. Modelo imutável ou cópias defensivas; operações sequenciais; código sem dependências externas. Testar ida/volta, limite de registros e bytes, ID duplicado, ordenação, ausência, UTF-8 inválido, BOM, CRLF, linha truncada, números não canônicos, domínio inválido, falha simulada antes do move, restauração válida e inválida, proteção de estado e limpeza de temporários. Testes de move real dependentes do provedor: relatar suporte observado no ambiente; não esconder falha inesperada nem simular suporte como se real. Usar diretório temporário e só remover arquivos próprios. Sem arquivos reais ou persistência automática ao fechar janela.

## Validação e publicação

Cada unidade: oito capítulos como meta, objetivos, recuperação, exemplos resolvidos, atividades com pistas e soluções, síntese e registro de fontes. F: quatro entregas, escrita suficiente. Não repetir integralmente conceitos de outras trilhas nem exigir sua conclusão. Manifestos, runtime e banco transversal preservados. Registrar exemplos Java completos no scripts/validate_editorial_java.py no mesmo PR, com pontos de entrada, dependências e oráculos de saída quando aplicáveis; nunca lançar GUI nem executar fragmentos. Conferir ambos os workflows no head final antes de merge. Logs e hashes são evidência; testes não executados devem ser identificados como previstos. Próxima produção A.

CI do planejamento aprovado (46732935587 e 46732935791), PR 66 incorporado. [Unidade A](multidisciplinas-dado-persistente-A.md): oito capítulos, 16 atividades; 28812 comparações de rastreamento idealizado, sem execução de arquivos ou Java. CI duplo pendente. Próxima produção B.

CI da unidade A aprovado (46733762127 e 46733762315), PR 67 incorporado. [Unidade B](multidisciplinas-dado-persistente-B.md): oito capítulos, 18 atividades, caminhos, operações, formatos e espaço P01. Conferência estrutural e lexical; sem testes reais de sistema de arquivos. CI duplo pendente. Próxima produção C.

CI da unidade B aprovado (46734746328 e 46734746303), PR 68 incorporado. [Unidade C](multidisciplinas-dado-persistente-C.md): oito capítulos, 18 atividades, SnapshotP01 registrado no CI Java, 36 verificações previstas. Leitura limitada, UTF-8 estrito, validação integral e arquivo temporário de teste; sem substituição segura ainda. CI duplo pendente. Próxima produção D.

CI da unidade C aprovado (46737003495 e 46737003316), PR 69 incorporado; SnapshotP01: 36 verificações aprovadas, 20/20 entradas Java. [Unidade D](multidisciplinas-dado-persistente-D.md): oito capítulos, 18 atividades; GravacaoP01 depende do fonte original de C, registrado no CI com nove verificações previstas na substituição suportada. Sem garantia de durabilidade física. CI duplo pendente. Próxima produção E.

CI da unidade D aprovado (46743753673 e 46743753487), PR 70 incorporado; GravacaoP01: substituição atômica observada e nove verificações aprovadas, 21/21 entradas Java. [Unidade E](multidisciplinas-dado-persistente-E.md): oito capítulos, 18 atividades, dez casos previstos em matriz de recuperação; pseudocódigo, sem novo ponto de entrada Java. Contratos C/D reutilizados sem alterações. CI duplo pendente. Próxima produção F. Mantida a pendência de revisão de compatibilidade Java/Swing após estabilização do ambiente da Pythoteca 2, sem antecipar alterações no runtime.

CI da unidade E aprovado (46788725132 e 46788725165), PR 71 incorporado. [Unidade F](multidisciplinas-dado-persistente-F.md): oito capítulos, 18 atividades, quatro entregas e 26 casos de teste previstos; rubrica autoral de 100 pontos com equivalência entre entrega escrita e implementação opcional. Pseudocódigo, sem novo ponto de entrada Java. Contratos P01 e fontes C/D preservados. CI duplo pendente. Após aprovação e incorporação, realizar décima primeira auditoria transversal A–F antes de encerrar a trilha. Revisão futura Java/Swing permanece pendente.

CI da unidade F aprovado (46789385932 e 46789386008), PR 72 incorporado. [Décima primeira auditoria](multidisciplinas-dado-persistente-auditoria.md): 48 capítulos, 106 atividades, quatro entregas, dois esclarecimentos em F, 36+9 verificações Java observadas; 21/21 entradas no inventário transversal. CI duplo da consolidação pendente. Próxima prioridade proposta: Interfaces que comunicam.
