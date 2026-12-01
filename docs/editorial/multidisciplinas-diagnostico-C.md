# Diagnóstico sem adivinhação — C. Arquivos, armazenamento e reconhecimento

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas102 (interfaces de armazenamento e compatibilidade), 103 (armazenamento secundário, RAM e unidades), 402 (arquivos, pastas, atalhos e operações); unidade A. B não é pré-requisito.
**Áreas:** Arquitetura de Computadores e Sistemas Operacionais. Atividades por escrito, sem alterar dispositivos ou dados reais.

## Problema condutor

Chamado fictício C02: na estação E01, uma pessoa consegue editar um documento, mas não consegue salvar uma nova versão em determinado destino. Ela acredita que o SSD esteja cheio ou danificado. Como distinguir problemas de caminho, capacidade, acesso e reconhecimento sem colocar os dados em risco?

## Objetivos

- Distinguir dispositivo físico, volume, pasta, arquivo, caminho e atalho.
- Separar capacidade de armazenamento, espaço disponível e autorização de escrita.
- Investigar falhas de salvamento com comparações delimitadas.
- Interpretar reconhecimento de dispositivo e disponibilidade de volume como evidências distintas.
- Preservar trabalho não salvo e dados persistentes antes de propor intervenções.
- Registrar conclusão e pendências sem recorrer a exclusão, formatação ou reparo indiscriminado.

## 1. O caminho entre a tarefa e o dispositivo

A aula102 distingue SATA, PCIe, M.2 e NVMe e recomenda verificar compatibilidade e reconhecimento antes de alterar uma unidade. A aula103 distingue memória de trabalho e armazenamento persistente. A aula402 ensina organização de arquivos, pastas, atalhos, cópia, movimentação e exclusão. O complemento desta unidade é ligar esses níveis à investigação de acesso.

| Nível | Exemplo | Pergunta de diagnóstico |
|---|---|---|
| Dispositivo físico | SSD interno | O equipamento é reconhecido? |
| Volume | Área lógica de armazenamento apresentada pelo sistema | Há um volume disponível para acesso? |
| Local de acesso | Unidade ou ponto de acesso apresentado pelo sistema | Estamos no local pretendido? |
| Pasta | Estudos | O caminho existe e permite a operação? |
| Arquivo | revisao.docx | É o item esperado e pode ser acessado? |
| Atalho | Acesso rápido para Estudos | Para onde aponta atualmente? |

Volume é uma unidade lógica de armazenamento; não é necessariamente um disco físico inteiro nem sempre corresponde de modo simples a uma única partição. Partições, sistemas de arquivos e montagem serão aprofundados futuramente. Este mapa serve para delimitar evidências, não representa uma topologia obrigatória de todo equipamento.

Um caminho identifica um local por sua organização e contexto. No Windows, um volume pode ser acessado por letra de unidade, como D:, e no Linux por um diretório que dá acesso a um volume. A letra ou nome de acesso não identifica de forma permanente um dispositivo físico. Pastas em rede ou serviços sincronizados podem apresentar dependências adicionais; o caso C02 é exclusivamente local.

Um atalho aponta para outro item; não é uma cópia de seu conteúdo. Conforme 402, mover ou excluir o alvo pode invalidar o atalho. A presença do ícone não comprova existência ou acesso ao destino. Conferir o destino antes de excluir ou recriar qualquer coisa.

## 2. Preservar antes de investigar

Um documento aberto pode conter alterações existentes apenas no estado de trabalho do aplicativo. Ver conteúdo na tela não comprova salvamento. Não fechar o aplicativo, reiniciar a máquina ou interromper gravação como primeira tentativa.

