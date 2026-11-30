# Do algoritmo ao programa em execução — F. Projeto integrador: rastrear uma execução

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** unidades A–E; nenhuma aula-base adicional.
**Áreas:** Lógica de Programação, Java, Arquitetura de Computadores e Sistemas Operacionais. Projeto opcional, realizável por escrito; execução externa não é condição para concluir.

## Problema condutor

Uma equipe fictícia precisa adaptar o classificador da trilha para outro domínio numérico, apresentar duas implementações equivalentes e explicar como os resultados são produzidos. Um colega relata que a versão nova apresenta resultados antigos. O produto final será um relatório técnico de execução, com contrato, fontes, rastros, mapa de responsabilidades e evidências de diagnóstico. Não é necessário construir interface Swing, instalar ferramentas ou conhecer assembly real.

## 1. Novo contrato e casos de referência

Receber dois inteiros já interpretados, a e b. Cada valor deve estar entre 0 e 15 inclusive. Entradas válidas produzem duas linhas: SOMA: número e CLASSE: ALTA quando soma >= 15, BAIXA caso contrário. Entrada fora do domínio produz somente REJEITADA. Ambos os caminhos devem encerrar normalmente. Perguntas de entrada e mensagens do ambiente não pertencem ao núcleo comparado. Texto incompatível com inteiro está fora do contrato. Os novos limites são escolhas autorais, não exigências acadêmicas.

Casos obrigatórios para o relatório: (7,7), (7,8), (8,8), (0,0), (15,15), (-1,8), (7,16). Acrescente casos que cubram as fronteiras de cada entrada individualmente. Não reutilize automaticamente os limites 20 da trilha anterior.

## 2. Entrega 1 — especificar e rastrear

Escreva pseudocódigo completo com validação anterior ao cálculo. Escolha uma estratégia diferente da seleção composta original de B: atribuir uma classificação padrão e alterá-la somente se necessário. Explique por que a estratégia produz exatamente uma classificação válida. Demonstre o rastro para (7,7), (7,8) e (7,16), anotando valores, condição de domínio, condição de classificação, saída e encerramento. Marque valor não estabelecido com ?, não com zero.

Compare com um algoritmo que calcula a soma antes de validar, mas somente apresenta resultados se as entradas forem válidas. No domínio dos pequenos inteiros representáveis em que a soma não transborda, os dois podem ter mesma saída, mas não o mesmo estado intermediário; explique por que não é a implementação de referência solicitada. Não generalizar equivalência de operações aritméticas para entradas arbitrárias, efeitos colaterais ou tipos com outras regras.

## 3. Entrega 2 — representar em Portugol e Java

Escreva um programa completo em Portugol Studio com leia para os inteiros e um programa Java 8 de console com método classificar(int a,int b) e chamada fixa no main. Identifique explicitamente a diferença de entrada: no Portugol o par é digitado; no Java é fornecido na chamada. A equivalência é do núcleo para o mesmo par, não da interface completa. Para testar outro par Java, alterar a chamada e reconstruir ou usar um programa de teste separado. Não exigir conversão textual, GUI, tratamento de exceções nem laços no programa do estudante.

Registre os nomes dos arquivos, o que é fonte e o que é artefato, a função de javac e java e o nome da classe a lançar. Caso execute, documente versões, comandos e resultado real. Caso não execute, descreva os passos e marque observado como não executado.

## 4. Entrega 3 — máquina e ambiente

Adapte exatamente as convenções da unidade C. Receba somente entradas já validadas. Inicialize memória[20]=a, memória[21]=b, memória[22] indefinida; PC=100; IR, R1–R3 e C indefinidos; saída vazia. Mantenha endereços de instruções, destino de desvios e regra de parada. Altere o limite da comparação. Rastreie integralmente (7,7) e (7,8) e explique por que (7,16) não entra nessa etapa. Apresente PC buscado e seguinte, registradores, C, memória[22] e saída. Conte buscas de instrução, leituras adicionais de dados e escritas; não convertê-las em ciclos físicos.

Construa mapa de responsabilidades de fonte, compilador, artefato, lançador/JVM, sistema operacional, CPU e memória. Explique o que permanece após duas execuções independentes do mesmo artefato, distinguindo estado local, arquivo de classe e histórico do terminal. Para entradas diferentes sem alterar artefato, suponha uma interface de entrada já implementada ou um programa de testes que chama o método; a classe com chamada fixa não lê entrada interativa.

