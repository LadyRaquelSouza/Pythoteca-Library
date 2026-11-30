# Do algoritmo ao programa em execução — E. Localizar a falha na camada certa

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas203,204 (testes e limites), 301,302,303 (sintaxe, construção, lançamento e referências), 401,402 (localização de programas e arquivos); unidades B,C,D.
**Áreas:** Java, Lógica, Arquitetura e Sistemas Operacionais. Prática de console opcional.

## Problema condutor

O programa deveria apresentar SOMA: 20 e CLASSE: ALTA. Em uma tentativa, não compila; em outra, o lançador não encontra a classe; em outra, a execução falha; em outra, termina normalmente com BAIXA. Como distinguir esses problemas e escolher uma investigação que produza evidências, sem reinstalar ferramentas ou alterar o computador por tentativa e erro?

## Objetivos

- Distinguir falhas de compilação, lançamento/carregamento, execução e lógica.
- Relacionar sintomas a hipóteses verificáveis sobre fonte, artefato e ambiente.
- Interpretar diagnósticos reais sem confundir avisos com falhas.
- Construir testes discriminantes de fronteira e de versão.
- Registrar resultado esperado, observado e limites da investigação.
- Aplicar correções localizadas e repetir testes relevantes.

## 1. Diagnóstico é uma investigação

As aulas203 e204 apresentam testes com entradas diferentes e limites; 301 e302 orientam interpretar mensagens e conferir a construção; 303 distingue referências válidas de ausência de referência; 401 e402 recuperam localização de programas e arquivos. Aprofundaremos a relação entre essas competências.

Um sintoma é uma observação: “aparece BAIXA quando esperava ALTA”. Uma hipótese propõe uma causa: “a comparação exclui igualdade”. Uma evidência ajuda a distinguir hipóteses: a versão carregada contém soma > 20 e a falha ocorre somente para soma igual a 20.

Sequência recomendada:
1. Registrar comportamento esperado e observado, entrada e versão.
2. Identificar a fase que comprovadamente ocorreu ou falhou.
3. Formular hipóteses concorrentes e escolher um teste que as diferencie.
4. Corrigir a causa sustentada pelas evidências, com alteração mínima.
5. Repetir o teste que falhava e outros casos relevantes.

Não tratar hipótese como diagnóstico concluído. Um programa lento não prova problema de hardware; um erro Java não prova instalação defeituosa. A trilha Diagnóstico sem adivinhação aprofundará hardware e SO; Do projeto à entrega reproduzível aprofundará organização de artefatos e dependências.

## 2. Mapa de fases e evidências

| Fase ou camada | Sintoma possível | Evidência a procurar | Próxima verificação |
|---|---|---|---|
| Edição e salvamento | Alteração não aparece | Conteúdo e localização do fonte salvo | Conferir arquivo realmente editado |
| Compilação | Diagnóstico de sintaxe ou tipo | Mensagem, arquivo, linha, sucesso/falha do compilador | Conferir construção do fonte desejado |
| Seleção do artefato | Resultado da versão anterior | Artefato construído e classe carregada | Comparar versão e caminho |
| Lançamento/carregamento | Classe principal não encontrada | Nome da classe, classpath, configuração | Conferir raiz de classes e nome qualificado |
| Compatibilidade | Formato de classe não suportado | Versão da JVM e alvo de compilação | Comparar versões e dependências |
| Execução | Operação falha durante o programa | Exceção ou outro diagnóstico, entrada, contexto | Rastrear valores no ponto da falha |
| Lógica | Termina, mas saída contraria contrato | Resultado esperado versus observado | Testar caminhos e fronteiras |

As fases são categorias de investigação, não uma taxonomia exclusiva de toda falha. Uma JVM pode iniciar e depois falhar ao carregar a classe principal; carregamentos também podem ocorrer durante a execução. Nem todo erro de execução é uma exceção, nem toda execução com código de saída zero está correta. Uma falha lógica também pode provocar exceção. Classificar pelo que a evidência permite afirmar, não pelo texto isolado.

## 3. Laboratório: uma referência e uma falha de compilação

O laboratório editorial foi efetivamente realizado em Debian GNU/Linux 13, OpenJDK/javac 21.0.12.1, em pasta temporária. Usou uma classe simplificada que isola a fronteira do contrato de A/B para entradas fixas válidas; não é a implementação completa da validação de domínio.

Arquivo Classificacao.java (a forma abaixo foi compilada em uma única linha, preservando estes comandos):

```java
public class Classificacao {
    public static void main(String[] args) {
        int a = 10, b = 10;
        int soma = a + b;
        System.out.println("SOMA: " + soma);
        System.out.println("CLASSE: " +
            (soma >= 20 ? "ALTA" : "BAIXA"));
    }
}
```

A expressão condicional com ? e : seleciona ALTA quando a condição é verdadeira e BAIXA caso contrário. É apenas uma notação auxiliar deste laboratório; o estudante pode usar if/else de B, sem memorizar o operador condicional.

