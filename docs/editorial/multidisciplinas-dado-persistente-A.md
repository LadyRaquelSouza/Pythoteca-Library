# Do arquivo ao dado persistente — A. Memória e persistência

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas101,103,601. Etapa 2. Não exige Java, manipulação de arquivos ou outra Multidisciplina.

## Objetivos

- Distinguir armazenamento temporário, persistência e recuperação.
- Relacionar dados de trabalho à hierarquia de memória.
- Rastrear versões em memória e em armazenamento.
- Separar significado, representação, meio físico e operação.
- Identificar o que uma confirmação de salvamento realmente demonstra.

## 1. Recuperação: entrada, processamento, armazenamento e saída

A aula 101 descreve hardware, software, dados e usuários e as operações fundamentais. A aula 103 apresenta hierarquia de memória, RAM, cache, firmware e armazenamento secundário. A aula 601 distingue dados, contexto, metadados, banco, SGBD e aplicação. O rastreamento de versões e o cenário P01 são aprofundamentos autorais.

Em um editor, digitar uma palavra é entrada; atualizar o documento exige processamento; manter o texto em uso exige armazenamento temporário; mostrar a palavra é saída. Salvar é outra operação: registrar uma versão em armazenamento persistente. Essas operações se repetem e podem sobrepor-se. A tela mostra o resultado em uso, não comprova gravação.

Um aplicativo pode receber uma quantidade, validar seu domínio, manter uma versão em memória e mostrar confirmação de edição sem ter salvo arquivo algum. A confirmação deve dizer qual operação realmente aconteceu. A palavra "armazenar" não implica necessariamente persistência.

## 2. Hierarquia: recursos com finalidades distintas

| Recurso | Função típica | Conserva dados após desligamento normal? |
|---|---|---|
| Registradores | Valores utilizados na execução | Em geral, não |
| Cache da CPU | Acelerar acessos a dados e instruções | Em geral, não |
| RAM principal comum | Estado de trabalho de programas | Não |
| Memória não volátil de firmware | Conservar firmware | Sim, em condições normais |
| HDD, SSD, cartão ou pen drive | Armazenamento secundário | Sim, em condições normais |

A hierarquia combina latência, capacidade, taxa de transferência, custo e persistência. Não é uma sequência rígida pela qual todo dado passa necessariamente. RAM principal comum é volátil; RAM significa acesso aleatório, não define por si só volatilidade de toda tecnologia possível. DRAM precisa de atualização periódica. HDD utiliza meio magnético; SSD comum usa flash NAND. Persistência não implica resistência infinita a desgaste, corrupção ou defeitos.

ROM tradicional e flash regravável não são sinônimos; firmware descreve software de funcionamento de equipamento, não uma tecnologia única. Cache de CPU, cache de arquivos do sistema operacional e cache de navegador são conceitos distintos. Não confundir rapidez com durabilidade.

## 3. Duração do estado e memória virtual

O sistema operacional fornece aos processos espaços de endereçamento e gerencia memória. Em condições de pressão, páginas podem ser transferidas para swap ou arquivo de paginação. A área pode estar em armazenamento persistente, mas isso não constitui um salvamento da aplicação: não existe necessariamente um arquivo de cadastro estruturado e recuperável por uma nova execução. Encerrar normalmente um processo não exige desligar a máquina para perder seu estado de trabalho; o processo deixa de possuir aqueles recursos.

Distinguir duração lógica do estado e remanência física: não afirmar que toda informação em RAM desaparece instantaneamente ou que encerrar processo apaga seguramente todos os vestígios. Hibernação e mecanismos de recuperação automática podem preservar algum estado por mecanismos próprios; não equivalem a um contrato explícito de salvamento da aplicação. Não executar testes envolvendo desligamento abrupto, swap ou inspeção de memória real.

Exemplo: uma tabela de quantidades mantida apenas durante execução pode desaparecer ao fechar o programa, mesmo com SSD cheio de espaço disponível. Mais RAM não cria automaticamente persistência; mais armazenamento também não cria mecanismo de recuperação.

## 4. Dois estados e uma regra de salvamento