Recupere também referências: em um fragmento Java separado, suponha classe Registro com campo int soma e construtor Registro(int soma) que inicializa esse campo. Dentro de um método, execute Registro x = new Registro(14); Registro y = x; y.soma = 15; y = new Registro(30);. Informe os valores finais acessíveis por x e y, identidade dos objetos e por que os números não indicam endereços físicos.

## 5. Entrega 4 — diagnóstico e testes

Cenários independentes e hipotéticos:
1. A declaração int soma = a + b está sem ponto e vírgula.
2. ProjetoSoma.class existe em pasta sem pacote, mas foi solicitado java -cp . OutraClasse, inexistente.
3. Classe de formato 65 é lançada em JVM 8.
4. Um fragmento adicional tenta dividir 15 por uma variável inteira de valor zero.
5. O código correto foi modificado de >=15 para >15, recompilado e executado com (7,8).
6. Depois de compilar a chamada classificar(7,7), o estudante salva classificar(7,8) sem reconstruir e lança diretamente o artefato antigo.
7. Na máquina fictícia, DESVIAR_SE aponta para 107 em vez de 109.

Para cada cenário, identifique a fase, evidência necessária, teste discriminante e correção proposta. Não invente mensagens observadas. Diferencie término normal de correção e resultado esperado de observado. A partir da ficha de E, prepare um teste de regressão que cubra soma abaixo, igual e acima de 15, e rejeição de entradas inválidas em ambos os operandos. Compare o comportamento do programa correto e da versão defeituosa do cenário 5.

## 6. Solução de referência

### Entrega 1

Pseudocódigo: receber a,b; se algum estiver fora de 0–15, mostrar REJEITADA e encerrar; senão, soma recebe a+b; classe recebe BAIXA; se soma >=15, classe recebe ALTA; mostrar SOMA e CLASSE; encerrar.

| Par | Domínio | soma após cálculo | classe padrão | Comparação | classe final | Saída |
|---|---|---:|---|---|---|---|
| 7,7 | válido | 14 | BAIXA | F | BAIXA | 14 BAIXA |
| 7,8 | válido | 15 | BAIXA | V | ALTA | 15 ALTA |
| 7,16 | inválido | ? | ? | não avaliada | ? | REJEITADA |

A seleção simples altera o padrão somente se necessário; a apresentação ocorre uma única vez após a decisão. O outro algoritmo pode obter uma soma intermediária em caso inválido, sem apresentá-la. A saída coincidente sob hipóteses restritas não estabelece identidade de estado nem cumprimento da estratégia solicitada.

| Entrada | Resultado esperado |
|---|---|
| 7,7 | 14 BAIXA |
| 7,8 | 15 ALTA |
| 8,8 | 16 ALTA |
| 0,0 | 0 BAIXA |
| 15,15 | 30 ALTA |
| -1,8 | REJEITADA |
| 7,16 | REJEITADA |

Cada resultado válido representa duas linhas com rótulos SOMA e CLASSE. Testes adicionais independentes, com resultados esperados: (-1,8) REJEITADA; (0,8) 8 BAIXA; (15,8) 23 ALTA; (16,8) REJEITADA; (8,-1) REJEITADA; (8,0) 8 BAIXA; (8,15) 23 ALTA; (8,16) REJEITADA. Eles isolam fronteiras de cada operando mantendo o outro fixo e válido.

### Entrega 2

Programa completo em Portugol, leitura inteira bem-sucedida pressuposta:

```portugol
programa
{
    funcao inicio()
    {
        inteiro a, b, soma
        cadeia classe
        escreva("Primeiro inteiro: ")
        leia(a)
        escreva("Segundo inteiro: ")
        leia(b)
        se (a < 0 ou a > 15 ou b < 0 ou b > 15)
        {
            escreva("REJEITADA\n")
        }
        senao
        {
            soma = a + b
            classe = "BAIXA"
            se (soma >= 15)
            {
                classe = "ALTA"
            }
            escreva("SOMA: ", soma, "\n")
            escreva("CLASSE: ", classe, "\n")
        }
    }
}
```

Arquivo ProjetoSoma.java, sem pacote:

```java
public class ProjetoSoma {
    public static void main(String[] args) {
        classificar(7, 8);
    }
    static void classificar(int a, int b) {
        if (a < 0 || a > 15 || b < 0 || b > 15) {
            System.out.println("REJEITADA");
        } else {
            int soma = a + b;
            String classe = "BAIXA";
            if (soma >= 15) {
                classe = "ALTA";
            }
            System.out.println("SOMA: " + soma);
            System.out.println("CLASSE: " + classe);
        }
    }
}
```

