# Do projeto à entrega reproduzível — B. Ambiente, versões e dependências

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas302,304,402; unidade A. Etapa 5. Entrega escrita suficiente.

## Objetivos

- Distinguir requisitos de construção, execução e edição.
- Separar versões de ferramenta, linguagem, API e bytecode.
- Explicar dependências e classpath no contexto do R01.
- Elaborar matriz de ambiente com limites de evidência.

## 1. Ambiente de desenvolvimento e ambiente de execução

A aula 302 apresenta IDE, JDK, compilador e JVM. A aula 304 situa Swing na plataforma Java SE; a 402 distingue arquivos, pastas e atalhos. Nesta unidade, relacionamos esses conceitos aos requisitos de uma entrega reconstruível. IDE é ferramenta de desenvolvimento, não linguagem. JDK fornece ferramentas como javac, java e jar; JVM executa bytecode. Uma distribuição de Java pode organizar seus componentes de forma diferente conforme versão. Não pressupor que toda instalação capaz de executar Java inclua javac.

O autor pode usar NetBeans 8.2 com JDK 8; outra pessoa pode usar editor de texto e um JDK moderno. A pergunta não é se os ambientes têm aparência igual, mas se os requisitos da construção e da execução são satisfeitos. R01 não exige IDE, Swing, rede ou dependências externas. Para reconstruir, precisa de fontes, ferramentas e instruções; para executar um JAR já construído, precisa de ambiente Java compatível. O próprio JAR não contém necessariamente uma JVM.

Exemplo resolvido: uma pessoa tem java disponível, mas javac não está acessível. Ela pode conseguir executar um artefato compatível, mas não se demonstrou que consegue reconstruí-lo. Investigar disponibilidade e localização das ferramentas antes de instalar ou mudar configurações. Não confundir atalho da IDE com instalação completa.

## 2. Quatro dimensões da versão

Distinguir a versão da ferramenta, o nível da linguagem, as APIs disponíveis e a versão do formato de classe. O compilador pode ser mais recente que a plataforma-alvo. Sintaxe aceita não garante API disponível; bytecode aceito não garante que todas as classes e métodos chamados estejam presentes durante a execução.

| Dimensão | Exemplo | Pergunta |
|---|---|---|
| Ferramenta | javac de JDK 21 | Quem construiu? |
| Linguagem | Java 8 | Quais construções sintáticas são aceitas? |
| API | plataforma Java SE 8 | Quais classes e métodos da plataforma podem ser usados? |
| Bytecode | versão principal 52 | Qual formato de classe foi gerado? |
| Execução | JVM 8 ou 21 | Em qual ambiente o comportamento foi observado? |

Java 8 utiliza versão principal 52 de class file; Java 21 utiliza 65. Uma JVM antiga normalmente rejeita classes cujo formato excede o suportado, por exemplo UnsupportedClassVersionError. Isso não significa que toda falha de execução seja incompatibilidade de bytecode. Ausência de dependência e lógica incorreta são outras hipóteses.

Exemplo: String.isBlank foi introduzido no Java 11. Usar sintaxe que já existia no Java 8 não torna essa chamada compatível com API 8. Um compilador moderno configurado apenas para nível de linguagem e bytecode pode ainda enxergar APIs modernas se a plataforma de referência não for restringida. Não resolver ausência de método simplesmente trocando extensão, renomeando JAR ou alterando número de versão no README.

## 3. Dois perfis de construção declarados

R01 terá alvo Java 8 e dois perfis de referência: JDK 8 e JDK 21. A documentação do javac 21 descreve --release, que compila para regras da linguagem, formato de classe e APIs documentadas da plataforma-alvo suportada. JDK 8 não oferece essa opção. O perfil JDK 8 usa javac da própria versão, sem --release. O perfil JDK 21 utiliza --release 8. Não combinar --release com -source/-target, nem recomendar -source/-target isoladamente como garantia de API antiga.

A restrição de APIs da plataforma não resolve incompatibilidades de bibliotecas externas, comportamento específico de sistema, recursos ausentes ou bugs. JDK 21 compilando com alvo 8 e executando em Java 21 constitui evidência de construção para o alvo e execução naquele ambiente; não constitui teste em JVM 8 real. Uma distribuição moderna pode não suportar todos os alvos históricos; consultar a ferramenta escolhida em vez de presumir.

