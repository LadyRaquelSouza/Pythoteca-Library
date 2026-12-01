# Da decisão ao evento — F. Projeto integrador E01

**Estado:** complemento editorial fora do manifesto distribuído. Bases 204,205,303–309,311 e unidades A–E. Etapa 7; entrega escrita suficiente.

## Objetivos

- Especificar estado, guardas e apresentação de uma aplicação.
- Implementar ou descrever separadamente modelo e interface.
- Verificar transições, rejeições e sequências com referência independente.
- Documentar limites da implementação e dos testes.

## 1. Problema e recuperação

201–205 fundamentam sequência, variáveis, processamento e decisões. 303–309 introduzem objetos, componentes, eventos, diálogos e validação. 311 conecta acumuladores, limpeza e habilitação. Recuperar as unidades A–E antes da implementação. O cenário de reservas é autoral, não substitui atividades acadêmicas. Não utilizar dados reais, banco de dados ou persistência.

## 2. Entrega 1: contrato

Capacidade 8; estado inicial ABERTA, q=0. Vagas=8-q. Invariante: 0<=q<=8; ENCERRADA implica q>0. O modelo não possui campos de texto ou botões.

| Ação | Guarda | Resultado aceito |
|---|---|---|
| Reservar n | ABERTA, n>=1, n<=8-q | q+n |
| Retirar n | ABERTA, n>=1, n<=q | q-n |
| Encerrar | ABERTA, q>0, SIM | ENCERRADA, q preservado |
| Reiniciar | SIM | ABERTA,0 |
| Consultar | qualquer estado admissível | estado preservado |
| Limpar campo | qualquer estado admissível | estado preservado |

Rejeições preservam q e fase. Reservar/Retirar aceitos limpam campo; rejeições preservam texto. Encerrar preserva campo; Reiniciar SIM limpa campo. NÃO, CANCELAR e FECHAR preservam campo e modelo. Consultar apenas apresenta estado; Limpar campo apaga entrada. Rótulos e habilitação são derivados. Mensagem registra resultado real. Não confundir encerramento com persistência.

## 3. Entrega 2: rastrear e justificar

| Ação | q | Fase | Aceitação |
|---|---:|---|---|
| Inicializar | 0 | ABERTA | — |
| Reservar 3 | 3 | ABERTA | Sim |
| Reservar 6 | 3 | ABERTA | Não |
| Retirar 1 | 2 | ABERTA | Sim |
| Encerrar CANCELAR | 2 | ABERTA | Não |
| Encerrar SIM | 2 | ENCERRADA | Sim |
| Retirar 1 diretamente no modelo | 2 | ENCERRADA | Não |
| Reiniciar NÃO | 2 | ENCERRADA | Não |
| Reiniciar SIM | 0 | ABERTA | Sim |
| Reiniciar SIM | 0 | ABERTA | Sim |

Pista: diferenciar sucesso sem alteração de rejeição. Solução: guardas limitam quantidade antes de modificar; encerramento exige q positivo; reinício estabelece estado inicial. Consultas, limpeza de campo e rejeições preservam invariante. Por indução sobre ações completas, toda sequência iniciada em estado admissível permanece admissível. Essa justificativa não demonstra atomicidade concorrente.

## 4. Entrega 3: modelo independente

Alternativa escrita: tabela e pseudocódigo de B e E, com retornos de aceitação. Extensão Java 8: salvar ModeloE01.java. Campos privados, métodos de consulta e operações; confirmação é booleano já interpretado pela interface, sem import Swing. O modelo retorna categoria para quantidade inválida ou guarda; não precisa de setter público.

