# Do algoritmo ao programa em execução — B. Do fonte ao artefato executável

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas301 (estrutura Java), 302 (IDE, JDK, JVM, construção), 402 (arquivos e pastas); unidade A.
**Áreas:** Java, Lógica de Programação e Sistemas Operacionais. Java 8 como referência curricular; execução de console opcional.

## Problema condutor

Alteramos um programa Java para classificar a soma de 10 e 10, mas ele continua mostrando 13 e BAIXA. O arquivo foi salvo. Por que o resultado pode continuar antigo? Para investigar, é preciso distinguir o fonte que escrevemos, o artefato que foi construído e aquele que efetivamente foi carregado.

## Objetivos

- Distinguir linguagem, IDE, JDK, compilador, bytecode e JVM.
- Relacionar nomes de classes, fontes, artefatos e localização.
- Representar o contrato da unidade A em Java.
- Distinguir salvar, construir e executar, inclusive após falha de compilação.
- Interpretar versões de compilação e execução sem confundir compatibilidade com identidade de ambiente.
- Produzir evidências de que uma execução corresponde à versão pretendida.

## 1. Uma cadeia de responsabilidades

A aula301 apresenta Java, classes e main; a aula302 distingue ferramentas de desenvolvimento, construção e execução; a aula402 esclarece que renomear a extensão de um arquivo não converte seu conteúdo. Recuperamos esses fundamentos para acompanhar a transformação de um programa.

| Elemento | Responsabilidade |
|---|---|
| Java | Linguagem em que expressamos o programa |
| NetBeans | IDE que organiza fontes, projetos e chamadas a ferramentas |
| JDK | Kit com compilador e ferramentas de desenvolvimento e execução |
| javac | Compilador que traduz fontes Java em arquivos de classe |
| Arquivo .class | Artefato binário com estrutura de classe, metadados e, quando aplicável, bytecode |
| JVM | Máquina virtual que carrega e executa código de classes Java conforme suas regras |
| Sistema operacional | Administra recursos e oferece serviços ao ambiente de execução |
| CPU | Executa instruções da arquitetura física |

Bytecode não é o código-fonte e não é diretamente a linguagem de máquina de uma CPU convencional. A JVM pode interpretar bytecode ou traduzi-lo para código nativo durante a execução, conforme sua implementação. Não existe equivalência universal entre uma linha de fonte, uma instrução de bytecode e uma instrução da CPU. A unidade C tratará uma máquina fictícia, não a JVM real.

## 2. O mesmo contrato em Java

O programa completo abaixo usa valores fixos no main para isolar a classificação da interpretação de texto. O método classificar recebe dois int; portanto, podemos testá-lo com diferentes pares sem implementar leitura textual ou exceções nesta etapa.

Arquivo Classificacao.java, sem declaração package:

```java
public class Classificacao {
    public static void main(String[] args) {
        classificar(8, 5);
    }

    static void classificar(int a, int b) {
        if (a < 0 || a > 20 || b < 0 || b > 20) {
            System.out.println("REJEITADA");
        } else {
            int soma = a + b;
            String classe;
            if (soma >= 20) {
                classe = "ALTA";
            } else {
                classe = "BAIXA";
            }
            System.out.println("SOMA: " + soma);
            System.out.println("CLASSE: " + classe);
        }
    }
}
```

main é a entrada convencional desta aplicação; classificar é um método estático da mesma classe. Os parâmetros a e b recebem os valores da chamada; void indica que o método não devolve um valor, embora produza saída. args existe na assinatura convencional, mas não é usado neste exemplo. Alterar a chamada no fonte e recompilar permite testar outro par. Não afirmar que o programa lê dois inteiros digitados pelo usuário: apenas o núcleo recebe inteiros.

| Portugol | Java no exemplo |
|---|---|
| inteiro | int |
| cadeia | String |
| se / senao | if / else |
| ou / e / nao | `\|\|` / `&&` / `!` |
| escreva | System.out.println para uma linha |

A tabela relaciona usos neste exemplo, não afirma que todos os detalhes de tipos e operadores são idênticos. Em Java, println acrescenta terminador de linha; o operador + com texto permite concatenar a representação dos valores. Em Portugol, escreva pode exigir um escape de nova linha explícito. O contrato compara as linhas de resultado, não perguntas de entrada ou mensagens do ambiente.

Saída esperada para a chamada apresentada:

```text
SOMA: 13
CLASSE: BAIXA
```

## 3. Fonte, classe e localização

Em uma pasta de estudo, Classificacao.java contém texto. Uma compilação bem-sucedida deste exemplo simples produz Classificacao.class. A classe pública se chama Classificacao, respeitando maiúsculas e minúsculas. Renomear o arquivo .java para .class não produz um artefato compilado.

