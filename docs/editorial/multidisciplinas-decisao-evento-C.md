# Da decisão ao evento — C. Eventos e componentes Swing

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas303,304,305 e unidades A,B. Etapa 5 do percurso. Leitura e rastreamento suficientes; execução Java opcional.

## Objetivos

- Identificar componentes, ouvintes, eventos e tratadores.
- Interpretar ActionListener, ActionEvent e actionPerformed.
- Distinguir inicialização, registro de ouvintes e execução de ações.
- Relacionar código gerado pelo NetBeans a métodos editáveis.
- Compreender a responsabilidade da EDT e verificar o comportamento de um componente.

## 1. Recuperação: objetos e componentes

303 apresenta classes, objetos, referências e métodos; 304 apresenta JFrame, componentes e editor visual; 305 apresenta eventos, classes anônimas e EDT. O contador e os testes seguintes são aprofundamento autoral. A e B já distinguem evento, ação, guarda e estado.

JFrame representa uma janela de nível superior; JPanel é um contêiner que pode agrupar componentes; JLabel apresenta texto ou ícone; JTextField recebe texto; JButton representa uma ação acionável. A referência a um componente permite chamar seus métodos. O texto visível "Incrementar" não é necessariamente o nome da variável somar. Alterar o texto do botão não muda automaticamente seu comportamento.

Um campo de texto contém texto mesmo quando mostra algarismos. A conversão será estudada em D. Nesta unidade usamos um contador sem entrada textual para isolar eventos.

## 2. Registrar não é executar

ActionListener é uma interface com método actionPerformed(ActionEvent). addActionListener associa um ouvinte ao componente; não chama imediatamente o tratamento. ActionEvent representa uma ação, que pode resultar de mouse, teclado ou acionamento programático. Nem todo evento Swing é ActionEvent; alterações de documentos e outros eventos têm contratos próprios.

```java
botao.addActionListener(new java.awt.event.ActionListener() {
    @Override
    public void actionPerformed(java.awt.event.ActionEvent evt) {
        incrementar();
    }
});
```

Fragmento pressupõe botao e incrementar disponíveis no contexto da classe. new ActionListener() { ... } cria instância de classe anônima que implementa a interface; não instancia diretamente uma interface. @Override permite ao compilador conferir a assinatura. evt é parâmetro, seu nome pode variar; evt.getSource() permite identificar origem. O tratamento acima não precisa consultar evt, pois foi associado a uma ação específica.

Fluxo conceitual:

```text
Inicializar componentes
    -> registrar ouvinte
    -> interface disponível
Ação no botão
    -> notificação ActionEvent
    -> actionPerformed(evt)
    -> incrementar()
    -> atualizar apresentação
    -> retornar do tratamento
```

Não presumir ordem universal entre vários ouvintes. Registrar o mesmo comportamento duas vezes pode causar execução repetida. Não chame actionPerformed manualmente para fingir que reproduziu todo o despacho; testes de modelo e testes do componente têm objetivos diferentes.

## 3. O NetBeans e o código gerado

No formulário gerenciado pelo GUI Builder, initComponents normalmente cria/configura componentes, layout e registros. O construtor chama initComponents. Esse nome não é palavra reservada. Preserve os arquivos .java e .form; use Design/Propriedades para alterações gerenciadas e o evento apropriado para comportamento. Não force edição das regiões protegidas.

Exemplo de leitura do padrão apresentado em 305:

```java
jButton1.addActionListener(new java.awt.event.ActionListener() {
    @Override
    public void actionPerformed(java.awt.event.ActionEvent evt) {
        jButton1ActionPerformed(evt);
    }
});
```

O método jButton1ActionPerformed é uma convenção do gerador. No corpo editável, chamar um método auxiliar como incrementar() pode reduzir duplicação. O nome e a localização variam conforme formulário e configuração. Em NetBeans 8.2, consultar o editor visual e as propriedades de eventos; não presumir posição fixa de painéis ou nomes dos componentes. Se o evento já está registrado pelo gerador, não registrar outro ouvinte equivalente sem intenção.

O exemplo completo desta unidade foi escrito à mão, não usa .form nem pretende substituir o gerador. Pode ser lido em qualquer editor Java.

## 4. Event Dispatch Thread (EDT)

A EDT processa eventos Swing e realiza a maior parte das operações sobre a interface. Criar e manipular componentes Swing na EDT é a prática adotada nesta unidade. SwingUtilities.invokeLater agenda a tarefa e retorna; invokeAndWait aguarda a execução quando chamado de outra thread, não deve ser chamado da própria EDT. Não confundir esses métodos com os tratadores.

Um tratador longo ocupa a EDT e pode impedir atualização e resposta da interface. Não introduzir Thread.sleep para esperar digitação. Trabalho demorado e SwingWorker são extensão futura; nesta unidade os tratamentos são curtos. Diálogos modais não implicam que toda a aplicação esteja parada; podem despachar eventos por laço secundário. Não ensinar concorrência, temporizadores ou reentrância neste exemplo.