```java
public class ModeloE01 {
    public enum Resultado { ACEITO, DOMINIO, GUARDA, RECUSA }
    private int q;
    private boolean encerrada;
    public int quantidade() { return q; }
    public int vagas() { return 8 - q; }
    public boolean encerrada() { return encerrada; }
    public boolean podeReservar() { return !encerrada && q < 8; }
    public boolean podeRetirar() { return !encerrada && q > 0; }
    public boolean podeEncerrar() { return podeRetirar(); }
    public Resultado reservar(int n) {
        if (n < 1 || n > 8) return Resultado.DOMINIO;
        if (encerrada || n > vagas()) return Resultado.GUARDA;
        q += n;
        return Resultado.ACEITO;
    }
    public Resultado retirar(int n) {
        if (n < 1 || n > 8) return Resultado.DOMINIO;
        if (encerrada || n > q) return Resultado.GUARDA;
        q -= n;
        return Resultado.ACEITO;
    }
    public Resultado encerrar(boolean sim) {
        if (!podeEncerrar()) return Resultado.GUARDA;
        if (!sim) return Resultado.RECUSA;
        encerrada = true;
        return Resultado.ACEITO;
    }
    public Resultado reiniciar(boolean sim) {
        if (!sim) return Resultado.RECUSA;
        q = 0;
        encerrada = false;
        return Resultado.ACEITO;
    }
}
```

enum define conjunto nomeado de resultados, semelhante a alternativas discretas; não exige memorizar detalhes de enumerações. Não usar static para q. As consultas de habilitação não substituem guardas nas operações.

## 5. Entrega 3: adaptador Swing

Salvar PainelE01.java. A interface Confirmador permite substituir a abertura de diálogo por uma resposta controlada no teste. O construtor padrão usa JOptionPane; o segundo recebe implementação alternativa. As lambdas abaixo apenas abreviam os ouvintes já estudados em C e 309; podem ser reescritas como classes anônimas. Não inserir este código em região protegida do GUI Builder.

```java
import java.awt.*;
import javax.swing.*;

public class PainelE01 extends JPanel {
    interface Confirmador { int perguntar(Component pai, String texto); }
    final ModeloE01 modelo = new ModeloE01();
    final JTextField campo = new JTextField(8);
    final JLabel quantidade = new JLabel(), vagas = new JLabel(),
        fase = new JLabel(), mensagem = new JLabel("Sessao iniciada");
    final JButton reservar = new JButton("Reservar"),
        retirar = new JButton("Retirar"), encerrar = new JButton("Encerrar"),
        reiniciar = new JButton("Reiniciar"), limpar = new JButton("Limpar campo"),
        consultar = new JButton("Consultar");
    private final Confirmador confirmador;

    public PainelE01() {
        this((pai, texto) -> JOptionPane.showConfirmDialog(
            pai, texto, "Confirmacao", JOptionPane.YES_NO_CANCEL_OPTION,
            JOptionPane.QUESTION_MESSAGE));
    }
    PainelE01(Confirmador c) {
        super(new BorderLayout());
        confirmador = c;
        JPanel topo = new JPanel();
        topo.add(quantidade); topo.add(vagas); topo.add(fase);
        JPanel acoes = new JPanel(new GridLayout(0, 2));
        acoes.add(new JLabel("Quantidade:")); acoes.add(campo);
        acoes.add(reservar); acoes.add(retirar);
        acoes.add(encerrar); acoes.add(reiniciar);
        acoes.add(limpar); acoes.add(consultar);
        add(topo, BorderLayout.NORTH);
        add(acoes, BorderLayout.CENTER);
        add(mensagem, BorderLayout.SOUTH);
        reservar.addActionListener(e -> alterar(true));
        retirar.addActionListener(e -> alterar(false));
        encerrar.addActionListener(e -> confirmar(false));
        reiniciar.addActionListener(e -> confirmar(true));
        limpar.addActionListener(e -> {
            limparCampo(); informar("Campo limpo");
        });
        consultar.addActionListener(e -> informar("Estado consultado"));
        atualizar();
    }
    static int converter(String texto) {
        if (texto == null || texto.isEmpty())
            throw new IllegalArgumentException("Ausente");
        if (!texto.matches("[0-9]+"))
            throw new IllegalArgumentException("Formato");
        try { return Integer.parseInt(texto); }
        catch (NumberFormatException ex) {
            throw new IllegalArgumentException("Conversao");
        }
    }
    private void alterar(boolean adicionar) {
        int n;
        try { n = converter(campo.getText()); }
        catch (IllegalArgumentException ex) {
            informar(ex.getMessage()); return;
        }
        ModeloE01.Resultado r = adicionar ? modelo.reservar(n) : modelo.retirar(n);
        if (r == ModeloE01.Resultado.ACEITO) limparCampo();
        informar(r.name());
    }
    private void confirmar(boolean reset) {
        if (!reset && !modelo.podeEncerrar()) {
            informar("GUARDA"); return;
        }
        int resposta = confirmador.perguntar(this,
            reset ? "Reiniciar sessao?" : "Encerrar sessao?");
        boolean sim = resposta == JOptionPane.YES_OPTION;
        ModeloE01.Resultado r = reset ? modelo.reiniciar(sim) : modelo.encerrar(sim);
        if (r == ModeloE01.Resultado.ACEITO) {
            if (reset) limparCampo();
            informar(reset ? "Sessao reiniciada" : "Sessao encerrada");
        } else {
            informar(r.name());
        }
    }
    private void limparCampo() {
        campo.setText(""); campo.requestFocusInWindow();
    }
    private void informar(String texto) {
        mensagem.setText(texto); atualizar();
    }
    void atualizar() {
        quantidade.setText("Reservados: " + modelo.quantidade());
        vagas.setText("Vagas: " + modelo.vagas());
        fase.setText(modelo.encerrada() ? "ENCERRADA" : "ABERTA");
        reservar.setEnabled(modelo.podeReservar());
        retirar.setEnabled(modelo.podeRetirar());
        encerrar.setEnabled(modelo.podeEncerrar());
    }
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            JFrame janela = new JFrame("E01 - Reservas");
            janela.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            janela.setContentPane(new PainelE01());
            janela.pack(); janela.setVisible(true);
        });
    }
}
```