| Situação | Decisão inicial |
|---|---|
| Falha de salvamento, documento de treino, armazenamento sem indício de falha | Conferir mensagem, destino e acesso; propor comparação segura |
| Trabalho importante não salvo, aplicativo responsivo, sem indício de falha de armazenamento | Priorizar preservação em destino conhecido, saudável e autorizado, se disponível; verificar resultado sem sobrescrever original |
| Dados importantes inacessíveis ou indícios de falha do dispositivo | Evitar novas escritas, testes repetitivos ou agressivos; buscar avaliação de preservação/recuperação |
| Solicitação de inicializar ou formatar unidade com dados possivelmente existentes | Não aceitar a solicitação como teste; preservar estado e escalonar |
| Fumaça, cheiro de queimado ou outro risco físico | Interromper uso; não tentar salvar ou reproduzir sintoma à custa da segurança |

Salvar uma cópia em outro local não demonstra automaticamente que o original foi atualizado, nem que exista backup adequado. Se não houver destino seguro ou não se souber avaliar o risco, não improvisar. Em dispositivo suspeito de falha, mesmo leituras repetidas e tentativas de copiar podem agravar a situação. Não garantir recuperação.

A aula402 distingue copiar e mover: mover pode envolver copiar e remover o item de origem. Lixeira não é backup, e nem toda exclusão passa por ela. Não apagar arquivos para testar se a falha desaparece; não usar Shift+Delete como prática. Não executar formatação, inicialização, reparo de disco, alteração de partição, mudança ampla de permissões ou desativação de proteção nesta trilha.

## 3. Capacidade não é autorização de acesso

A aula103 usa GB e GiB com convenções diferentes. Para os exemplos deste capítulo, 1 GiB = 1024 MiB. Uma unidade pode ter muito espaço total e pouco espaço disponível em determinado volume. A capacidade da RAM não é a capacidade persistente para salvar um documento.

Cenário fictício: volume V1 de 100 GiB com 70 GiB disponíveis; volume V2 de 20 GiB com 0,25 GiB disponíveis. O dispositivo que contém V1 pode ser o mesmo de V2 ou outro; a informação não foi fornecida. Não somar espaços de volumes para concluir que qualquer destino possui essa capacidade.

Em V2, 0,25 GiB = 256 MiB. Se uma nova operação exige pelo menos 300 MiB adicionais nesse volume, o espaço observado é insuficiente para essa exigência: faltam pelo menos 44 MiB. Essa conta pressupõe que a estimativa de espaço disponível e a exigência se referem ao mesmo destino e momento. Não pressupor que um arquivo final de 300 MiB sempre precise exatamente de 300 MiB livres: arquivos temporários, metadados, versões, cotas e procedimentos do aplicativo podem mudar o requisito.

Um volume com 70 GiB livres pode recusar uma gravação por restrição de acesso, cota, condição de somente leitura ou erro de operação. Conseguir ler não implica autorização para criar, alterar ou excluir arquivos. Permissões são regras de acesso; não são defeito físico. Não conceder privilégios administrativos ou remover restrições para testar hipótese. Em ambiente administrado, a política pode estar funcionando corretamente.

| Hipótese | Evidência útil |
|---|---|
| Espaço insuficiente | Espaço disponível no destino real menor que a exigência conhecida |
| Caminho incorreto | Destino resolvido diferente do pretendido ou pasta inexistente |
| Restrição de acesso | Mensagem e política de acesso compatíveis com a operação negada |
| Problema específico do aplicativo/arquivo | Operações comparáveis têm resultados diferentes conforme aplicativo ou item |
| Falha do dispositivo | Indícios específicos de falha, erros de E/S ou reconhecimento instável; interromper testes de risco |

Mensagem de erro é evidência, não prova isolada de causa. Não inventar mensagens específicas do Windows ou Linux para os exemplos.

## 4. C02: delimitar destino e operação

Dados do chamado fictício: E01, SSD, editor X, documento de treino aberto e editável. A pessoa deseja criar uma nova cópia de 8 MiB no local Projetos/Entregas. A estação apresenta os locais de acesso V1 e V2 por rótulos didáticos, não por letras ou caminhos reais. Não há sinal de risco físico ou falha do dispositivo informado. O relato inicial é de que salvar pelo atalho Entregas não funciona.

