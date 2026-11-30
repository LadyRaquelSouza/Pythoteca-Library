# Do algoritmo ao programa em execução — D. O programa em seu ambiente

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aulas101,103 (componentes e memória), 301,302,303 (Java, ambiente, objetos e escopo), 401,402 (sistema operacional, janelas e arquivos); unidades B e C.
**Áreas:** Sistemas Operacionais, Arquitetura, Java e Lógica. Prática externa opcional.

## Problema condutor

Uma aplicação Java é iniciada duas vezes a partir da mesma classe compilada. Uma execução calcula 13, outra calcula 20. Em seguida ambas terminam. Onde estavam os valores? O arquivo de classe foi alterado? Por que uma janela, um processo, uma variável e um arquivo não são a mesma coisa?

## Objetivos

- Distinguir programa armazenado, lançamento e estado de execução.
- Identificar responsabilidades do sistema operacional, JVM e hardware.
- Rastrear chamadas e execuções independentes.
- Diferenciar cópia de valor primitivo, cópia de referência e alteração do objeto.
- Distinguir escopo, duração lógica e localização física.
- Reconhecer saídas transitórias e dados persistidos, formulando observações verificáveis.

## 1. Programa armazenado e programa em execução

A aula101 relaciona hardware, software, dados e usuários; a aula103 distingue RAM e armazenamento; a aula401 apresenta o sistema operacional como fornecedor de serviços e administrador de recursos. A aula302 distingue construção e execução.

| Elemento | Exemplo | Papel |
|---|---|---|
| Fonte | Classificacao.java | Descrição textual editável |
| Artefato | Classificacao.class | Classe compilada que pode ser carregada |
| Lançamento | java -cp . Classificacao | Solicitação de execução |
| Processo | Instância de execução administrada pelo SO | Contexto de recursos e execução |
| JVM | Ambiente Java iniciado pelo lançador no caso simples | Carregamento e execução de classes |
| Estado lógico | a=8,b=5,soma=13 | Informações relevantes de uma execução |
| Saída | SOMA: 13 | Informação apresentada pelo programa |

Processo é uma abstração introdutória para uma execução e seu contexto de recursos. No caso comum de dois lançamentos independentes de java pelo terminal, existem dois processos distintos, cada um com sua JVM. Não é uma regra universal de uma JVM por aplicação, de um processo por janela ou de um processo por arquivo de classe. Uma aplicação pode envolver vários processos; um processo pode executar vários componentes. O aprofundamento sobre threads, escalonamento e proteção de memória fica para Sistemas Operacionais.

## 2. Os recursos cooperam

O sistema operacional oferece mecanismos para iniciar programas, administrar memória e CPU, acessar arquivos e dispositivos e encaminhar entrada e saída. A JVM utiliza esses mecanismos para executar a aplicação Java. A CPU física executa instruções nativas; a máquina fictícia da unidade C é apenas um modelo de raciocínio.

A execução pode depender de bibliotecas, permissões, diretório de trabalho e configuração de lançamento. O arquivo .class sozinho não descreve todo esse ambiente.

Um computador com várias janelas abertas pode alternar entre programas. Minimizar uma janela não significa necessariamente encerrar sua execução. Fechar uma janela pode encerrar a aplicação, ocultar interface ou deixar outros componentes em funcionamento, conforme o programa. Não inferir quantidade de processos pela quantidade de janelas.

A CPU não precisa realizar diretamente toda operação de E/S. Não supor que uma chamada println manipule pixels ou que cada variável passe obrigatoriamente por todos os níveis da hierarquia de memória na mesma sequência.

## 3. Chamadas e execuções independentes

Recupere o método classificar(int a,int b) de B. Se main chamar classificar(8,5) e depois classificar(10,10), as chamadas têm parâmetros e variáveis locais próprios. O programa produz, nessa ordem:

```text
SOMA: 13
CLASSE: BAIXA
SOMA: 20
CLASSE: ALTA
```

O segundo cálculo não precisa alterar o código-fonte nem a primeira saída. Cada chamada estabelece novos valores locais. O escopo de soma limita seu uso ao bloco onde foi declarada; o nome não pode ser utilizado livremente em outro método.

Em dois lançamentos independentes, o mesmo artefato pode produzir estados de execução separados. Para estudar entradas diferentes sem modificar o artefato, suponha que a aplicação receba os inteiros por uma interface apropriada já implementada. Não afirmar que a classe de B, com chamada fixa, lê argumentos do terminal: ela não lê. Dois lançamentos da classe original sem alteração da chamada produzem o mesmo resultado 13 BAIXA.

Execuções podem compartilhar arquivos ou outros recursos deliberadamente. Independência de variáveis locais não garante independência de todos os efeitos externos. O exemplo não implementa comunicação entre processos.