A lógica de rejeição e classificação coincide sob o contrato. O arquivo .java é fonte; javac ProjetoSoma.java gera ProjetoSoma.class neste exemplo simples. java -cp . ProjetoSoma lança a classe por nome na pasta atual. Esses comandos são apropriados em terminal com JDK 8 disponível. Não usar --release no javac 8.

Verificação editorial efetivamente realizada em Debian GNU/Linux 13, OpenJDK 21.0.12.1: javac --release 8 ProjetoSoma.java Teste.java, java -cp . ProjetoSoma, java -cp . Teste e javap -verbose ProjetoSoma.class. O arquivo Teste.java foi um verificador separado, não exigido do estudante; chamou classificar para todos os pares de -1 a 16, capturou as linhas de saída e comparou ao contrato. Observado:

```text
SOMA: 15
CLASSE: ALTA
PASS: 324
major version: 52
```

324 casos Java passaram, incluindo 256 válidos e 68 inválidos no conjunto testado. Houve três avisos de opções obsoletas de alvo 8. A execução ocorreu na JVM 21, não na JVM 8. Portugol não foi executado; equivalência do fonte Portugol é justificada pela leitura e lógica, não por teste de interpretador. O teste não comprova comportamento de entrada textual nem compatibilidade com todos os ambientes.

### Entrega 3

```text
100 LER R1,[20]
101 LER R2,[21]
102 SOMAR R3,R1,R2
103 ESCREVER [22],R3
104 MOSTRAR R3
105 COMPARAR_GE R3,15
106 DESVIAR_SE 109
107 MOSTRAR_TEXTO "BAIXA"
108 DESVIAR 110
109 MOSTRAR_TEXTO "ALTA"
110 PARAR
```

Estado após cada instrução para (7,7):

| PC buscado | Próximo PC | R1 | R2 | R3 | C | [22] | Saída |
|---|---|---|---|---|---|---|---|
| 100 | 101 | 7 | ? | ? | ? | ? | vazia |
| 101 | 102 | 7 | 7 | ? | ? | ? | vazia |
| 102 | 103 | 7 | 7 | 14 | ? | ? | vazia |
| 103 | 104 | 7 | 7 | 14 | ? | 14 | vazia |
| 104 | 105 | 7 | 7 | 14 | ? | 14 | 14 |
| 105 | 106 | 7 | 7 | 14 | F | 14 | 14 |
| 106 | 107 | 7 | 7 | 14 | F | 14 | 14 |
| 107 | 108 | 7 | 7 | 14 | F | 14 | 14,BAIXA |
| 108 | 110 | 7 | 7 | 14 | F | 14 | 14,BAIXA |
| 110 | 111 parado | 7 | 7 | 14 | F | 14 | 14,BAIXA |

Para (7,8):

| PC buscado | Próximo PC | R1 | R2 | R3 | C | [22] | Saída |
|---|---|---|---|---|---|---|---|
| 100 | 101 | 7 | ? | ? | ? | ? | vazia |
| 101 | 102 | 7 | 8 | ? | ? | ? | vazia |
| 102 | 103 | 7 | 8 | 15 | ? | ? | vazia |
| 103 | 104 | 7 | 8 | 15 | ? | 15 | vazia |
| 104 | 105 | 7 | 8 | 15 | ? | 15 | 15 |
| 105 | 106 | 7 | 8 | 15 | V | 15 | 15 |
| 106 | 109 | 7 | 8 | 15 | V | 15 | 15 |
| 109 | 110 | 7 | 8 | 15 | V | 15 | 15,ALTA |
| 110 | 111 parado | 7 | 8 | 15 | V | 15 | 15,ALTA |

IR em cada linha contém a instrução buscada naquela posição. O caso inválido é rejeitado antes da máquina. As saídas da máquina são valores normalizados, não linhas textuais literalmente iguais. BAIXA executa dez buscas; ALTA, nove. Cada caminho realiza duas leituras de dados e uma escrita. Não há modelo de tempo ou tráfego físico. A escrita em [22] não grava arquivo.

Mapa: fonte descreve código; compilador gera artefato; lançador seleciona classe e JVM; JVM carrega e executa código Java com apoio do SO; SO administra recursos; CPU executa instruções físicas; memória mantém informações em uso. Não existe correspondência obrigatória de uma linha para uma instrução. Um artefato pode originar duas execuções; parâmetros e objetos do exemplo não são recuperados automaticamente entre elas. Fonte e artefato salvos permanecem, salvo alteração externa. Histórico de terminal pode permanecer, mas não é estado da aplicação.