## 5. Exemplo completo: contador de eventos

Contrato autoral: começar em zero; Incrementar acrescenta um até oito; Zerar retorna a zero; rótulo mostra valor atual; botão Incrementar habilitado abaixo de oito. Cada painel tem seu próprio campo total. É um exercício menor que E01: não possui fase encerrada, confirmação ou retirada. A guarda permanece no método mesmo quando o botão está desabilitado.

Salvar como ContadorEventos.java, UTF-8. JPanel reúne componentes; JFrame é criado apenas no modo gráfico. BorderLayout organiza rótulo e painel de botões. O construtor registra ouvintes uma única vez; atualizar projeta o estado. A opção --teste executa somente testes de componentes sem criar janela.

```java
import java.awt.BorderLayout;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.*;

public class ContadorEventos extends JPanel {
    private int total = 0;
    private final JLabel resultado = new JLabel("0");
    private final JButton somar = new JButton("Incrementar");
    private final JButton limpar = new JButton("Zerar");

    public ContadorEventos() {
        super(new BorderLayout());
        JPanel botoes = new JPanel();
        botoes.add(somar);
        botoes.add(limpar);
        add(resultado, BorderLayout.CENTER);
        add(botoes, BorderLayout.SOUTH);
        somar.addActionListener(new ActionListener() {
            @Override public void actionPerformed(ActionEvent evt) {
                incrementar();
            }
        });
        limpar.addActionListener(new ActionListener() {
            @Override public void actionPerformed(ActionEvent evt) {
                total = 0;
                atualizar();
            }
        });
        atualizar();
    }
    private void incrementar() {
        if (total < 8) total++;
        atualizar();
    }
    private void atualizar() {
        resultado.setText(Integer.toString(total));
        somar.setEnabled(total < 8);
    }
    private static void conferir(boolean ok) {
        if (!ok) throw new AssertionError();
    }
    private static void testar() {
        conferir(SwingUtilities.isEventDispatchThread());
        ContadorEventos a = new ContadorEventos();
        ContadorEventos b = new ContadorEventos();
        conferir(a.resultado.getText().equals("0"));
        conferir(a.somar.getActionListeners().length == 1);
        for (int i = 1; i <= 8; i++) {
            a.somar.doClick(0);
            conferir(a.total == i);
            conferir(a.resultado.getText().equals(Integer.toString(i)));
            conferir(a.somar.isEnabled() == (i < 8));
        }
        a.somar.doClick(0);
        conferir(a.total == 8);
        conferir(b.total == 0);
        a.limpar.doClick(0);
        conferir(a.total == 0 && a.somar.isEnabled());
        conferir(a.resultado.getText().equals("0"));
        a.somar.doClick(0);
        conferir(a.total == 1);
        System.out.println("32 verificacoes aprovadas");
    }
    public static void main(String[] args) throws Exception {
        if (args.length == 1 && args[0].equals("--teste")) {
            SwingUtilities.invokeAndWait(new Runnable() {
                @Override public void run() { testar(); }
            });
        } else {
            SwingUtilities.invokeLater(new Runnable() {
                @Override public void run() {
                    JFrame janela = new JFrame("Contador de eventos");
                    janela.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
                    janela.setContentPane(new ContadorEventos());
                    janela.pack();
                    janela.setVisible(true);
                }
            });
        }
    }
}
```

Com JDK 8, javac -encoding UTF-8 ContadorEventos.java. Em JDK moderno com suporte ao alvo, javac --release 8 -encoding UTF-8 ContadorEventos.java. Em sessão gráfica, java ContadorEventos. Para testes sem janela, java -Djava.awt.headless=true ContadorEventos --teste.

final nas referências de componentes impede reatribuir a referência; não torna o componente imutável. extends JPanel indica especialização do contêiner; super inicializa a parte herdada. O laço for pertence ao teste opcional, repete oito acionamentos e não é laço de espera da interface. doClick(0) aciona o botão programaticamente sem espera de pressão configurada; não reproduz mouse físico, teclado ou foco. A rotina conferir lança AssertionError explicitamente se houver divergência. O teste verifica uma expressão composta na limpeza como uma verificação. O modo gráfico não foi executado nesta rodada.

## 6. Rastrear e diagnosticar

| Ação | total antes | total depois | Rótulo | Incrementar habilitado |
|---|---:|---:|---|---|
| Inicializar | — | 0 | 0 | Sim |
| Incrementar | 0 | 1 | 1 | Sim |
| Incrementar | 1 | 2 | 2 | Sim |
| Incrementar | 7 | 8 | 8 | Não |
| Tentar acionar desabilitado | 8 | 8 | 8 | Não |
| Zerar | 8 | 0 | 0 | Sim |
| Incrementar | 0 | 1 | 1 | Sim |