Comandos reais: javac --release 8 Classificacao.java e java -cp . Classificacao. Ambos retornaram status 0; a saída do programa foi SOMA: 20 e CLASSE: ALTA. O compilador também emitiu três avisos sobre a obsolescência das opções de alvo 8; avisos não impediram esta construção.

Em uma cópia, retirar o ponto e vírgula de int a=10,b=10; produziu status 1 na compilação. Trecho efetivamente observado (código testado em linha única):

```text
Classificacao.java:1: error: ';' expected
1 error
3 warnings
```

As linhas intermediárias com fonte e marcador de posição foram omitidas aqui. A mensagem informa onde o compilador detectou um problema; a causa pode estar próxima, inclusive antes do ponto indicado. Corrigir o terminador e reconstruir. Não anunciar que o fonte novo foi executado apenas porque existe um .class antigo. No Java 8, usar javac sem --release; esta opção pertence ao compilador moderno do laboratório.

## 4. Lançamento, classpath e compatibilidade

Com Classificacao.class existente na pasta de laboratório, o comando real java -cp . Ausente retornou status 1:

```text
Error: Could not find or load main class Ausente
Caused by: java.lang.ClassNotFoundException: Ausente
```

Nesse experimento, Ausente não era uma classe presente. O compilador não precisava ser reinstalado; a causa controlada era o nome fornecido ao lançador. Em outro cenário, uma classe existente poderia estar fora do classpath ou ter nome qualificado diferente. Conferir nome, pacote, raiz dos artefatos e configuração.

Caso hipotético separado: uma classe produzida para Java 21 (formato major 65) é carregada por JVM 8, que suporta até major 52. Espera-se incompatibilidade de formato, frequentemente diagnosticada como UnsupportedClassVersionError. Isso não foi reproduzido em JVM 8 neste laboratório. Não confundir compatibilidade com prova de execução no ambiente acadêmico. Verificar javac -version e java -version, plataforma do projeto e alvo de construção. Não trocar a instalação ou atualizar Java sem compreender as exigências do curso e do projeto.

No NetBeans 8.2, consultar propriedades de execução, classe principal e plataforma Java; observar painel Saída. F6 normalmente lança o projeto, Shift+F6 o arquivo quando suportado. Não apagar classes úteis apenas por haver mais de um main.

## 5. Falha durante a execução

Arquivo Divisao.java, exemplo separado, efetivamente compilado:

```java
public class Divisao {
    public static void main(String[] args) {
        int divisor = 0;
        System.out.println(20 / divisor);
    }
}
```

javac --release 8 Divisao.java retornou 0; java -cp . Divisao retornou 1. Diagnóstico real:

```text
Exception in thread "main" java.lang.ArithmeticException: / by zero
    at Divisao.main(Divisao.java:4)
```

A exceção indica divisão inteira por zero; a linha identifica o ponto da operação no exemplo. A compilação bem-sucedida não garante que todos os valores em execução sejam adequados. Uma correção coerente verifica divisor != 0 antes de dividir e define o comportamento de rejeição conforme o contrato. Não substituir zero por um valor arbitrário apenas para ocultar a falha. Não exige tratamento formal de exceções nesta unidade.

Outro caso hipotético, recuperado de 303: tentar acessar e.soma quando e é null pode provocar NullPointerException. Conferir de onde a referência deveria vir; não presumir que o objeto exista nem criar objeto fictício para mascarar a ausência.

## 6. Falha lógica e artefato anterior

No experimento real, a classe correta da seção 3 foi compilada e executada. Depois alteramos o fonte salvo, substituindo soma>=20 por soma>20. Lançamos diretamente o .class anterior e, em seguida, recompilamos e lançamos a nova versão.

| Tentativa real | Estado da construção | Status de execução | Resultado observado |
|---|---|---:|---|
| Referência >= | Compilada | 0 | 20 ALTA |
| Fonte alterado para >, sem compilar | Artefato anterior | 0 | 20 ALTA |
| Fonte > recompilado | Nova compilação | 0 | 20 BAIXA |

O segundo resultado correto não verifica o fonte alterado; o terceiro revela o defeito lógico mesmo com status 0. O status pertence ao processo observado, não à avaliação pedagógica do resultado.

Casos esperados (análise lógica, não novas execuções Java deste laboratório):

| Entradas | Contrato >=20 | Mutante >20 |
|---|---|---|
| 9,10 | 19 BAIXA | 19 BAIXA |
| 10,10 | 20 ALTA | 20 BAIXA |
| 10,11 | 21 ALTA | 21 ALTA |

Para corrigir, restaurar >=, construir a versão correta e testar os três casos e as entradas inválidas no programa completo de B. Não confundir a classe simplificada do laboratório com a validação completa de A/B. A hipótese de artefato antigo e a de erro lógico exigem evidências diferentes; conferir construção e contrato.

Ficha de investigação: ambiente/versões; fonte e classe selecionados; entrada; saída esperada; saída observada e status; mensagem relevante; hipótese; teste discriminante; correção proposta; resultado após correção (ou não executado). Uma captura pode ajudar, mas não substitui os dados da reprodução; retirar informações pessoais antes de compartilhar.

