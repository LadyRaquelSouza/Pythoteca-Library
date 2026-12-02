# Do projeto à entrega reproduzível — D. Documentação, versão e distribuição

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas402,501,505; A,C. Etapa 6. Entrega escrita suficiente.

## Objetivos

- Elaborar README operacional e relatório de verificação.
- Distinguir versão, revisão, ambiente e identidade de artefato.
- Planejar distribuição preservando originais e informações privadas.
- Interpretar hash e evidência sem prometer reprodução binária.

## 1. Documentação como parte da entrega

As aulas 402, 501 e 505 distinguem operações sobre arquivos, originais editáveis, formatos de distribuição, versões e proteção de informações. Nesta unidade, aplicamos essas bases à entrega de um programa. README não é apenas apresentação: deve explicar finalidade, pré-requisitos, origem dos arquivos, reconstrução, execução e limites. Um relatório separado permite registrar evidências sem transformar cada instrução em histórico de testes.

A pessoa destinatária não deve precisar conhecer o computador do autor, conversar com ele para descobrir o ponto de entrada ou adivinhar qual arquivo é atual. Documentar uma condição não significa que ela foi testada. Distinguir instruções de resultados observados e de hipóteses.

O R01 mantém seu alvo curricular Java 8. O uso de JDK moderno com --release 8 é um perfil adicional de construção, não substituição do Java 8 estudado no curso. Avisos de obsolescência devem ser registrados, não ocultados ou usados para remover o requisito acadêmico. Teste em JVM 8 real permanece pendente, assim como revisão Java/Swing da Pythoteca 2.

## 2. O README operacional

Um README útil responde: o que o programa faz; quais arquivos receber; de que ambiente precisa; como construir e executar; qual resultado esperar; como reconhecer problemas; quais condições ainda não foram verificadas. Não afirmar compatibilidade universal, nem substituir instruções por uma captura.

Modelo de conteúdo para README.md do R01 (proposta escrita, não pacote já distribuído):

- R01 1.0.0: classificador didático de materiais, console, sem persistência, rede ou GUI.
- Origem: src/entrega/Classificador.java; relatório docs/verificacao.md.
- Alvo Java 8; perfil de construção JDK 8 ou JDK 21 com --release 8. Sem biblioteca externa obrigatória. NetBeans não obrigatório.
- Preparar cópia em pasta nova, sem build/dist anteriores. A partir da raiz, criar build/classes e dist.
- Construir usando um dos perfis descritos abaixo; parar se a construção falhar.
- Executar por classes ou JAR; conferir faixa, canal e status.
- Evidências e limitações: consultar docs/verificacao.md; o CI moderno não equivale a teste em JVM 8 real.

Comandos de referência já ensinados em C:
```sh
# Perfil JDK 8:
javac -encoding UTF-8 -d build/classes src/entrega/Classificador.java
# OU perfil JDK 21, em outra pasta de construção nova:
javac --release 8 -encoding UTF-8 -d build/classes src/entrega/Classificador.java
```
Escolher apenas uma linha de compilação conforme perfil. Os comentários são de shell, não parte do comando Java. Após sucesso:
```sh
java -cp build/classes entrega.Classificador 4
jar cfe dist/R01-1.0.0.jar entrega.Classificador -C build/classes .
jar tf dist/R01-1.0.0.jar
java -jar dist/R01-1.0.0.jar 4
```
Exemplo esperado para 4: stdout FAIXA: INTERMEDIARIA, stderr vazio, status 0; para 10: stdout vazio, stderr ERRO: informe um digito de 1 a 9, status 2. Ambas as mensagens terminam com quebra de linha. Para consultar status, usar imediatamente echo "$?" no shell POSIX ou $LASTEXITCODE no PowerShell. Não prometer que todos os shells foram testados.

Markdown é texto com convenções de marcação. Pode ser editado em editor simples; TXT também é opção de documentação textual, mas a estrutura de referência usa README.md. Se entregar relatório em PDF adicional, conservar original editável e conferir a exportação, conforme aulas 501/505.

## 3. Versão do projeto, ferramentas e identidade

A versão didática do R01 é 1.0.0. Ela identifica uma edição do conjunto de fontes e documentação; não é a versão do Java nem do NetBeans. Nomear R01-1.0.0.jar ajuda a identificar o artefato, mas renomear não altera seus bytes nem comprova a origem. Uma alteração de código ou documentação exige decisão explícita sobre a identificação da entrega e atualização coerente dos documentos.

| Identificador | Exemplo | O que identifica |
|---|---|---|
| Versão do projeto | 1.0.0 | edição declarada |
| Versão da ferramenta | OpenJDK 21.0.13.1 | ambiente observado no CI C |
| Alvo Java | 8 | linguagem/API/formato pretendidos |
| Revisão de fonte | commit Git, se utilizado | estado do histórico registrado |
| Nome do arquivo | R01-1.0.0.jar | convenção de distribuição |
| SHA-256 | 64 dígitos hexadecimais | identidade de bytes comparável |