Antes de consultar as evidências, formular hipóteses:
- H1: destino real não dispõe de capacidade suficiente.
- H2: atalho aponta para pasta diferente da pretendida ou inexistente.
- H3: destino real não permite criar novo arquivo com a conta utilizada.
- H4: problema do editor, documento ou outra camada ainda não identificada.

Prever o que distingue cada hipótese. Conferir destino do atalho sem alterá-lo; conferir existência, espaço e política de acesso do local real; comparar com outro local autorizado usando arquivo de treino distinto, somente em cenário seguro. Sucesso em outro destino enfraquece falha universal de salvamento do editor, mas não prova que o aplicativo não tenha problema específico naquele caminho.

**Evidências fornecidas, fictícias:**

| Observação | Resultado |
|---|---|
| Local pretendido | V1/Projetos/Entregas |
| Destino registrado do atalho | V2/Arquivo/Entregas |
| Existência das pastas | Ambas existem e estão acessíveis para leitura |
| Espaço disponível | V1: 70 GiB; V2: 5 GiB |
| Política fornecida para a conta atual | Criação autorizada em V1/Projetos/Entregas; criação não autorizada em V2/Arquivo/Entregas |
| Mensagem resumida pelo cenário | Criação de arquivo negada no destino real |
| Outro arquivo de treino, mesmo editor, novo nome, V1/Projetos/Entregas | Salvamento confirmado; arquivo encontrado e reaberto com conteúdo esperado |
| Reconhecimento dos volumes | Ambos apresentados durante a observação |

O destino do atalho diverge do local pretendido: H2 é confirmada quanto à divergência de caminho; o destino real não está ausente. A política explícita e a negação dão suporte a H3 para a criação em V2. O espaço observado excede o tamanho de saída esperado, mas o requisito total de gravação temporária não foi medido; H1 fica menos apoiada, não absolutamente excluída. H4 permanece aberta para outros problemas específicos. Não há evidência de falha física conclusiva.

A hipótese de caminho incorreto e a de restrição não são rivais exclusivas: o atalho direciona para uma pasta existente onde a política impede a operação pretendida. Não alterar a política para corrigir o caminho.

## 5. Correção proposta e reteste

Ação autorizada de menor impacto neste cenário: selecionar explicitamente o local V1/Projetos/Entregas, conferir que o nome novo não sobrescreve arquivo e solicitar salvamento da cópia de treino. Preservar o atalho e documento original. Alterar ou recriar o atalho pode ser decisão posterior, se autorizada e útil; registrar seu destino anterior. Não mover arquivos ou alterar permissões para solucionar o chamado.

**Reteste fictício fornecido:** com o mesmo documento de treino, novo nome disponível, mesmo editor e conta, o salvamento direto em V1/Projetos/Entregas foi confirmado. O item foi localizado no caminho esperado e reaberto com conteúdo esperado. Não houve alteração das regras de V2 nem do atalho.

Conclusão: o fluxo de salvamento pretendido foi restabelecido na condição testada. A divergência de destino e a política de criação explicam a falha descrita dentro das evidências fornecidas; isso não prova que todos os problemas do editor ou dispositivo estejam ausentes. O atalho continua apontando para V2; não declarar que ele foi corrigido.

Ficha C02: tarefa criar nova cópia local de treino; início desconhecido; referência local autorizado; hipóteses H1–H4; evidência de destino, política e comparação; intervenção proposta selecionar caminho explícito; reversão não necessária para configuração, pois não se alterou atalho nem política; novo arquivo de treino é efeito persistente, não ação neutra; reteste fornecido confirma localização e conteúdo; conclusão limitada ao cenário. Nenhuma ação foi executada em equipamento real.

## 6. Reconhecer não é acessar