## 4. Valores e referências

A aula303 ensina que atribuir uma referência não duplica o objeto e que parâmetros Java recebem valores, inclusive valores de referência. Vamos rastrear um exemplo separado da classificação, para isolar esse comportamento.

Arquivo Estado.java, programa completo:

```java
public class Estado {
    int soma;
    Estado(int soma) { this.soma = soma; }
    static void alterar(int n, Estado e) {
        n = 99;
        e.soma = 20;
        e = new Estado(40);
    }
    public static void main(String[] args) {
        int n = 13;
        Estado x = new Estado(n);
        Estado y = x;
        alterar(n, y);
        System.out.println(n + "," + x.soma + "," + y.soma);
        y = new Estado(7);
        System.out.println(x.soma + "," + y.soma);
    }
}
```

| Momento | n do main | x aponta para | y aponta para | Conteúdo |
|---|---:|---|---|---|
| Após new Estado(n) | 13 | O1 | ainda não atribuído | O1.soma=13 |
| Após y=x | 13 | O1 | O1 | O1.soma=13 |
| Dentro de alterar, após n=99 | 13 | O1 | O1 | parâmetro n=99 |
| Após e.soma=20 | 13 | O1 | O1 | O1.soma=20 |
| Após e=new Estado(40) | 13 | O1 | O1 | e aponta para O2, O2.soma=40 |
| Após retorno e y=new Estado(7) | 13 | O1 | O3 | O1.soma=20; O3.soma=7 |

O1, O2 e O3 são etiquetas didáticas de identidade, não endereços de memória. Copiar uma referência permite observar o mesmo objeto por dois nomes; reatribuir uma variável de referência não reatribui as outras. O parâmetro n é distinto do n do main. O parâmetro e recebe uma cópia do valor da referência; alterar o objeto através de e afeta o objeto compartilhado, mas reatribuir e não altera y.

Saída esperada:

```text
13,20,20
20,7
```

## 5. Escopo, duração e memória

Escopo descreve onde um nome pode ser usado no código. Duração descreve por quanto tempo uma entidade participa do estado de execução. Não são sinônimos. O parâmetro e tem escopo no corpo de alterar, nunca no main; sua participação naquela chamada termina com o retorno; o objeto O1 continua acessível por x e y até a reatribuição de y, e depois por x. O2 não permanece acessível através das referências deste exemplo após o retorno. Não inferir o instante de liberação física de memória ou afirmar que um objeto é destruído ao fechar uma chave.

Uma variável Java do tipo int tem semântica de inteiro de 32 bits. Isso não permite calcular todo o consumo de RAM do processo somando quatro bytes por variável: representação, referências, metadados, bibliotecas e otimizações influenciam os recursos efetivos. Não mapear obrigatoriamente variáveis a registradores, posições fixas de RAM ou regiões específicas da JVM.

A aula103 distingue memória virtual, RAM e armazenamento. Nesta unidade basta saber que o SO e o ambiente de execução administram recursos; a representação lógica não especifica a localização física.

## 6. O que permanece após terminar?

| Informação | Após encerramento normal deste exemplo |
|---|---|
| Fonte salvo | Continua no arquivo, salvo alteração externa |
| Artefato compilado | Continua no arquivo, salvo alteração externa |
| Parâmetros e variáveis locais | Não permanecem como estado acessível da execução encerrada |
| Objetos do exemplo | Não são automaticamente recuperados pela próxima execução |
| Texto do terminal | Pode permanecer visível no histórico do terminal |
| Arquivo de resultados | Não é criado pelo exemplo |

Saída visível não é necessariamente persistência. O terminal ou a IDE pode conservar histórico; isso não implica que a aplicação tenha salvo seu estado. Se o estudante quiser conservar resultados, precisa de um mecanismo explícito de gravação, a aprofundar em Do arquivo ao dado persistente.

Laboratório editorial real: em pasta temporária no Debian GNU/Linux 13, OpenJDK 21.0.12.1, compilamos o Estado.java acima com javac --release 8 Estado.java e executamos java -cp . Estado duas vezes. Ambas produziram exatamente as duas linhas previstas. O compilador apresentou três avisos sobre opções obsoletas do alvo 8. Ao listar a pasta antes de removê-la, havia apenas Estado.java e Estado.class; nenhum arquivo de resultados apareceu. Não medimos RAM, não observamos internamente processos ou endereços e não testamos em JVM 8. O resultado não prova ausência de qualquer escrita do ambiente fora da pasta.