Referências: após copiar x para y, ambos apontam ao primeiro objeto; y.soma=15 altera o objeto compartilhado; depois y passa a outro objeto de soma 30. Ao final x.soma=15, y.soma=30 e são objetos distintos. Os valores 15 e 30 pertencem aos campos, não representam endereços. Esse fragmento não faz parte dos programas de classificação.

### Entrega 4

| Cenário | Fase a investigar | Evidência/teste | Correção proposta |
|---|---|---|---|
| 1 | Compilação | Conferir mensagem, linha e terminador | Inserir ponto e vírgula, reconstruir |
| 2 | Lançamento/carregamento | Conferir nome e classpath | java -cp . ProjetoSoma |
| 3 | Compatibilidade | Versões da JVM, formato e alvo | Construir para alvo compatível ou usar ambiente apropriado |
| 4 | Execução | Rastrear divisor e diagnóstico | Validar divisor e definir rejeição |
| 5 | Lógica | (7,8) distingue >= e > | Restaurar >=15, reconstruir e testar |
| 6 | Artefato | Conferir fonte salvo e construção; saída 14 BAIXA denuncia versão antiga neste cenário controlado | Construir a versão nova e conferir 15 ALTA |
| 7 | Fluxo na máquina didática | (7,8) segue para 107 e mostra 15 BAIXA | Restaurar destino 109 e testar ambos os caminhos |

Os sete cenários do enunciado são hipóteses controladas para estudo, não relatos de novas falhas executadas em Java neste projeto. O destino incorreto do cenário 7 foi conferido no simulador didático, não em hardware real. O cenário 3 não afirma que uma JVM 8 foi testada. O cenário 4 não pertence à implementação de soma; serve para discriminar fase de falha.

Ficha de regressão: identificar versão corrigida, ambiente e classe executada; pares (7,7),(7,8),(8,8),(-1,8),(7,16),(16,8),(7,-1). Esperar 14 BAIXA,15 ALTA,16 ALTA e quatro rejeições. Na mutação >15, somente o caso de soma 15 muda entre esses casos; todos os inválidos continuam rejeitados. Registrar status e saídas reais somente se executados. Após correção de destino na máquina, verificar também parada em 110 com PC seguinte 111, não apenas saída parcial.

## 7. Rubrica de autoavaliação

| Competência | Evidência mínima | Retomar |
|---|---|---|
| Contrato e algoritmo | Domínio e classificação corretos; rejeição sem saída válida; rastros coerentes | A |
| Representações e construção | Dois fontes coerentes, entradas comparáveis, distinção .java/.class e lançamento | B |
| Controle de fluxo | Dois caminhos, C/PC/IR coerentes, memória e parada corretas | C |
| Ambiente e estado | Recursos, execuções, referências e persistência distinguidos | D |
| Diagnóstico | Hipóteses, evidências e correções localizadas | E |
| Verificação | Fronteiras e regressão; esperado separado de observado; limites declarados | A–E |

Marcar demonstrado, revisar ou ainda não realizado. Não exige nota, execução externa ou conclusão obrigatória de todas as atividades. Retomar apenas o aspecto necessário. Outras soluções são aceitas quando preservam contrato, semântica e justificativas.

## 8. Síntese e continuidade

A trilha conecta a especificação de um problema ao comportamento observável e às camadas que participam de sua execução. Um algoritmo correto não garante automaticamente construção, lançamento ou execução bem-sucedidos; uma execução bem-sucedida não garante lógica correta. Rastrear cada camada permite investigar falhas com precisão.

Esses fundamentos serão reutilizados em Da decisão ao evento, Diagnóstico sem adivinhação, Do projeto à entrega reproduzível e Do arquivo ao dado persistente, sem reensinar toda a trilha. Próxima etapa editorial: auditoria integral das seis unidades.

## Registro editorial

Reconsultados plano, objetivos e trechos relevantes de A–E, incluindo semântica completa da máquina de C. Projeto autoral em quatro entregas, oito capítulos e seis critérios de autoavaliação. Java efetivamente compilado para alvo 8 e executado em OpenJDK 21.0.12.1 no Debian 13; 324 casos passaram. Simulador independente em JavaScript verificou 256 pares válidos e os dois caminhos. Não executado Portugol, JVM 8, NetBeans ou Garuda; não reabertas apostilas originais. Cenários de diagnóstico são hipotéticos. Sem IDs de runtime, alteração de manifesto ou banco transversal.