Modelo mental autoral: M é o estado de trabalho de um programa aberto; P é o último estado gravado e recuperável. No recorte idealizado, abrir quando fechado recupera P para M; editar altera apenas M; salvar com sucesso substitui P por M; fechar descarta M; falha simulada antes de qualquer gravação não altera P. Não confundir essa última hipótese com todas as falhas reais de escrita.

| Ação | M (quantidade) | P (quantidade) |
|---|---:|---:|
| Abrir cadastro já gravado | 2 | 2 |
| Editar quantidade | 5 | 2 |
| Salvar com sucesso | 5 | 5 |
| Editar novamente | 8 | 5 |
| Falha simulada antes da gravação | 8 | 5 |
| Fechar sem salvar | ausente | 5 |
| Abrir novamente | 5 | 5 |

Estado ausente não é quantidade zero. Se o programa estivesse fechado, não existiria M nesse modelo; P ainda existiria. Se o arquivo estivesse ausente, corrompido ou inacessível, seria necessário distinguir a condição e não simplesmente recuperar zero. Este exemplo presume P existente, válido e legível. Não promete que salvar sempre conclui nem que toda falha preserva P.

Uma mudança em M pode ser válida e ainda não persistida; uma versão em P pode ser recuperável e desatualizada. Uma interface pode indicar alterações não salvas comparando versões ou usando um indicador de edição. O método concreto depende da aplicação; reverter manualmente uma edição pode fazer M voltar a coincidir com P.

## 5. Dado, formato e meio físico

A aula 601 usa o exemplo de um valor como 42: seu significado depende do contexto. Em P01, a quantidade 42 representa unidades de um material fictício, não bytes livres ou um identificador. Para recuperar dados, precisamos saber como interpretar o conteúdo registrado: nomes dos campos, tipos, limites, codificação, estrutura e versão de formato. Esses metadados integram o contrato de interpretação, embora nem todos precisem estar escritos em cada registro.

| Conceito | Exemplo |
|---|---|
| Fato | Há três cabos cadastrados |
| Dado | quantidade 3 |
| Representação | dígito textual 3 ou inteiro em memória |
| Formato | regras de organização dos campos no arquivo |
| Meio | SSD que conserva os bytes |
| Aplicação | interpreta o arquivo e oferece operações |

Um arquivo estruturado não fornece por si só serviços de um SGBD. Um banco reúne dados organizados; o SGBD administra definição, consulta, modificações e mecanismos de integridade, acesso e recuperação. SQLite é exemplo de SGBD incorporado à aplicação, não requisito deste projeto. Um arquivo persistente pode conter dados inválidos ou sem contexto; sua existência não demonstra consistência.

## 6. Persistir, recuperar e proteger

Persistência: conservar dados além da duração da execução normal. Consistência: respeitar as regras do domínio e da representação. Durabilidade: sobrevivência das alterações confirmadas diante das falhas abrangidas por uma garantia definida; não inferir garantia contra qualquer desligamento a partir de um retorno de sucesso. Disponibilidade: possibilidade de acesso quando necessário. Confidencialidade: limitar acesso indevido. Backup: cópia destinada à recuperação, com verificação e estratégia de restauração.

Salvar documento atualiza a versão associada; Salvar como pode criar outro destino, formato ou nome e alterar o arquivo ativo. Recuperação automática pode oferecer versões intermediárias após falha; não garante recuperar todas as mudanças. Cópia no mesmo disco não protege contra todas as falhas desse disco. Essas distinções serão retomadas em B e E; não pressupor conhecimento de comandos Word específicos aqui.

No P01, inventário fictício, o estado de trabalho pode manter id, descrição e quantidade de cada item. O programa deve registrar o estado em formato definido e recuperar apenas estado válido. Uma mensagem "Cadastro concluído" pode indicar atualização em memória, enquanto "Arquivo gravado" exige que a operação de gravação tenha sido concluída conforme contrato. Em caso de falha, informar o que se sabe sem prometer recuperação inexistente. A aula 308 será retomada em E, não é pré-requisito desta unidade.

## 7. Atividades de aplicação

### A1. Operações
Digitar quantidade e exibi-la na tela prova que ela foi salva?
Pista: entrada, processamento e saída não são confirmação de gravação.
Solução: não; pode existir apenas no estado de trabalho.

