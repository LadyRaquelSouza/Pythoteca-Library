# Do projeto à entrega reproduzível — C. Construção, recursos e artefatos

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas302,304,402; A,B. Etapa 5. Entrega escrita suficiente; prática Java opcional.

## Objetivos

- Construir fonte com pacote e alvo Java 8.
- Executar por classes e JAR, distinguindo manifesto e classpath.
- Interpretar argumentos, canais e status conforme contrato R01.
- Elaborar matriz de verificação sem confundir previsão e evidência.

## 1. Construir não é salvar nem executar

A aula 302 apresenta JDK, compilador, JVM, pacotes, classe principal e construção no NetBeans. A aula 304 destaca a preservação dos fontes e metadados do GUI Builder. A aula 402 trabalha organização de arquivos e pastas. A unidade A distinguiu origem e saída; B declarou perfis de ambiente. Nesta unidade, a construção por linha de comando e o empacotamento constituem aprofundamento autoral.

Construir transforma fontes em saídas e pode empacotá-las; executar inicia uma aplicação. Salvar um .java não atualiza automaticamente todo artefato antigo. Uma compilação sem erro não prova comportamento correto; um JAR existente não prova que seu manifesto indica a entrada desejada. O projeto precisa registrar cada etapa.

Usaremos R01, aplicação de console, sem Swing, dependências externas, rede ou persistência. A classe pública entrega.Classificador é o único ponto de entrada. A execução externa é opcional, a entrega escrita é suficiente. Não excluir arquivos para simular build limpo; preparar uma cópia nova do projeto, sem saídas antigas.

## 2. A regra antes do artefato

O [contrato R01](multidisciplinas-entrega-reproduzivel.md) exige exatamente um argumento de linha de comando, contendo exatamente um dígito ASCII de 1 a 9. Não é leitura interativa: String[] args contém os argumentos fornecidos pelo lançador após o nome da classe ou JAR. args.length informa a quantidade de argumentos. A expressão args.length != 1 || !args[0].matches("[1-9]") usa curto-circuito: se a quantidade de argumentos é diferente de um, não acessa args[0]. matches verifica a string inteira; não remover espaços, sinais ou zeros iniciais. Depois de validar, subtrair o caractere '0' do único dígito obtém o inteiro correspondente, por aritmética de caracteres Java.

| Entrada | stdout (linha) | stderr | Status |
|---|---|---|---:|
| 1, 2 ou 3, cada um separadamente | FAIXA: BASICA | vazio | 0 |
| 4, 5 ou 6, cada um separadamente | FAIXA: INTERMEDIARIA | vazio | 0 |
| 7, 8 ou 9, cada um separadamente | FAIXA: AVANCADA | vazio | 0 |
| Nenhum, vários ou um argumento inválido | vazio | ERRO: informe um digito de 1 a 9 | 2 |

stdout é a saída padrão, stderr o canal de erro; ambos podem aparecer no mesmo terminal. O código de saída é um resultado do processo, não texto impresso. System.exit(2) solicita encerramento com status 2; retorno normal de main neste programa resulta em 0. println acrescenta quebra de linha da plataforma. Não confundir argumento vazio com ausência de argumento. Exemplo: 3 cai na primeira faixa, 4 na segunda, 7 na terceira; "03" é inválido mesmo representando três numericamente.

## 3. Fonte completo e compilação

Salvar o bloco integral como src/entrega/Classificador.java na raiz R01. O package corresponde à organização convencional dos fontes. Código Java 8, sem GUI ou biblioteca externa:

```java
package entrega;

public final class Classificador {
    public static void main(String[] args) {
        if (args.length != 1 || !args[0].matches("[1-9]")) {
            System.err.println("ERRO: informe um digito de 1 a 9");
            System.exit(2);
            return;
        }
        int quantidade = args[0].charAt(0) - '0';
        if (quantidade <= 3) {
            System.out.println("FAIXA: BASICA");
        } else if (quantidade <= 6) {
            System.out.println("FAIXA: INTERMEDIARIA");
        } else {
            System.out.println("FAIXA: AVANCADA");
        }
    }
}
```