O acesso de pacote aos componentes facilita a leitura do teste no mesmo diretório; não é API pública de negócio. O confirmador não altera o modelo. A guarda de Encerrar é reavaliada após resposta. Reiniciar, Limpar e Consultar permanecem habilitados por padrão. A mensagem RECUSA engloba NÃO, CANCELAR e FECHAR, sem alegar sucesso. Não pressupor concorrência, temporizadores ou interação deliberadamente reentrante. O pedido de foco pode falhar.

## 6. Entrega 4: testes reproduzíveis

Salvar TesteE01.java. O oráculo usa o valor candidato em long para evitar overflow nas somas de referência. Constrói cada estado por operações públicas; não escreve campos privados. Consulta e limpeza preservam modelo; a limpeza efetiva do campo é testada no painel. A enumeração cobre 17 estados, 32 ações parametrizadas por estado. Além disso, extremos de int, gramática textual e sequência Swing.

```java
import javax.swing.*;

public class TesteE01 {
    static int verificacoes;
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError("Falha " + (verificacoes + 1));
        verificacoes++;
    }
    static ModeloE01 estado(int q, boolean c) {
        ModeloE01 m = new ModeloE01();
        if (q > 0) m.reservar(q);
        if (c) m.encerrar(true);
        return m;
    }
    static void verificar(ModeloE01 m, int q, boolean c) {
        conferir(m.quantidade() == q && m.encerrada() == c);
        conferir(m.vagas() == 8-q);
        conferir(m.podeReservar() == (!c && q != 8));
        conferir(m.podeRetirar() == (!c && q != 0));
        conferir(m.podeEncerrar() == (!c && q != 0));
    }
    static void modelo() {
        for (int q=0; q<=8; q++) {
            for (boolean c : new boolean[]{false,true}) {
                if (c && q==0) continue;
                for (boolean add : new boolean[]{true,false}) {
                    for (int n=-1; n<=9; n++) {
                        ModeloE01 m = estado(q,c);
                        long alvo = (long)q + (add ? (long)n : -(long)n);
                        boolean ok = !c && n>0 && alvo>=0 && alvo<=8;
                        ModeloE01.Resultado r = add ? m.reservar(n) : m.retirar(n);
                        conferir((r==ModeloE01.Resultado.ACEITO)==ok);
                        verificar(m,ok?(int)alvo:q,c);
                    }
                }
                for (int resposta : new int[]{JOptionPane.YES_OPTION,
                        JOptionPane.NO_OPTION,JOptionPane.CANCEL_OPTION,
                        JOptionPane.CLOSED_OPTION}) {
                    boolean sim = resposta==JOptionPane.YES_OPTION;
                    ModeloE01 m = estado(q,c);
                    boolean ok = sim && !c && q>0;
                    conferir((m.encerrar(sim)==ModeloE01.Resultado.ACEITO)==ok);
                    verificar(m,q,c||ok);
                    m = estado(q,c);
                    conferir((m.reiniciar(sim)==ModeloE01.Resultado.ACEITO)==sim);
                    verificar(m,sim?0:q,sim?false:c);
                }
                ModeloE01 m = estado(q,c);
                verificar(m,q,c); // consulta
                verificar(m,q,c); // limpar campo nao chama operacao de negocio
            }
        }
        ModeloE01 m = estado(3,false);
        for (int n : new int[]{Integer.MIN_VALUE,Integer.MAX_VALUE}) {
            conferir(m.reservar(n)==ModeloE01.Resultado.DOMINIO);
            conferir(m.retirar(n)==ModeloE01.Resultado.DOMINIO);
            verificar(m,3,false);
        }
    }
    static void texto() {
        conferir(PainelE01.converter("03")==3);
        conferir(PainelE01.converter("2147483647")==Integer.MAX_VALUE);
        conferir(PainelE01.converter("0")==0);
        String[] entradas={null,""," ","-1","+1","2.0","２","2147483648","1\n"};
        String[] erros={"Ausente","Ausente","Formato","Formato","Formato",
            "Formato","Formato","Conversao","Formato"};
        for(int i=0;i<entradas.length;i++){
            String erro="";
            try { PainelE01.converter(entradas[i]); }
            catch(IllegalArgumentException e){ erro=e.getMessage(); }
            conferir(erro.equals(erros[i]));
        }
    }
    static void painel(PainelE01 p,int q,boolean c,String texto,String msg){
        verificar(p.modelo,q,c);
        conferir(p.quantidade.getText().equals("Reservados: "+q));
        conferir(p.vagas.getText().equals("Vagas: "+(8-q)));
        conferir(p.fase.getText().equals(c?"ENCERRADA":"ABERTA"));
        conferir(p.reservar.isEnabled()==(!c&&q<8));
        conferir(p.retirar.isEnabled()==(!c&&q>0));
        conferir(p.encerrar.isEnabled()==(!c&&q>0));
        conferir(p.reiniciar.isEnabled()&&p.limpar.isEnabled()&&p.consultar.isEnabled());
        conferir(p.campo.getText().equals(texto));
        conferir(p.mensagem.getText().equals(msg));
    }
    static void interfaceTeste(){
        conferir(SwingUtilities.isEventDispatchThread());
        final int[] resposta={JOptionPane.YES_OPTION};
        PainelE01 p=new PainelE01((pai,t)->resposta[0]);
        PainelE01 outro=new PainelE01((pai,t)->JOptionPane.YES_OPTION);
        painel(p,0,false,"","Sessao iniciada");
        p.campo.setText("03"); p.reservar.doClick(0);
        painel(p,3,false,"","ACEITO");
        p.campo.setText("6"); p.reservar.doClick(0);
        painel(p,3,false,"6","GUARDA");
        p.campo.setText("x"); p.reservar.doClick(0);
        painel(p,3,false,"x","Formato");
        p.limpar.doClick(0); painel(p,3,false,"","Campo limpo");
        p.campo.setText("1"); p.retirar.doClick(0);
        painel(p,2,false,"","ACEITO");
        p.campo.setText("2");
        for(int r:new int[]{JOptionPane.NO_OPTION,JOptionPane.CANCEL_OPTION,JOptionPane.CLOSED_OPTION}){
            resposta[0]=r; p.encerrar.doClick(0);
            painel(p,2,false,"2","RECUSA");
        }
        resposta[0]=JOptionPane.YES_OPTION; p.encerrar.doClick(0);
        painel(p,2,true,"2","Sessao encerrada");
        p.reservar.doClick(0); painel(p,2,true,"2","Sessao encerrada");
        for(int r:new int[]{JOptionPane.NO_OPTION,JOptionPane.CANCEL_OPTION,JOptionPane.CLOSED_OPTION}){
            resposta[0]=r; p.reiniciar.doClick(0);
            painel(p,2,true,"2","RECUSA");
        }
        p.consultar.doClick(0); painel(p,2,true,"2","Estado consultado");
        resposta[0]=JOptionPane.YES_OPTION; p.reiniciar.doClick(0);
        painel(p,0,false,"","Sessao reiniciada");
        p.reiniciar.doClick(0); painel(p,0,false,"","Sessao reiniciada");
        p.campo.setText("8"); p.reservar.doClick(0);
        painel(p,8,false,"","ACEITO");
        painel(outro,0,false,"","Sessao iniciada");
    }
    public static void main(String[] args) throws Exception {
        modelo(); texto();
        SwingUtilities.invokeAndWait(() -> interfaceTeste());
        System.out.println(verificacoes+" verificacoes aprovadas");
    }
}
```