Uma fonte pode gerar mais de um arquivo de classe, conforme suas declarações; o exemplo simples não estabelece uma regra universal de um para um. Projetos podem usar pacotes, dependências, pastas de saída ou JARs. Um JAR agrupa arquivos e metadados; não é sinônimo de código nativo nem necessariamente executável por duplo clique.

No NetBeans 8.2, um projeto comum mantém fontes em src e artefatos em local definido pela construção. Formulários Swing também possuem .form para o GUI Builder; preservar esse arquivo junto de .java. O laboratório desta unidade usa console, não substitui os exercícios de JFrame.

## 4. Construir e executar são ações distintas

Laboratório opcional em pasta própria, sem pacote, contendo apenas os arquivos de estudo. Pressupõe JDK instalado e comandos disponíveis. Não instalar, alterar PATH ou executar como administrador para cumprir a unidade.

```sh
javac -version
java -version
javac Classificacao.java
java -cp . Classificacao
```

Os dois primeiros comandos identificam ferramentas. javac compila o fonte indicado. java -cp . Classificacao usa o diretório atual como caminho de classes e lança a classe pelo nome, sem extensão .class. O ponto significa diretório atual; em projeto com pacote, nome qualificado e raiz de classes importam. No Java 8, não usar java Classificacao.java como substituto dessa sequência.

Após erro de compilação, não considerar a construção bem-sucedida. Só executar a segunda etapa como teste da nova versão depois de confirmar a primeira. Em terminal compatível, pode-se usar:

```sh
javac Classificacao.java && java -cp . Classificacao
```

O && é operador do interpretador de comandos neste exemplo, não uma condição do código Java. Executa o segundo comando somente se o primeiro retornar sucesso. Não demonstra que o programa satisfaz seu contrato; apenas condiciona o lançamento ao sucesso da compilação. A IDE coordena etapas conforme projeto, configuração e recursos de compilação automática. Salvar, construir e executar continuam conceitos distintos.

## 5. O caso do artefato antigo

Considere uma pasta de laboratório com uma compilação bem-sucedida de Classificacao.java usando classificar(8,5). A seguir, altere o fonte para classificar(10,10), salvando sem compilar.

| Momento | Fonte | Artefato disponível | Saída ao executar esse artefato |
|---|---|---|---|
| Primeira construção | 8,5 | versão 1 | 13 BAIXA |
| Alteração salva | 10,10 | versão 1 | 13 BAIXA |
| Nova construção bem-sucedida | 10,10 | versão 2 | 20 ALTA |
| Alteração com erro sintático | chamada sem ponto e vírgula | versão 2, se preservada | 20 ALTA, se executada |

A última linha é condicional: ferramentas podem conservar, limpar ou modificar artefatos em tentativas de construção. Não presumir que um erro sempre deixa um .class antigo utilizável. O fato de java conseguir executar um arquivo de classe existente não prova que o fonte atual compilou.

No NetBeans, conferir painel Saída, projeto e classe principal selecionados. F6 normalmente executa o projeto; Shift+F6 executa o arquivo selecionado quando suportado. Limpar e construir em projeto padrão remove saídas de construção e recompila; não usar exclusão manual de fontes como tentativa de corrigir um artefato. Não confundir salvar .java com gerar .class.

## 6. Compatibilidade e evidência de laboratório

O ambiente acadêmico usa Java 8. Um compilador mais novo pode gerar classes destinadas a uma versão anterior quando suporta essa opção. Um arquivo de classe gerado normalmente para uma versão mais recente pode não ser aceito por uma JVM antiga. Também é preciso considerar bibliotecas e dependências; compatibilidade não se resume a uma extensão.

No laboratório editorial desta unidade foi usado OpenJDK 21.0.12.1 em ambiente Debian, não o Java 8 nem o NetBeans 8.2 da turma. Comandos efetivamente executados:

```sh
javac --release 8 Classificacao.java
java -cp . Classificacao
javap -verbose Classificacao.class
```

--release 8 é opção do compilador moderno utilizado; não é opção de javac do JDK 8. O compilador emitiu avisos de que source/target 8 são obsoletos. O arquivo gerado apresentou major version: 52, correspondente ao formato de classe Java 8. A execução no OpenJDK 21 produziu 13 BAIXA nas duas linhas do contrato. Isso demonstra compilação para o alvo Java 8 e execução em JVM 21, não teste em JVM 8.

Um programa de teste separado chamou classificar para os 529 pares de inteiros de -1 a 21, capturou a saída e comparou cada resultado com o contrato; todos passaram. As 441 entradas válidas e 88 inválidas desse conjunto foram contempladas. A alteração de 8,5 para 10,10 sem recompilar manteve saída antiga; recompilar mudou a saída para 20 ALTA. Retirar o ponto e vírgula da chamada produziu erro de compilação com código de saída 1 e diagnóstico "';' expected"; o artefato anterior permaneceu executável neste experimento específico. Não generalizar essa preservação para toda construção.