Referências oficiais: [javac JDK 21](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html), [javac JDK 8](https://docs.oracle.com/javase/8/docs/technotes/tools/windows/javac.html), [JVMS 21, formato de classe](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-4.html) e [String Java 11](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/lang/String.html#isBlank()). Os comandos completos de compilação serão introduzidos e verificados em C. Nesta unidade os perfis são especificações, não resultados de execução.

## 4. Dependências de plataforma e externas

Dependência é um recurso necessário para construir, executar ou realizar determinada tarefa do projeto. Java SE fornece bibliotecas da plataforma, como java.lang e Swing. Uma aplicação Swing não precisa do NetBeans apenas para existir, mas pode depender de ambiente gráfico, recursos, bibliotecas adicionais ou configurações de construção. O suporte de Swing convencional não demonstra suporte no runtime interno da Pythoteca 2.

Uma biblioteca externa pode ser necessária em construção e execução; uma ferramenta de teste pode ser necessária apenas na verificação; um plugin de IDE pode ser necessário apenas na edição de determinado projeto. Classificar por fase e declarar nome, versão, origem autorizada e forma de obtenção. Não copiar JAR aleatório da internet para resolver erro, nem incluir credenciais, cache ou diretório privado. Não presumir que uma dependência instalada no computador de origem acompanha automaticamente o projeto.

R01 usa somente APIs da plataforma-alvo, sem dependências externas obrigatórias. Não inventar necessidade de Maven, Gradle, NetBeans ou Swing. Isso não significa ausência total de requisitos: precisa de Java compatível; javac e jar são ferramentas de construção. Se outro projeto usar biblioteca, a entrega deve explicar como obtê-la legitimamente e garantir versão adequada; este laboratório não exige baixar nada.

## 5. Classpath e nome qualificado

Classpath é caminho de busca de classes e recursos para ferramentas e carregamento de classes no contexto abordado. Não é sinônimo de PATH do sistema, que ajuda o shell a localizar executáveis, nem de diretório de trabalho, nem de pacote. O nome qualificado entrega.Classificador identifica a classe; se build/classes for raiz de classes, o arquivo esperado é build/classes/entrega/Classificador.class. Apontar classpath para build/classes/entrega não representa a raiz correta nesse exemplo.

A opção -cp ou -classpath permite declarar caminho de busca explicitamente; em caminhos múltiplos o separador usual é : em Linux e ; em Windows. Não transportar literalmente uma linha de comando de um shell a outro sem verificar aspas e separadores. Espaços em caminhos podem exigir aspas. Uma opção explícita evita depender de CLASSPATH global; o comportamento padrão na ausência de configuração não deve ser confundido com descoberta recursiva de qualquer pasta.

Exemplo conceitual: duas bibliotecas hipotéticas lib/a.jar e lib/b.jar. Um classpath com ambos pode ser escrito como lib/a.jar:lib/b.jar em Linux ou lib/a.jar;lib/b.jar em Windows, com aspas adequadas quando usado em shell. São exemplos de valores, não instruções de instalação nem dependências do R01. A unidade C mostrará execução por classes e por JAR. Em java -jar, a entrada vem do manifesto do JAR e outras configurações de classpath na linha de comando são ignoradas pelo lançador nesse modo; não aplicar automaticamente o modelo de -cp a -jar.

Referências: [java JDK 21](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html) e [classpath JDK 8](https://docs.oracle.com/javase/8/docs/technotes/tools/windows/classpath.html).

## 6. Laboratório escrito: matriz de ambiente R01

Recupere o [planejamento](multidisciplinas-entrega-reproduzivel.md) e o inventário de A. A matriz deve separar requisito declarado, ambiente observado e evidência. Nunca preencher observação com suposição.

| Item | Requisito declarado | Observação de exemplo |
|---|---|---|
| Sistema e arquitetura | ambiente compatível com JDK escolhido | não observado |
| Ferramenta de construção | JDK 8 ou JDK 21 com alvo 8 | não observado |
| Ferramenta de empacotamento | jar do JDK declarado | não observado |
| Execução | Java compatível com alvo e APIs | não observado |
| Fonte | src/entrega/Classificador.java | planejado para C |
| Codificação | UTF-8 para fonte, explicitada na construção | não observado |
| Diretório | raiz R01 declarada, saídas em pasta nova | planejado |
| Dependências externas | nenhuma obrigatória | contrato |
| IDE/GUI | nenhuma obrigatória | contrato |

Comandos informativos opcionais: java -version e javac -version. São consultas, não instalação ou alteração; se não disponíveis, registrar mensagem real. Podem escrever versão em stdout ou stderr conforme ferramenta, por isso capturar ambos quando relevante. Um shell pode localizar java e javac de instalações diferentes. No terminal POSIX, command -v java e command -v javac ajudam a identificar comandos resolvidos; no PowerShell, Get-Command java e Get-Command javac são consultas correspondentes, não sintaxe universal. Não executar comandos em máquina de terceiros sem autorização. O caminho mostrado pode incluir informações pessoais: omitir ou substituir partes sensíveis no relatório público sem comprometer a descrição do ambiente.

Exemplo resolvido: relatório hipotético declara JDK 8, mas anota javac 21 e java 21. Corrigir declaração para JDK 21, verificar uso de --release 8 na construção futura e registrar execução Java 21; não afirmar teste JVM 8. Se NetBeans seleciona outra plataforma, registrar a configuração do projeto e a ferramenta realmente usada, não apenas a versão encontrada no terminal.

Entregue matriz por perfil, classificação das dependências por fase e explicação do classpath esperado. Oito critérios previstos: construção e execução separadas; JDK e IDE distintos; versão observada separada da declarada; alvo 8 explicado; API/bytecode diferenciados; dependências sem invenção; raiz de classes correta; limites de evidência registrados. Não exigir prática. Nenhuma construção de R01 nesta unidade.

## 7. Atividades de aplicação

### B1. IDE
NetBeans é linguagem Java?
Pista: Ferramenta versus linguagem.
Solução: Não; é ambiente integrado.

### B2. Ferramentas
java disponível demonstra javac disponível?
Pista: Execução versus construção.
Solução: Não.

### B3. Artefato
JAR contém necessariamente uma JVM?
Pista: Ambiente externo.
Solução: Não.

### B4. Versão
Java 8 usa qual versão principal de class file?
Pista: Formato.
Solução: 52.

### B5. API
Sintaxe Java 8 garante String.isBlank disponível?
Pista: API introduzida depois.
Solução: Não.

### B6. Perfil 8
JDK 8 aceita --release 8?
Pista: Opção posterior.
Solução: Não.

### B7. Perfil 21
Qual opção restringe alvo de compilação em JDK 21?
Pista: Plataforma-alvo.
Solução: --release 8.

### B8. Limite
Compilar para alvo 8 e executar em JVM 21 comprova JVM 8 real?
Pista: Ambiente observado.
Solução: Não.

### B9. Target
-source/-target sozinhos garantem API antiga?
Pista: API separada.
Solução: Não.

### B10. Swing
Swing exige necessariamente NetBeans para executar?
Pista: Biblioteca da plataforma.
Solução: Não.

### B11. Dependência
R01 precisa de JAR externo obrigatório?
Pista: Contrato.
Solução: Não.

### B12. Fases
Uma ferramenta exclusiva de teste é necessariamente dependência de execução final?
Pista: Classificar por fase.
Solução: Não.

### B13. Nome
Qual ponto de entrada qualificado R01?
Pista: Pacote e classe.
Solução: entrega.Classificador.

### B14. Raiz
Se classe está em build/classes/entrega, qual raiz do classpath?
Pista: Pasta acima do pacote.
Solução: build/classes.

### B15. PATH
PATH e classpath são equivalentes?
Pista: Executáveis versus classes.
Solução: Não.

### B16. Separador
Qual separador usual de classpath múltiplo Linux/Windows?
Pista: Plataformas.
Solução: Dois-pontos no Linux; ponto e vírgula no Windows.

### B17. Versão observada
Relatório diz JDK 8, javac -version retorna 21. Qual providência?
Pista: Evidência.
Solução: Registrar versão real e verificar perfil de construção.

### B18. Privacidade
É preciso divulgar caminho pessoal integral para provar ambiente?
Pista: Evidência suficiente.
Solução: Não; registrar dados técnicos e omitir partes sensíveis.

## 8. Síntese e continuidade

Uma entrega reconstruível declara o que é necessário, em que versão e para qual fase. A IDE não substitui o JDK; a capacidade de executar não prova capacidade de construir. Linguagem, API, formato de classe e JVM precisam ser avaliados separadamente. Classpath identifica raízes de busca, não é o PATH. Evidência de execução precisa indicar ambiente efetivamente testado.

Em C, construiremos Classificador.java, preservando pacote entrega, entrada e contrato R01; mostraremos execução por classes e por JAR e adaptaremos o validador editorial de maneira mínima e verificável. Não exigir instalação, execução externa ou revisão do runtime nesta etapa.

## Registro editorial

Reconsultados capítulos pertinentes de [302](../../modules/aula302.json), [304](../../modules/aula304.json) e [402](../../modules/aula402.json). Referências oficiais Oracle de JDK 8/21 e JVMS vinculadas ao conteúdo. Apostilas originais não reabertas. Matriz, perfis e oito critérios previstos constituem aprofundamentos autorais. Comandos informativos apresentados como consultas opcionais, não executados nesta unidade. Nenhum fonte Java completo, instalação, construção, teste em JVM 8, NetBeans ou runtime interno. Contrato R01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