Preparar uma pasta nova de trabalho contendo os fontes. A partir da raiz R01, criar build/classes e dist com o gerenciador de arquivos ou, em shell POSIX, com mkdir -p build/classes dist. No PowerShell, em pasta nova, usar New-Item -ItemType Directory -Path build/classes,dist -Force; -Force aqui se refere à criação de diretórios, não à limpeza de conteúdo. Não reutilizar saídas antigas. Conferir que javac e java pertencem ao perfil declarado. Executar uma etapa por vez, parar se falhar e não continuar para empacotamento após erro.

Perfil JDK 21:

```sh
javac --release 8 -encoding UTF-8 -d build/classes src/entrega/Classificador.java
```

Perfil JDK 8 (alternativo, não executar os dois no mesmo diretório de saídas):

```sh
javac -encoding UTF-8 -d build/classes src/entrega/Classificador.java
```

-encoding declara codificação da origem, -d estabelece a raiz das classes. Resultado esperado: build/classes/entrega/Classificador.class. O perfil moderno restringe linguagem/API/formato ao alvo 8; execução em JVM 8 real continua teste separado. Referências oficiais: [javac 21](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html) e [javac 8](https://docs.oracle.com/javase/8/docs/technotes/tools/windows/javac.html).

## 4. Executar classes e verificar o processo

A partir da mesma raiz, executar:

```sh
java -cp build/classes entrega.Classificador 4
```

Saída esperada: FAIXA: INTERMEDIARIA, seguida de quebra de linha, stderr vazio e status 0. O argumento 4 vem após a classe. A raiz do classpath é build/classes, não build/classes/entrega; o nome da classe é qualificado, sem extensão .class. Em Linux e Windows, se um caminho contiver espaço, delimitar o argumento com aspas apropriadas ao shell. Não usar java Classificador.java como equivalente ao procedimento: execução direta de fonte é outro recurso de versões modernas, não o perfil Java 8.

Para observar um caso inválido simples, executar java -cp build/classes entrega.Classificador 10. Espera-se stderr com a mensagem do contrato, stdout vazio e status 2. Consultar imediatamente o status no shell: echo "$?" em POSIX; $LASTEXITCODE em PowerShell. Outra execução pode alterar esse valor. Para separar canais, em uma pasta de trabalho nova usar redirecionamento 1>saida.txt 2>erro.txt; verificar sem sobrescrever registros anteriores que devam ser preservados. O PowerShell pode transcodificar ou tratar stderr de forma diferente conforme versão; não utilizar captura textual do shell como prova de identidade de bytes. Para oráculo exato, usar o processo capturado pelo validador e explicitar normalização de quebra de linha.

Os exemplos de 4 e 10 representam casos previstos, não resultado observado em computador do estudante. O CI testa o programa original, não todos os shells ou configurações. Referências: [java 21](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html), [java 8](https://docs.oracle.com/javase/8/docs/technotes/tools/unix/java.html).

## 5. Empacotar e identificar recursos

JAR é um arquivo de distribuição baseado em ZIP que pode conter classes, recursos e metadados. Nem todo JAR é executável. Para java -jar, o manifesto deve indicar a classe de entrada. Em ambos os perfis, a partir da raiz e após compilação bem-sucedida:

```sh
jar cfe dist/R01-1.0.0.jar entrega.Classificador -C build/classes .
jar tf dist/R01-1.0.0.jar
java -jar dist/R01-1.0.0.jar 4
```

c cria, f indica arquivo, e define entrada; -C build/classes . inclui conteúdo a partir da raiz de classes, sem prefixar build/classes no arquivo. A listagem deve incluir META-INF/MANIFEST.MF e entrega/Classificador.class. Main-Class: entrega.Classificador é o atributo esperado do manifesto gerado. A listagem identifica entradas, não prova conteúdo correto nem execução. java -jar usa a entrada declarada no manifesto; não misturar -cp com -jar esperando que a opção de classpath substitua esse comportamento. Neste contrato não há dependências externas ou recursos obrigatórios.

Recursos de outros projetos podem ser textos, imagens ou configurações lidas em execução. Se forem recursos de classpath, precisam estar disponíveis na raiz de busca ou dentro do JAR em caminho coerente. Um caminho de sistema de arquivos relativo ao diretório atual não identifica automaticamente um recurso dentro do JAR. Exemplo conceitual separado: recurso entrega/ajuda.txt dentro do classpath, consultável por uma API de recursos com nome absoluto /entrega/ajuda.txt a partir de uma classe. Não adicionar esse recurso ao contrato R01 nem exigir implementação. Em Swing, preservar .java/.form para edição; empacotar classes e recursos efetivamente necessários, sem presumir que .form seja requisito de execução.

Referências: [jar 8](https://docs.oracle.com/javase/8/docs/technotes/tools/unix/jar.html), [definir ponto de entrada](https://docs.oracle.com/javase/tutorial/deployment/jar/appman.html) e [especificação JAR 21](https://docs.oracle.com/en/java/javase/21/docs/specs/jar/jar.html). JAR gerado em momentos diferentes pode ter metadados e bytes distintos; reconstrução funcional não garante hash idêntico.

## 6. Laboratório escrito e validação automatizada

A entrega escrita contém árvore antes/depois, perfil escolhido, sequência de comandos, explicação de classpath e manifesto, matriz de entradas e resultados previstos. Na prática opcional, construir em pasta nova, listar JAR, executar pelas duas modalidades, registrar versão real, stdout, stderr e status. Não instalar nem modificar sistema para cumprir a atividade.

O validador editorial preserva a compilação dos exemplos anteriores com alvo 8 e suas expectativas. R01 tem verificador dedicado no mesmo script: extrai o bloco original, registra SHA-256, cria src/entrega, build/classes e dist em diretório temporário com espaço no nome, compila, verifica formato de classe 52, gera JAR pelo comando do capítulo 5, inspeciona conteúdo e manifesto, compara classe empacotada com classe compilada. Executa a matriz abaixo por classes e JAR; captura saída textual UTF-8 com normalização de quebras de linha pelo subprocesso, sem strip no oráculo R01. Não executa GUI. Não é verificação binária de duas construções nem teste em JVM 8 real.

| ID | Argumentos | Resultado previsto |
|---|---|---|
| C-T01–09 | 1 a 9, individualmente | faixa correspondente, status 0 |
| C-T10 | nenhum | erro, status 2 |
| C-T11 | 1 e 2 | erro, status 2 |
| C-T12 | string vazia | erro, status 2 |
| C-T13 | 0 | erro, status 2 |
| C-T14 | 10 | erro, status 2 |
| C-T15 | 03 | erro, status 2 |
| C-T16 | +3 | erro, status 2 |
| C-T17 | -3 | erro, status 2 |
| C-T18 | espaço antes de 3 | erro, status 2 |
| C-T19 | espaço depois de 3 | erro, status 2 |
| C-T20 | espaço isolado | erro, status 2 |
| C-T21 | dígito árabe-indiano ٣ | erro, status 2 |

São 21 casos de argumentos, 42 execuções previstas em duas modalidades; não contar compilação, inspeção de manifesto e comparação de bytes como casos de argumentos. Todos os casos de sucesso têm stderr vazio; todos os erros têm stdout vazio. O relatório deve distinguir a matriz prevista dos logs observados nos CIs indicados no registro editorial. Limites: perfil JDK moderno do CI, pasta nova no mesmo ambiente, sem comprovação de comandos em PowerShell/JDK 8 real, sem distribuição de binário. A unidade E aprofundará verificação independente e diagnóstico.

Oito critérios de entrega: fonte e pacote coerentes; perfil e comando corretos; saídas separadas; entrada qualificada; classpath correto; JAR com manifesto coerente; canais/status e variantes de entrada corretos; evidências e limitações distinguidas.

## 7. Atividades de aplicação

### C1. Salvar
Salvar .java garante JAR atualizado?
Pista: Etapas distintas.
Solução: Não; reconstruir.

### C2. Argumento
R01 lê teclado interativamente?
Pista: args.
Solução: Não; recebe argumentos do lançador.

### C3. Curto-circuito
Por que testar args.length antes de args[0]?
Pista: ||.
Solução: Evita acesso quando não há argumento.

### C4. Formato
03 é válido?
Pista: Exatamente um dígito.
Solução: Não.

### C5. Faixa
Qual resultado de 4?
Pista: Limites.
Solução: FAIXA: INTERMEDIARIA.

### C6. Erro
Qual status de 10?
Pista: Contrato.
Solução: 2; mensagem em stderr, stdout vazio.

### C7. Alvo
Qual opção usar em JDK 21 para Java 8?
Pista: Perfil B.
Solução: --release 8.

### C8. JDK8
Usar --release 8 no javac 8?
Pista: Opção posterior.
Solução: Não.

### C9. Saída
Qual papel de -d?
Pista: Raiz de classes.
Solução: Determina diretório de saída.

### C10. Pacote
Onde fica Classificador.class?
Pista: Raiz mais pacote.
Solução: build/classes/entrega/Classificador.class.

### C11. Classpath
Qual raiz correta?
Pista: Pasta acima do pacote.
Solução: build/classes.

### C12. Entrada
Executar entrega.Classificador.class como nome de classe?
Pista: Nome qualificado.
Solução: Não; entrega.Classificador.

### C13. Status
Texto de erro e código de saída são iguais?
Pista: Canais.
Solução: Não.

### C14. Manifesto
Qual atributo indica entrada do JAR?
Pista: Metadado.
Solução: Main-Class.

### C15. Empacotamento
Qual função de -C build/classes .?
Pista: Raiz interna.
Solução: Inclui conteúdo relativo à raiz de classes.

### C16. Recursos
Arquivo relativo ao diretório atual é automaticamente recurso dentro de JAR?
Pista: Localização.
Solução: Não.

### C17. Evidência
jar tf comprova comportamento correto?
Pista: Listagem versus execução.
Solução: Não.

### C18. Reprodução
Duas construções funcionais necessariamente têm SHA-256 igual?
Pista: Metadados e bytes.
Solução: Não.

## 8. Síntese e continuidade

Construção transforma fontes em classes; empacotamento organiza classes e recursos; execução produz comportamento observável. Cada fase tem critérios próprios. JAR executável necessita entrada adequada e ambiente compatível. Registrar stdout, stderr e status permite distinguir sucesso e erro sem confiar na aparência do terminal.

Em D, prepararemos documentação e distribuição do R01, mantendo fonte original e instruções coerentes com a versão. O teste Java editorial não substitui documentação, avaliação independente ou revisão futura Java/Swing da Pythoteca 2.

## Registro editorial

Reconsultados capítulos pertinentes de [302](../../modules/aula302.json), [304](../../modules/aula304.json) e [402](../../modules/aula402.json). Documentação oficial Oracle consultada para javac, java, jar e Main-Class. Apostilas originais não reabertas. R01, comandos, matriz e critérios são aprofundamentos autorais. Fonte completo Classificador registrado no validador no mesmo PR; 21 casos por modalidade, 42 execuções previstas. CI inicial 46798956449 rejeitou avisos de javac; correção do validador 8702c00 preservou os diagnósticos sem alterar o fonte. CI corrigido 46799230223 e CI F 46803439918 aprovaram 42/42 execuções R01 e 23/23 entradas transversais. Nenhum resultado de JVM 8 real, PowerShell, GUI, NetBeans ou runtime interno declarado. Contrato R01, manifestos distribuídos, runtime, banco transversal e revisão futura Java/Swing preservados.