A aula102 recomenda conferir reconhecimento e compatibilidade do dispositivo. A aula402 ensina navegação e localização. O cruzamento permite distinguir quatro situações fictícias independentes, sem modificar a máquina.

| Caso | Evidência de dispositivo | Evidência de volume | Evidência de arquivo | Próxima investigação |
|---|---|---|---|---|
| R1 | Não listado na visão de dispositivos consultada | Não apresentado | Não acessado | Confirmar escopo da ferramenta, conexão e compatibilidade por documentação, quando seguro |
| R2 | SSD identificado pelo sistema | Nenhum volume acessível apresentado | Não acessado | Investigar estado de acesso lógico; não inicializar nem formatar |
| R3 | Dispositivo identificado | Volume acessível | Arquivo não encontrado na pasta consultada | Conferir caminho, nome, escopo de pesquisa e acesso |
| R4 | Dispositivo identificado | Volume acessível para leitura | Arquivo lido, criação negada | Investigar operação e política de escrita; não concluir ausência de dispositivo |

“Não listado” é observação delimitada, não certeza de inexistência física. Em R2, reconhecimento do dispositivo não garante volume íntegro, compatível ou acessível. Em R3, não localizar arquivo não prova exclusão. Em R4, leitura bem-sucedida não demonstra integridade de todo o armazenamento ou autorização de escrita.

Se a visão consultada não fornece informação, registrar não medido/não verificado em vez de inventar resultado. Não abrir equipamento, trocar slots ou consultar firmware mediante alteração para cumprir atividade. O caso C04 de compatibilidade será aprofundado em E. A unidade C não exige saber o funcionamento interno de montagem ou partições.

Prática opcional: usar apenas a visualização de arquivos e propriedades de um atalho de treino já existente em ambiente autorizado. A aula402 recupera Windows+E para Explorador e Propriedades para verificar destino de atalhos convencionais; não presumir que o mesmo atalho ou menu se aplica ao KDE. Examinar funções equivalentes no gerenciador de arquivos já disponível, sem exigir prática paralela. Se o item não oferece informação de destino, registrar limite. Não criar, apagar ou mover dados para obter evidência. Não compartilhar caminhos contendo informações privadas.

## 7. Atividades de aplicação

Dez atividades autorais opcionais. Todos os casos são fictícios e independentes, salvo referência explícita.

### C1. Camadas de acesso
Classifique SSD, volume V1, pasta Estudos, arquivo revisao.docx e ícone de atalho. Qual deles representa necessariamente uma cópia do arquivo?
Pista: diferenciar objeto, local e referência.
Solução: dispositivo físico, unidade lógica, pasta, arquivo e referência de acesso. Nenhum dos demais elementos é necessariamente uma cópia do arquivo; o atalho não é cópia.

### C2. Capacidade disponível
Um volume tem 0,25 GiB livres. Uma nova operação requer pelo menos 300 MiB adicionais no mesmo volume. Calcule espaço livre em MiB e diferença mínima.
Pista: multiplicar GiB por 1024.
Solução: 256 MiB livres; faltam pelo menos 44 MiB. Isso não determina o requisito completo de outro aplicativo nem autoriza apagar arquivos.

### C3. Destino diferente
O atalho Entregas aponta para V2/Arquivo/Entregas, mas o destino pretendido é V1/Projetos/Entregas. Qual evidência está disponível? O alvo precisa ter sido excluído?
Pista: a pasta pode existir e ainda ser o destino errado.
Solução: há divergência de caminho. Não é necessário que o alvo tenha sido excluído; conferir local pretendido e política de acesso. Não modificar o atalho sem autorização.

### C4. Leitura e escrita
Um arquivo é aberto para leitura, mas criar outro arquivo no mesmo local é negado. Há espaço disponível. Podemos concluir defeito no SSD?
Pista: operações diferentes podem ter regras diferentes.
Solução: não. Investigar política de criação, caminho, cota e condições da operação. A leitura bem-sucedida é evidência limitada; não remover restrições indiscriminadamente.