## 7. Atividades de aplicação

Nove atividades autorais opcionais. As soluções são previsões ou análises, salvo referência explícita aos resultados observados acima.

### E1. Aviso ou falha?
javac retorna 0 e apresenta aviso de alvo obsoleto. É correto afirmar que o programa não compilou?
Pista: observar diagnóstico e status juntos.
Solução: não neste caso; a construção concluiu com aviso. Ainda verificar artefato e execução; não interpretar sucesso como prova de contrato.

### E2. Localizar a primeira causa
Um fonte apresenta ';' expected junto à declaração seguinte. Onde investigar primeiro?
Pista: a detecção pode ocorrer após a omissão.
Solução: conferir terminador e estrutura da declaração anterior e contexto próximo, corrigir e recompilar. Não reinstalar IDE por esse diagnóstico.

### E3. Classe principal
O artefato Classificacao.class existe na pasta atual, sem pacote. java -cp . Ausente falha. Proponha correção e evidência.
Pista: nome selecionado.
Solução: java -cp . Classificacao; conferir saída e status. O experimento mostra nome inexistente, não falta geral de Java.

### E4. Versão incompatível
Uma JVM 8 rejeita classe de formato 65. Que informações registrar e por que trocar extensão não resolve?
Pista: formato binário e versão são distintos do nome.
Solução: registrar versões de compilador/JVM, alvo e dependências. Recompilar com alvo compatível ou usar ambiente adequado conforme projeto. Renomear extensão não transforma o formato. Caso hipotético, não teste real em JVM 8.

### E5. Divisão inválida
Divisao compila, mas falha na execução da seção 5. Qual valor causa a falha e qual teste de controle utilizar?
Pista: divisor.
Solução: zero; comparar divisor=2, resultado 10, com divisor=0, rejeição definida pela solução corrigida. Não anunciar rejeição prevista como resultado observado sem executar a correção.

### E6. Fronteira e status
Um programa retorna status 0 e mostra 20 BAIXA para (10,10). O que isso demonstra?
Pista: comparar ao contrato.
Solução: término normal não prova correção; viola classificação esperada. Verificar se executou a versão pretendida e se a comparação inclui igualdade. Testar 19,20,21.

### E7. Hipóteses concorrentes
O estudante acredita ter salvado classificar(10,10), mas vê 13 BAIXA. Diferencie fonte não salvo, artefato antigo e classe principal errada com verificações não destrutivas.
Pista: fonte, construção, seleção.
Solução: conferir conteúdo/caminho do fonte salvo; observar construção bem-sucedida do projeto correto; conferir classe principal e artefato carregado. Usar saída discriminante. Uma única observação não identifica qual hipótese é verdadeira.

### E8. Rastro da máquina fictícia
Na unidade C, o desvio em 108 aponta a posição 999. Com (8,5), a saída parcial já contém 13,BAIXA antes de erro. O contrato está satisfeito?
Pista: também exige encerramento correto.
Solução: não; a busca seguinte falha. Corrigir destino para 110 e rastrear até PARAR, testar caminho alto e baixo. Não chamar esse diagnóstico de exceção Java ou falha de CPU real.

### E9. Relatório de regressão
Uma alteração corrige a comparação > para >=. Elabore uma ficha de teste de regressão para soma 20 e um caso de cada lado. Diferencie expectativa de observação.
Pista: conservar as entradas e a versão.
Solução: pares (9,10),(10,10),(10,11); esperar respectivamente 19 BAIXA,20 ALTA,21 ALTA. Registrar ambiente e versão construída, saídas/status observados somente se executados; caso contrário não executado. No programa completo, repetir também (-1,10) e (10,21), esperando REJEITADA.

## 8. Síntese e continuidade

Localizar a fase do problema diminui o espaço de hipóteses; um teste discriminante e uma evidência reproduzível permitem verificar a causa. Não confundir compilação, lançamento, término normal e atendimento ao contrato.

Na unidade F, integraremos contrato, código, artefatos, rastreamento de instruções, ambiente e diagnóstico em um projeto com novos limites. O projeto poderá ser resolvido por escrito.

## Registro editorial

Reconsultados capítulos de 203,204,301,302,303,401,402, plano e trechos de B e D. Recuperação: sintaxe, testes, fronteiras, classe principal, arquivos e referências. Complemento autoral: mapa de fases, laboratório de falhas controladas, ficha de investigação e regressão. Nove exercícios próprios. Experimentos reais de compilação, lançamento, artefato antigo, comparação incorreta e divisão inteira por zero no Debian 13/OpenJDK 21.0.12.1 com alvo 8; incompatibilidade JVM 8 e referência nula são exemplos hipotéticos. Não executadas as correções sugeridas nem testes no NetBeans, Garuda, Windows, JVM 8 ou Portugol. Não reabertas apostilas originais. Sem IDs de runtime ou alteração de manifesto/banco transversal.