Observação opcional: durante a execução de uma aplicação própria que permaneça aberta, observar o monitor de sistema disponível no ambiente (por exemplo, Monitor do Sistema no KDE ou Gerenciador de Tarefas no Windows). Identificar o aplicativo ou processo, se visível; registrar observação, não encerrar processos nem alterar configurações. O exemplo Estado termina rapidamente e pode não ser capturado. Não exigir uma medição nem inferir ausência de processo por não encontrá-lo na lista.

## 7. Atividades de aplicação

Nove atividades autorais opcionais, resolvíveis por escrito.

### D1. Artefato e execução
Duas chamadas independentes ao lançador executam a classe B sem alterações. Quantos arquivos .class precisam existir? As saídas podem ser previstas?
Pista: separar artefato de lançamento.
Solução: basta um Classificacao.class acessível aos dois lançamentos, no exemplo simples. Cada execução produz 13 BAIXA, pois a chamada é fixa; estados de execução são distintos.

### D2. Chamadas no mesmo programa
Acrescente classificar(10,21) depois de classificar(8,5) no main de B. Após construção válida, qual saída?
Pista: cada chamada valida seus parâmetros.
Solução: SOMA: 13, CLASSE: BAIXA, REJEITADA, em três linhas. A rejeição da segunda não apaga a saída da primeira.

### D3. Cópia de inteiro
Em um fragmento dentro de main, int a=8; int b=a; a=5; Quais valores finais?
Pista: atribuição de int copia valor.
Solução: a=5,b=8. Não há ligação automática entre os dois nomes.

### D4. Referências compartilhadas
No exemplo Estado, após Estado y=x, acrescente y.soma=17 e examine antes de chamar alterar. Quais valores x.soma e y.soma?
Pista: as duas referências acessam O1.
Solução: ambos 17. O inteiro n permanece 13, pois o campo recebeu uma cópia inicial do valor.

### D5. Parâmetro versus argumento
No método alterar, remova e.soma=20 mas mantenha n=99 e e=new Estado(40). Preveja as duas linhas de saída do programa.
Pista: reatribuir parâmetros não reatribui variáveis do chamador.
Solução: 13,13,13 e 13,7.

### D6. Escopo e duração
Por que o main não pode acessar diretamente o parâmetro e de alterar após o retorno? O objeto O1 deixa de existir nesse instante?
Pista: nome local não é identidade do objeto.
Solução: e está fora de escopo do main; O1 permanece acessível por x e y naquele instante. Não se determina o momento de liberação física pelo fim do método.

### D7. Janela versus processo
Um estudante minimiza uma janela Java e conclui que liberou toda a memória da aplicação. Explique por que a conclusão é insuficiente.
Pista: aula401 distingue minimizar e encerrar.
Solução: minimizar altera apresentação, não garante término nem liberação de recursos. Observar o estado do aplicativo/processo e o uso de recursos, sem inferir pelo ícone.

### D8. Saída versus persistência
Após executar Estado, o terminal ainda mostra 20,7. O estudante conclui que a próxima execução iniciará com soma=20. O que falta verificar?
Pista: histórico de saída não é estado da aplicação.
Solução: seria necessário um mecanismo explícito que conservasse e recuperasse o valor. O programa mostrado inicia n=13 e cria novos objetos em cada execução; não carrega estado anterior.

### D9. Transferência: diagnóstico sem adivinhação
Uma classe Java roda no terminal, mas um projeto NetBeans aparentemente executa outra versão. Proponha três verificações não destrutivas em camadas distintas.
Pista: fonte, artefato e lançamento.
Solução de referência: conferir fonte salvo e classe pretendida; verificar sucesso e saída da construção; conferir classe principal, plataforma Java e caminho dos artefatos na configuração de execução. Usar um caso discriminante, como soma 13 versus 20, para comparar. Não reinstalar IDE ou apagar arquivos por hipótese.

## 8. Síntese e continuidade

A execução de um programa envolve artefato, ambiente, recursos e estado. A semântica de valores e referências permite raciocinar sobre comportamento sem adivinhar endereços físicos. Saída, estado de execução e persistência são coisas distintas.

Na unidade E, transformaremos essas distinções em um método de diagnóstico, separando falhas de compilação, lançamento, execução e lógica.

## Registro editorial

Reconsultados capítulos relevantes de 101,103,301,302,303,401,402, plano e trechos das unidades B e C. Recuperação: memória, armazenamento, janelas, arquivos, métodos e referências. Complemento autoral: mapa de responsabilidades, processos em nível introdutório, rastros de chamadas e objetos, fronteiras da persistência e observação segura. Nove exercícios próprios. Estado.java efetivamente compilado para alvo Java 8 e executado duas vezes em JVM 21.0.12.1; não testado em NetBeans, Garuda, Windows ou JVM 8. Não executado Portugol. Não reabertas apostilas originais. Sem IDs de runtime, alterações no manifesto ou banco transversal.