A execução foi de console em pasta temporária; nenhum arquivo do usuário, projeto NetBeans, instalação Garuda ou interface Swing foi testado. A parte escrita basta para estudar esta unidade.

## 7. Atividades de aplicação

Oito atividades autorais opcionais, com pistas e soluções. Não exigir terminal.

### B1. Quem faz o quê?
Associe NetBeans, javac, JVM e CPU às tarefas organizar projeto, traduzir fonte em classe, executar bytecode conforme modelo Java e executar instruções físicas.
Pista: IDE não é linguagem.
Solução: NetBeans organiza e coordena; javac compila; JVM oferece ambiente de execução Java; CPU executa instruções físicas. A JVM utiliza recursos do sistema, não é uma CPU física separada.

### B2. Nome e extensão
A classe pública Classificacao foi salva como Soma.java. Um colega propõe renomear o arquivo diretamente para Classificacao.class. Explique os dois problemas.
Pista: nome do fonte e formato são questões diferentes.
Solução: usar Classificacao.java para a classe pública do exemplo; compilar com javac. Renomear extensão não traduz texto em formato de classe.

### B3. Prever a saída
Substitua a chamada do main por classificar(10,21), supondo nova compilação válida. Qual saída? E para classificar(0,20)?
Pista: domínio antes da soma.
Solução: primeira REJEITADA, somente uma linha de resultado; segunda SOMA: 20 e CLASSE: ALTA, duas linhas. São casos independentes.

### B4. O artefato antigo
Uma classe foi compilada para (8,5). O fonte passa a (9,10), é salvo e o artefato antigo é lançado diretamente. Qual saída e qual teste distingue as versões?
Pista: ambas têm classe BAIXA, mas somas diferentes.
Solução: 13 BAIXA na versão antiga; nova compilação bem-sucedida deve mostrar 19 BAIXA. Conferir a soma, não somente a classificação, e a construção da versão pretendida.

### B5. Construção que falhou
O compilador informa erro sintático e retorna status de falha. Um .class anterior ainda existe. O lançamento desse arquivo prova que a correção do fonte funcionou?
Pista: artefato anterior não é evidência de nova construção.
Solução: não. Corrigir a causa da compilação, conferir sucesso de nova construção e testar a classe desejada. Não presumir que a IDE executará o arquivo antigo nem apagar fontes.

### B6. Localização
Em uma pasta de estudo sem pacote, explique a diferença entre javac Classificacao.java e java -cp . Classificacao. Por que não usar a extensão .class no segundo nome?
Pista: fonte de entrada do compilador versus nome de classe do lançador.
Solução: o primeiro produz artefato; o segundo procura a classe no classpath indicado e a lança pelo nome. O ponto é a raiz atual de classes. Em projeto com pacote, ajustar raiz e nome qualificado.

### B7. Compatibilidade
Um relatório informa javac 21, compilação com --release 8 e execução em Java 21. O aluno afirma que testou o programa no Java 8. Corrija a afirmação e indique a evidência faltante.
Pista: alvo de compilação não é versão da JVM executora.
Solução: compilou para alvo Java 8 e executou em JVM 21. Para afirmar teste real no Java 8, executar com uma JVM 8 identificada e registrar os resultados, considerando dependências. Não usar --release no javac 8.

### B8. Equivalência sem identidade física
O programa Portugol de A e a classe Java desta unidade produzem as mesmas linhas para (10,10). É suficiente para concluir que utilizam o mesmo bytecode, registradores, tempo e consumo de memória?
Pista: evidência observável tem escopo.
Solução: não. Demonstra coincidência da saída naquele caso sob o contrato. A equivalência de algoritmos exige justificativa mais ampla; a implementação física exige evidências próprias. A unidade C fornecerá uma máquina didática para estudar rastros sem alegar que são bytecodes reais.

## 8. Síntese e continuidade

O fonte é uma representação textual; a compilação produz artefatos; o lançamento seleciona uma classe e um ambiente; a execução produz comportamento observável. Rastrear esses vínculos permite distinguir alteração de código de alteração de comportamento.

Na unidade C, examinaremos instruções e registradores de uma máquina fictícia com semântica explícita. Ela não dependerá da sintaxe Java nem de bytecode real. Depois, D relacionará execução, ambiente e recursos.

## Registro editorial

Reconsultados capítulos de 301,302,402, unidade A e plano. Recuperação: linguagem, IDE, main, métodos, JDK/JVM, arquivos, construção. Complemento autoral: contrato Java, relação entre versões de fonte/artefato, classpath introdutório, evidência de compatibilidade. Oito exercícios próprios. Teste real de console com OpenJDK 21.0.12.1, alvo Java 8, 529 pares, artefato antigo e falha sintática; não testado em JVM 8, NetBeans, Garuda ou Portugol. Não reabertas apostilas originais. Sem IDs de runtime ou alterações de manifesto/banco transversal.