### C5. Interpretar C02
Quais duas hipóteses são apoiadas pela divergência de destino e pela política fornecida? Qual ação tem menor impacto?
Pista: não alterar política para resolver caminho errado.
Solução: H2 quanto à divergência e H3 quanto à criação negada em V2. Selecionar o destino V1 autorizado, preservar original/atalho e confirmar novo arquivo de treino; registrar que o atalho não foi corrigido.

### C6. Comparar sem extrapolar
O editor salva corretamente um arquivo de treino em outro destino. Isso comprova que qualquer falha anterior é do hardware?
Pista: o sucesso altera a força de hipóteses, não identifica toda causa.
Solução: não. Enfraquece falha universal de salvamento do editor; investigar diferenças de caminho, operação, acesso e requisitos. Não comprova causa física.

### C7. Dispositivo sem volume
O sistema identifica um SSD, mas não apresenta volume acessível. Uma janela sugere inicialização. Os dados anteriores são desconhecidos. Qual decisão?
Pista: reconhecer não é disponibilizar arquivo.
Solução: não inicializar nem formatar. Preservar estado, registrar evidência e buscar avaliação apropriada. Pode haver dados existentes; reconhecimento não prova acesso lógico.

### C8. Arquivo não encontrado
Volume está acessível, mas a pesquisa em uma pasta não localiza o arquivo esperado. Qual conclusão é válida?
Pista: o resultado tem escopo.
Solução: não encontrado no escopo consultado. Conferir caminho, nome, permissões e escopo; não declarar exclusão ou defeito físico sem evidências.

### C9. Preservação tem precedência
Um dispositivo apresenta reconhecimento intermitente e erros de E/S; contém trabalho importante sem cópia conhecida. Um colega propõe repetir transferências e executar reparo. Avalie.
Pista: triagem de A.
Solução: não insistir; evitar escritas, reparos e testes agressivos; registrar sintomas e buscar orientação qualificada de recuperação/preservação. Não prometer que uma cópia convencional será segura ou bem-sucedida.

### C10. Copiar, mover e recuperar
Uma cópia de um arquivo foi criada em outra pasta do mesmo SSD. O estudante afirma que agora tem backup independente e pode excluir o original para testar. Avalie.
Pista: a unidade física continua compartilhada.
Solução: a cópia pode ajudar em algumas situações, mas não é backup independente do dispositivo. Mover ou excluir altera a origem; Lixeira não garante recuperação. Não excluir para testar; conferir cópias, destinos e política de preservação.

## 8. Síntese e continuidade

Problemas de armazenamento podem ocorrer em níveis diferentes: reconhecimento, disponibilidade lógica, caminho, capacidade, acesso e operação do aplicativo. O diagnóstico procura evidências no nível adequado, sem transformar presença física em garantia de acesso ou ausência de arquivo em prova de perda. Preservar dados tem precedência sobre reproduzir falha.

D investigará periféricos, imagem e áudio a partir de fluxos de entrada/saída. E retomará compatibilidade de interfaces e intervenção segura, incluindo o caso C04. Persistência, backup e recuperação serão aprofundados em trilha própria.

## Registro editorial

Reconsultados capítulos pertinentes de 102,103,402, planejamento e triagem de A. Recuperação acadêmica: interfaces, compatibilidade, armazenamento persistente, unidades, arquivos, atalhos, cópia/movimentação e exclusão. Complemento autoral: mapa de camadas, C02, políticas fictícias, reteste, casos R1–R4 e dez exercícios. Verificação independente em JavaScript de conversões, capacidade, coerência de caminhos/política e decisões de triagem em modelo simplificado. Não executados salvamentos, reparos, inspeções de dispositivos ou testes em Windows/Garuda. Nenhuma alteração real. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