### A2. Recurso
Qual recurso normalmente mantém os dados de trabalho de um programa?
Pista: memória principal.
Solução: RAM, com auxílio de outros níveis de memória e gerenciamento do sistema.

### A3. Volatilidade
Aumentar RAM de 8 para 16 GB permite recuperar automaticamente alterações não salvas?
Pista: capacidade não é duração lógica.
Solução: não.

### A4. Cache
Cache da CPU é um local indicado para guardar documentos permanentemente?
Pista: função típica.
Solução: não; acelera acessos de execução e em geral é volátil.

### A5. Firmware
Firmware é necessariamente armazenado em ROM que nunca pode ser regravada?
Pista: software versus tecnologia.
Solução: não; pode estar em flash regravável, conforme dispositivo.

### A6. Paginação
Uma página foi transferida para swap. Isso equivale a salvar um arquivo de cadastro?
Pista: contrato de recuperação da aplicação.
Solução: não.

### A7. Fechamento
Um programa sem mecanismo de salvamento é fechado enquanto computador segue ligado. Estado de trabalho permanece disponível à nova execução?
Pista: duração do processo.
Solução: não necessariamente; no modelo sem recuperação, não.

### A8. Rastreio
P=2, abrir, editar para 7, salvar, editar para 9, fechar, abrir. Qual quantidade recuperada?
Pista: último salvamento.
Solução: 7.

### A9. Falha delimitada
P=4, M=6, falha simulada antes de escrever. Quais valores?
Pista: nenhuma mudança no destino.
Solução: P=4, M=6; isso não generaliza para falhas durante gravação.

### A10. Zero
Arquivo inexistente significa quantidade zero?
Pista: ausência versus valor.
Solução: não; são estados distintos.

### A11. Contexto
Dois programas leem 42, um como ID e outro como quantidade. O dado sozinho determina significado?
Pista: metadados.
Solução: não; contrato define interpretação.

### A12. Formato
Arquivo existe em SSD, mas contém bytes que não respeitam o formato. Persistência garante consistência?
Pista: propriedades independentes.
Solução: não.

### A13. Banco
Um arquivo textual com registros oferece automaticamente coordenação concorrente e controle de integridade de SGBD?
Pista: separar dados e serviço.
Solução: não; mecanismos precisam ser implementados.

### A14. Backup
Uma cópia no mesmo SSD protege contra a perda física completa da unidade?
Pista: independência do meio.
Solução: não; pode ajudar contra certas perdas lógicas, não essa falha.

### A15. Mensagem
Qual mensagem é mais adequada após validar e atualizar somente M: "Arquivo salvo" ou "Alterações em memória"?
Pista: operação efetiva.
Solução: "Alterações em memória"; não alegar gravação.

### A16. Diagnóstico
Um cadastro salvo não pode ser aberto. Isso prova defeito físico do SSD?
Pista: separar aplicação, formato, caminho, permissões e meio.
Solução: não; são hipóteses distintas e precisam de evidências.

## 8. Síntese e continuidade

Persistir exige um mecanismo explícito de conservação e recuperação, não apenas memória, tela ou confirmação. A versão gravada pode diferir da versão de trabalho. O meio físico, a representação e as regras de interpretação têm responsabilidades diferentes. Na unidade B, localizaremos arquivos e distinguiremos caminhos, nomes, extensões, cópias e formatos, preparando o contrato P01.

## Registro editorial

Reconsultados integralmente os capítulos pertinentes de [101](../../modules/aula101.json) (2,4,5), [103](../../modules/aula103.json) (hierarquia, RAM e memória virtual, cache/ROM/firmware, armazenamento secundário) e [601](../../modules/aula601.json) (1–4). Apostilas originais não reabertas. Exemplos e rastreamento autorais. Conferência JavaScript: 2401 sequências de quatro operações sobre estado idealizado com destino existente e válido, 28812 comparações de M, P e condição de abertura. Falha simulada somente antes da gravação; não teste de arquivos, sistema operacional, Java, hardware ou perda de energia. Não há código Java completo a registrar no validador. Manifestos, runtime e banco transversal preservados. CI do catálogo e CI Java pendentes.