Não exigir Git. Se utilizado, commit identifica uma revisão no histórico; tag é referência nomeada que pode ser administrada ou alterada, portanto registrar o commit correspondente. Uma release pode reunir notas, fontes e artefatos associados à versão, mas a existência de tag ou release não prova teste. Não afirmar uso integral de versionamento semântico apenas pelo formato 1.0.0.

Exemplo: README declara 1.0.0, mas contém instruções de outra revisão e JAR antigo. Corrigir associação dos elementos e reconstruir; não apenas renomear JAR. Histórico, cópia de segurança e sincronização têm finalidades distintas: exclusões sincronizadas podem propagar-se.

## 4. Preparar uma distribuição sem perder originais

Aula 402 distingue copiar e mover; 505 recomenda revisar comentários, alterações, propriedades e informações ocultas. Preparar uma pasta nova de entrega, selecionar itens por função, conferir a árvore e manter originais. Não excluir arquivos desconhecidos, nem usar Shift+Delete como procedimento de limpeza.

Pacote de fontes proposto:
```text
R01-1.0.0-fontes/
  src/entrega/Classificador.java
  README.md
  docs/verificacao.md
```
O nome externo pode variar; a raiz é a pasta que contém src, README e docs. Não incluir build/dist antigos por padrão. Se houver artefato opcional gerado e verificado, identificá-lo separadamente como R01-1.0.0.jar e fornecer documentação coerente. Sem binários no repositório editorial. Uma entrega completa pode reunir fontes e artefato, desde que as categorias estejam claras.

Para outros projetos, recursos, .form e metadados de construção necessários não devem ser excluídos por regra genérica. Preferências locais, caminhos pessoais, credenciais, caches e capturas com dados de terceiros não devem ser incluídos sem necessidade e autorização. Revisar documentos exportados e arquivos ocultos; não desabilitar proteções do Office ou habilitar macros desconhecidas para abrir uma entrega.

ZIP é contêiner de distribuição, não executável Java. JAR também usa estrutura ZIP, mas possui semântica própria de classes e manifesto. Antes de extrair arquivo recebido, inspecionar origem, entradas, tamanho e destino; não confiar em extensão ou extrair sobre projeto existente. Entradas com caminhos absolutos, travessia de diretórios ou links inesperados devem ser tratadas com cautela. Este exercício não exige extrair arquivo desconhecido. Usar pasta nova e ferramentas confiáveis; não executar conteúdo não confiável.

## 5. Integridade, procedência e limites

SHA-256 produz um resumo de 256 bits, normalmente exibido como 64 dígitos hexadecimais. Comparar o hash calculado dos bytes recebidos com uma referência confiável associada ao mesmo arquivo e versão permite detectar divergências de conteúdo. Um hash coincidente não prova autoria, ausência de código malicioso ou funcionamento. Se alguém alterar arquivo e referência juntos, a comparação isolada não estabelece confiança. Assinatura digital, autenticidade de origem e verificação de integridade são conceitos distintos. Não introduzir gestão de chaves nem depender de ferramentas criptográficas externas neste laboratório.

Exemplo real do CI C, run 46799230223, commit 8702c00a0e324798b9a3f8150abf09206ffbb86a:
- Classificador.java extraído: 51eb45fcd59df7cf1664826af622222bfcc9d691bfc014f1aaf67fb5bfbdc108
- JAR gerado naquela execução: e089098c4d91b5a58e9b0b2f7527001214cf51dcf2cc9f7ceff96068b1fabbb6

Esses valores identificam bytes específicos daquela execução, não hashes universais de todo R01. Uma reconstrução pode produzir JAR com metadados diferentes e mesmo comportamento. Não usar o hash daquele JAR como valor obrigatório para builds futuros; se for distribuído um artefato concreto, calcular e associar o hash daquele arquivo à entrega. Fonte salva com outras quebras de linha ou codificação pode ter hash distinto mesmo mantendo comportamento. O CI verifica a classe empacotada contra os bytes compilados na mesma construção.

Se a comparação de um arquivo recebido falhar, não executar como se estivesse íntegro: conferir versão, referência, transferência e origem. Não sobrescrever o original para forçar coincidência. Não afirmar reprodução binária sem controle de ferramentas, metadados e demais entradas.

## 6. Laboratório escrito: documentação e relatório R01

Elaborar README operacional usando C, inventário de fontes de A e matriz de ambiente de B. Preparar uma árvore de distribuição proposta, registro de versão, exemplos de uso, tabela de evidências e limitações. Não exigir envio real nem publicar binário.

Evidência recuperada dos logs do [CI 46799230223](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46799230223), job 143181085890: OpenJDK 21.0.13.1; compilação com --release 8 exit 0; avisos de alvo obsoleto registrados; criação e listagem do JAR exit 0; 42/42 execuções de argumentos aprovadas (21 por classes e 21 por JAR); 23/23 pontos de entrada transversais aprovados. O primeiro CI 46798956449 rejeitou avisos do javac apesar de não haver falha de compilação demonstrada; a correção distinguiu diagnóstico de compilação e status de processo sem flexibilizar oráculos de execução. O fonte R01 não mudou.