As linhas 2 e 7 de total são exemplos; entre total 2 e total 7 ocorreram cinco incrementos não mostrados. Se o rótulo não muda, verificar registro do ouvinte, entrada no método, valor antes/depois e chamada atualizar. Se o rótulo muda mas total não, investigar se a apresentação está desconectada do modelo. Se cada clique produz 1, verificar reinicialização local. Se sobe de dois em dois, investigar registros duplicados ou duas alterações dentro do tratador. Não alterar aleatoriamente layout ou nomes para corrigir regra de negócio.

Em E01, os tratadores futuros deverão ler quantidade, validar, aplicar guarda do modelo e renderizar q, vagas e fase. O botão desabilitado facilita a interação, mas não é validação suficiente. A unidade D introduzirá texto, conversão, confirmação e cancelamento.

## 7. Atividades de aplicação

### C1. Componentes
Qual classe representa botão, rótulo, campo de texto e janela?
Pista: distinguir função visual.
Solução: JButton, JLabel, JTextField, JFrame.

### C2. Registro
addActionListener executa imediatamente incrementar?
Pista: associação versus notificação.
Solução: não; registra o ouvinte.

### C3. Interface
new ActionListener() { ... } instancia diretamente a interface?
Pista: corpo anônimo.
Solução: cria objeto de classe anônima que implementa a interface.

### C4. Assinatura
O parâmetro precisa se chamar evt?
Pista: nome não é tipo.
Solução: não; a assinatura exige ActionEvent e método compatível.

### C5. Override
Qual função de @Override?
Pista: verificação de compilação.
Solução: conferir se o método implementa ou sobrescreve método de supertipo.

### C6. Origem
ActionEvent implica clique de mouse?
Pista: outras formas de acionar botão.
Solução: não; teclado e código também podem disparar ação.

### C7. Gerador
Onde inserir a regra de um botão já registrado no NetBeans?
Pista: preservar regiões geradas.
Solução: corpo editável do método de evento ou método auxiliar chamado por ele.

### C8. EDT
Por que evitar trabalho demorado no tratador?
Pista: processamento dos eventos.
Solução: pode ocupar EDT e prejudicar resposta e atualização da interface.

### C9. Estado
Após três incrementos, qual rótulo? Depois Zerar?
Pista: campo de instância.
Solução: 3 e 0.

### C10. Limite
Após oito incrementos, qual estado? E uma tentativa doClick no botão desabilitado?
Pista: guarda e habilitação.
Solução: total 8, botão desabilitado; permanece 8.

### C11. Instâncias
Dois painéis novos; incrementar a duas vezes. Qual total de b?
Pista: não static.
Solução: 0.

### C12. Duplicação
Um clique produz dois incrementos. Formule duas hipóteses e um teste.
Pista: registro e corpo do método.
Solução: ouvinte duplicado ou duas alterações no corpo; contar registros e rastrear chamadas/alterações antes de corrigir.

### C13. Renderização
Qual diferença entre total=0 e resultado.setText("0")?
Pista: estado versus apresentação.
Solução: primeira muda modelo; segunda só rótulo. atualizar mantém apresentação coerente.

### C14. Teste
doClick(0) em headless prova que usuário consegue acionar botão pelo teclado na janela real?
Pista: limite do ambiente.
Solução: não; testa acionamento programático e comportamento, não foco, teclado, layout ou interação real.

### C15. Integração
No E01, a interface desabilita Reservar quando q=8. Podemos retirar a guarda do modelo?
Pista: outras chamadas e erros de interface.
Solução: não; modelo continua responsável pela regra.

## 8. Síntese e continuidade

Inicialização prepara a interface, registro associa ouvinte, evento dispara tratamento, método muda ou preserva estado, renderização apresenta resultado. EDT é parte da execução Swing, não variável de negócio. O código gerado e os métodos escritos cooperam; não duplicar registro. D trabalhará validação textual e confirmação, sem modificar estado antes de conferir todas as condições.

## Registro editorial

Reconsultados capítulos pertinentes de [303](../../modules/aula303.json), [304](../../modules/aula304.json), [305](../../modules/aula305.json). Apostilas originais não reabertas. Exemplo autoral compilado com javac --release 8 em OpenJDK 21.0.12.1 Debian; três avisos de obsolescência do alvo, major version 52 conferida por javap. Execução java -Djava.awt.headless=true ContadorEventos --teste: "32 verificacoes aprovadas", incluindo EDT, estado, rótulo, habilitação, registro, isolamento e acionamento programático. Código transcrito do exemplo local testado, sem comparação byte a byte. Não execução em JVM 8, NetBeans 8.2, janela gráfica, mouse ou teclado. Não houve teste de desempenho. CI pendente; manifestos, runtime e banco transversal preservados.