Compilar os três arquivos no mesmo diretório: javac -encoding UTF-8 ModeloE01.java PainelE01.java TesteE01.java (JDK 8); em JDK moderno, acrescentar --release 8. Executar java -Djava.awt.headless=true TesteE01. Em sessão gráfica, java PainelE01. Não há dependências externas. O teste usa doClick(0) na EDT, confirmações simuladas e nenhuma janela. A cobertura de 544 casos é uma enumeração limitada, não todos os inteiros ou sequências; os dois extremos são adicionais. As duas consultas por estado verificam projeção sem mutação, não são eventos de limpeza reais. O teste de painel é que aciona Limpar e Consultar. Relatar resultados observados, não presumir sucesso.

## 7. Critérios de avaliação e reflexão

Entrega escrita: contrato, guardas, tabela de rastreamento, pseudocódigo dos tratadores e renderização, relatório de casos e limites. Java é opcional. Verificar ausência de alteração em rejeição, reserva no limite, retirada até zero, encerramento vazio, cancelamentos, reinício idempotente, isolamento e habilitação. Pista: executar mentalmente uma sequência antes de verificar o resultado final. Solução de referência: capítulos 2–6, incluindo tabela e oráculo. Se executar interface real, testar mouse, teclado, foco, fechamento de diálogo e layout; não confundir teste headless com teste de janela.

## 8. Síntese e continuidade

Algoritmos, condições e atribuições permanecem dentro dos tratadores. Estado explícito, guardas e validação protegem o modelo; renderização apresenta o estado real. O projeto encerra a redação A–F, não integra conteúdo ao runtime. Próxima etapa: auditoria editorial integral.

## Registro editorial

Bases acadêmicas recuperadas durante A–E e planejamento reconsultado nesta rodada; apostilas originais não reabertas. Código de referência elaborado na produção; execução confirmada na auditoria: transcrições dos três blocos compiladas com OpenJDK 21.0.12.1, javac --release 8 -encoding UTF-8, três avisos de obsolescência, major version 52 nas três classes principais. java -Djava.awt.headless=true TesteE01 produziu 3523 verificacoes aprovadas. Sem comparação byte a byte com os blocos publicados, JVM 8, NetBeans, janela gráfica ou diálogos reais. Ver relatório da auditoria. CI pendente; manifestos, runtime e banco transversal preservados.