| Item do relatório | Estado |
|---|---|
| Construção JDK 21 com alvo 8 | observado no CI |
| Empacotamento e execução R01 | observado no CI |
| Reconstrução por outra pessoa/máquina | não executado |
| JDK 8 e JVM 8 reais | não executado |
| PowerShell, NetBeans e runtime interno | não executado |
| Distribuição pública de JAR | não realizada |

Esses registros não devem ser apresentados como resultados próprios de um estudante que apenas leu o relatório. Identificar fonte da evidência e distinguir observação direta, evidência recuperada e previsão. Incluir procedimento para destinatário relatar problema: versão, ambiente, etapa, comando, status e mensagem, preservando dados pessoais.

Oito critérios previstos: finalidade e requisitos claros; versão e alvo distintos; comandos coerentes com C; árvore e inventário corretos; originais preservados; exclusão de material privado desnecessário na cópia; hashes contextualizados; observações e limitações identificadas. Entrega escrita suficiente. Não executar distribuição, instalação ou exclusão para cumprir critérios.

## 7. Atividades de aplicação

### D1. README
Uma captura de tela substitui instruções de construção?
Pista: Procedimento.
Solução: Não; documentar requisitos, comandos e resultados.

### D2. Formato
PDF distribuído substitui necessariamente original editável?
Pista: Aula 501.
Solução: Não.

### D3. Versão
R01 1.0.0 é versão do JDK?
Pista: Identificadores distintos.
Solução: Não.

### D4. Renomear
Renomear JAR antigo torna-o versão atual?
Pista: Bytes e origem.
Solução: Não.

### D5. Perfil
Avisos de alvo obsoleto exigem abandonar Java 8 curricular?
Pista: Requisito acadêmico.
Solução: Não; registrar e validar o alvo.

### D6. Histórico
Tag sozinha demonstra teste de release?
Pista: Referência versus evidência.
Solução: Não.

### D7. Git
R01 exige Git para entregar fontes?
Pista: Contrato.
Solução: Não.

### D8. Cópia
Preparar entrega exige apagar build do original?
Pista: Pasta nova.
Solução: Não; selecionar cópia e preservar origem.

### D9. Formulário
Excluir todo .form de projeto Swing editável é adequado?
Pista: Metadado necessário.
Solução: Não.

### D10. Privacidade
Captura com credencial pode acompanhar relatório sem revisão?
Pista: Dados sensíveis.
Solução: Não.

### D11. ZIP
Todo ZIP é JAR executável?
Pista: Formato versus semântica.
Solução: Não.

### D12. Extração
Extrair pacote desconhecido sobre projeto atual é recomendável?
Pista: Origem e destino.
Solução: Não; verificar e usar pasta nova.

### D13. Hash
SHA-256 tem quantos bits?
Pista: Resumo.
Solução: 256 bits, 64 hexadecimais.

### D14. Autoria
Hash coincidente prova autoria do arquivo?
Pista: Referência confiável e autenticação.
Solução: Não.

### D15. Reconstrução
JAR reconstruído deve necessariamente ter hash do CI anterior?
Pista: Metadados.
Solução: Não; hash identifica artefato específico.

### D16. Divergência
Hash recebido difere da referência confiável. Executar imediatamente?
Pista: Verificação.
Solução: Não; investigar origem, versão e transferência.

### D17. Relatório
CI moderno aprovado comprova JVM 8 real?
Pista: Ambiente observado.
Solução: Não.

### D18. Evidência
Estudante que leu logs pode dizer que executou pessoalmente 42 testes?
Pista: Origem da evidência.
Solução: Não; citar logs recuperados e separar execução própria.

## 8. Síntese e continuidade

Documentar é declarar condições, instruções e evidências de modo que outra pessoa possa agir com autonomia. Versão, nome, revisão, hash e ambiente identificam coisas diferentes. Preparar cópia selecionada preserva originais e reduz exposição de informações. Integridade de bytes não equivale a confiança, segurança ou reprodução funcional.

Em E, aprofundaremos reconstrução em pasta nova, comparação de modalidades e diagnóstico de divergências, aproveitando inclusive o caso real dos avisos do compilador. Java 8 continua alvo curricular; teste real nesse ambiente e revisão de compatibilidade Java/Swing permanecem pendentes.

## Registro editorial

Reconsultados capítulos pertinentes de [402](../../modules/aula402.json) (1,3,4), [501](../../modules/aula501.json) (3–5) e [505](../../modules/aula505.json) (4–5). Apostilas originais não reabertas. README, versionamento, distribuição e integridade são aprofundamentos autorais. Evidências C recuperadas dos logs do CI 46799230223; nenhum novo teste Java, pacote distribuído, arquivo excluído ou execução JVM 8 realizada em D. Oito critérios previstos. Alvo curricular Java 8 preservado explicitamente; revisão em JVM 8 real e compatibilidade futura Java/Swing pendentes. Contrato R01, manifestos distribuídos, runtime e banco transversal intactos.
