# Do modelo aos objetos — F. Projeto integrador M01

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas303,308,603–610 e unidades A–E. Etapa 6. Entrega escrita suficiente; implementação Java 8 opcional, sem banco ou interface gráfica.

## Objetivos

- Preservar fatos e restrições ao transformar representações.
- Elaborar modelo conceitual, esquema relacional e modelo de objetos.
- Implementar ou descrever operações de cadastro e associação.
- Verificar rejeições, consultas, exclusões e isolamento.

## 1. Problema e preparação

Uma oficina fictícia organiza participantes e projetos. Um participante pode exercer funções diferentes em projetos distintos. O cadastro mantém somente vínculos atuais, em memória. Não registra histórico, dados reais ou arquivos. Recupere A para domínios e construção, B para identidade, C para cardinalidades, D para vínculos e E para integridade. As práticas acadêmicas permanecem distintas deste cenário autoral.

Entregas: modelo conceitual e dicionário; esquema relacional com restrições; modelo de objetos e pseudocódigo ou Java; relatório de testes. As soluções de referência seguintes permitem autocorreção. Antes de consultá-las, tente escrever as regras e prever os resultados.

## 2. Entrega 1: modelo conceitual

Participante possui id inteiro positivo, nome obrigatório não vazio após trim. Projeto possui id inteiro positivo, título obrigatório não vazio após trim e capacidade inteira 1–3. IDs imutáveis e únicos por categoria; nomes e títulos podem repetir. Participação registra função COLABORADOR ou COORDENADOR e exatamente um participante e um projeto existentes.

```text
[Participante] 0..3 ─── participa ─── 0..* [Projeto]
Atributo do relacionamento: função

Representação intermediária:
[Participante] 1 ─── possui ─── 0..* [Participação]
[Projeto]      1 ─── recebe ─── 0..3 [Participação]
```

Legenda: caixas representam conceitos, linhas representam associações, números nas extremidades seguem convenção UML. O máximo global 3 do lado dos participantes não substitui capacidade individual. Por participante: zero ou muitos projetos; por projeto: zero até sua capacidade de participantes. Cada participação tem exatamente um de cada extremo. A participação não precisa ser classificada como entidade fraca clássica. Atributo função depende do par, não é terceiro participante. A convenção acadêmica de nomes usa substantivos singulares e verbos na terceira pessoa do singular.

Regras adicionais: par único no estado atual, máximo um coordenador por projeto, sem mínimo de coordenadores. Retirada encerra vínculo atual sem histórico. Reingresso permitido. Exclusão de participante ou projeto só se cadastrado e sem vínculos. Sem alteração de ID, função ou capacidade nesta versão. Toda rejeição preserva estado. Operações sequenciais.

## 3. Entrega 2: esquema relacional

```text
PARTICIPANTE(id, nome)
  PK(id)
PROJETO(id, titulo, capacidade)
  PK(id)
PARTICIPACAO(id_participante, id_projeto, funcao)
  PK(id_participante,id_projeto)
  FK(id_participante) → PARTICIPANTE(id)
  FK(id_projeto) → PROJETO(id)
```

Todos os atributos obrigatórios. IDs positivos, nome/título não vazios segundo tratamento definido, capacidade 1–3, função enumerada. Exclusão restrita. As duas FKs não exigem que todo participante ou projeto possua vínculo; isso é compatível com mínimo zero. PK composta impede par repetido, não repetição de um único componente. Capacidade e máximo um coordenador exigem restrições adicionais do conjunto, com mecanismo apropriado ao SGBD. A semântica de trim do Java e do SGBD não deve ser presumida idêntica; uma implementação futura precisa explicitar a normalização. Este esquema é especificação, não DDL testado.

Exemplo de estado:
```text
PARTICIPANTE: (1,Lia), (2,Lia), (3,Nilo)
PROJETO: (1,Oficina,2), (2,Oficina,1)
PARTICIPACAO: (1,1,COORDENADOR), (2,1,COLABORADOR),
              (1,2,COLABORADOR)
```
Três participantes, dois projetos e três vínculos. P1 possui dois projetos; J1 está cheio e J2 também. Nomes repetidos não representam identidade duplicada.

## 4. Entrega 3: operações e pseudocódigo

| Operação | Condição de sucesso | Mudança |
|---|---|---|
| Cadastrar participante/projeto | domínio válido e ID livre na categoria | inserir objeto |
| Associar | extremos existentes, função válida, par livre, capacidade e coordenação permitidas | inserir vínculo |
| Retirar | par atual existente | remover vínculo |
| Excluir participante/projeto | existente, sem vínculos | remover objeto |
| Consultar | qualquer ID | devolver objeto ou ausência; lista derivada para vínculos |

Pseudocódigo de associação: buscar extremos; rejeitar ausência ou função inválida; percorrer vínculos do projeto, rejeitar par repetido, contar ocupação e coordenadores; rejeitar capacidade cheia ou segundo coordenador; acrescentar vínculo com referências recuperadas. Para retirar, localizar par e remover somente ele. Para excluir, verificar todas as referências antes de remover objeto. Para consultar, devolver referência canônica ou null; listas de consulta são cópias estruturais. Não utilizar lista externa para modificar cadastro. Sem persistência.

## 5. Entrega 3: implementação Java opcional

Salvar CadastroOficina.java. Classes internas static apenas agrupam tipos em um arquivo; campos de instância não são compartilhados. enum representa funções; final em classe impede subclasses, em campo impede reatribuição. Construtores privados restringem criação ao contexto do cadastro; objetos de dados são imutáveis. ArrayList e for-each retomam B; remove(i) retira posição e retorna imediatamente, sem modificar coleção durante iteração for-each. O retorno booleano não detalha motivo de rejeição. Não há dependências externas.

```java
import java.util.ArrayList;

public class CadastroOficina {
    public enum Funcao { COLABORADOR, COORDENADOR }

    public static final class Participante {
        private final int id;
        private final String nome;
        private Participante(int id, String nome) {
            this.id = id; this.nome = nome;
        }
        public int id() { return id; }
        public String nome() { return nome; }
    }
    public static final class Projeto {
        private final int id, capacidade;
        private final String titulo;
        private Projeto(int id, String titulo, int capacidade) {
            this.id = id; this.titulo = titulo;
            this.capacidade = capacidade;
        }
        public int id() { return id; }
        public String titulo() { return titulo; }
        public int capacidade() { return capacidade; }
    }
    public static final class Participacao {
        private final Participante participante;
        private final Projeto projeto;
        private final Funcao funcao;
        private Participacao(Participante p, Projeto j, Funcao f) {
            participante = p; projeto = j; funcao = f;
        }
        public Participante participante() { return participante; }
        public Projeto projeto() { return projeto; }
        public Funcao funcao() { return funcao; }
    }

    private final ArrayList<Participante> pessoas = new ArrayList<>();
    private final ArrayList<Projeto> projetos = new ArrayList<>();
    private final ArrayList<Participacao> vinculos = new ArrayList<>();

    private static boolean textoValido(String s) {
        return s != null && !s.trim().isEmpty();
    }
    public Participante buscarParticipante(int id) {
        for (Participante p : pessoas)
            if (p.id() == id) return p;
        return null;
    }
    public Projeto buscarProjeto(int id) {
        for (Projeto j : projetos)
            if (j.id() == id) return j;
        return null;
    }
    public boolean cadastrarParticipante(int id, String nome) {
        if (id <= 0 || !textoValido(nome)
                || buscarParticipante(id) != null) return false;
        pessoas.add(new Participante(id, nome.trim()));
        return true;
    }
    public boolean cadastrarProjeto(int id, String titulo, int capacidade) {
        if (id <= 0 || !textoValido(titulo) || capacidade < 1
                || capacidade > 3 || buscarProjeto(id) != null) return false;
        projetos.add(new Projeto(id, titulo.trim(), capacidade));
        return true;
    }
    public boolean associar(int idP, int idJ, Funcao f) {
        Participante p = buscarParticipante(idP);
        Projeto j = buscarProjeto(idJ);
        if (p == null || j == null || f == null) return false;
        int ocupacao = 0;
        boolean coordenador = false;
        for (Participacao v : vinculos) {
            if (v.projeto() == j) {
                if (v.participante() == p) return false;
                ocupacao++;
                if (v.funcao() == Funcao.COORDENADOR) coordenador = true;
            }
        }
        if (ocupacao >= j.capacidade()
                || (coordenador && f == Funcao.COORDENADOR)) return false;
        vinculos.add(new Participacao(p, j, f));
        return true;
    }
    public boolean retirar(int idP, int idJ) {
        for (int i = 0; i < vinculos.size(); i++) {
            Participacao v = vinculos.get(i);
            if (v.participante().id() == idP && v.projeto().id() == idJ) {
                vinculos.remove(i); return true;
            }
        }
        return false;
    }
    public boolean excluirParticipante(int id) {
        Participante p = buscarParticipante(id);
        if (p == null) return false;
        for (Participacao v : vinculos)
            if (v.participante() == p) return false;
        return pessoas.remove(p);
    }
    public boolean excluirProjeto(int id) {
        Projeto j = buscarProjeto(id);
        if (j == null) return false;
        for (Participacao v : vinculos)
            if (v.projeto() == j) return false;
        return projetos.remove(j);
    }
    public ArrayList<Participante> participantes() {
        return new ArrayList<>(pessoas);
    }
    public ArrayList<Projeto> projetos() {
        return new ArrayList<>(projetos);
    }
    public ArrayList<Participacao> participacoes() {
        return new ArrayList<>(vinculos);
    }
    public ArrayList<Participacao> porParticipante(int id) {
        ArrayList<Participacao> resultado = new ArrayList<>();
        Participante p = buscarParticipante(id);
        if (p != null)
            for (Participacao v : vinculos)
                if (v.participante() == p) resultado.add(v);
        return resultado;
    }
    public ArrayList<Participacao> porProjeto(int id) {
        ArrayList<Participacao> resultado = new ArrayList<>();
        Projeto j = buscarProjeto(id);
        if (j != null)
            for (Participacao v : vinculos)
                if (v.projeto() == j) resultado.add(v);
        return resultado;
    }
}
```

A referência canônica permite comparar objetos por == internamente. Identidade de negócio continua sendo ID na categoria e no contexto. remove(p) usa equals, que nestas classes não foi sobrescrito e conserva igualdade de identidade. Consultas devolvem listas novas com os mesmos objetos imutáveis; limpar a cópia não modifica registro. Não é implementação relacional nem garante concorrência.

## 6. Entrega 4: testes reproduzíveis

Salvar TesteOficina.java no mesmo diretório. O oráculo enumerado representa um projeto de capacidade 1–3 e três participantes cadastrados. Cada participante tem papel 0 ausente, 1 colaborador, 2 coordenador. Estado admissível tem ocupação dentro da capacidade e no máximo um coordenador. Para cada tentativa de associação, o oráculo constrói candidato, verifica se o par estava livre e se o candidato satisfaz limites. A comparação usa estado por participante, não a ordem da lista. Cada configuração é reconstruída para não contaminar tentativas. Além disso, sequências de cadastro, exclusão, referência inexistente, retirada e isolamento.

```java
public class TesteOficina {
    static int verificacoes;
    static final CadastroOficina.Funcao C = CadastroOficina.Funcao.COLABORADOR;
    static final CadastroOficina.Funcao R = CadastroOficina.Funcao.COORDENADOR;
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError("Falha " + (verificacoes + 1));
        verificacoes++;
    }
    static CadastroOficina.Funcao funcao(int n) { return n == 1 ? C : R; }
    static boolean valido(int[] a, int cap) {
        int n = 0, coord = 0;
        for (int x : a) {
            if (x != 0) n++;
            if (x == 2) coord++;
        }
        return n <= cap && coord <= 1;
    }
    static CadastroOficina preparar(int[] a, int cap) {
        CadastroOficina m = new CadastroOficina();
        conferir(m.cadastrarProjeto(1, "Oficina", cap));
        for (int i = 0; i < 3; i++) {
            conferir(m.cadastrarParticipante(i+1, "Pessoa"));
            if (a[i] != 0) conferir(m.associar(i+1, 1, funcao(a[i])));
        }
        return m;
    }
    static void verificarVinculos(CadastroOficina m, int[] esperado) {
        int[] atual = new int[3];
        for (CadastroOficina.Participacao v : m.participacoes()) {
            int i = v.participante().id()-1;
            conferir(i >= 0 && i < 3 && atual[i] == 0);
            conferir(v.participante() == m.buscarParticipante(i+1));
            conferir(v.projeto() == m.buscarProjeto(1));
            atual[i] = v.funcao() == C ? 1 : 2;
        }
        for (int i = 0; i < 3; i++) conferir(atual[i] == esperado[i]);
    }
    static void enumerar() {
        for (int cap = 1; cap <= 3; cap++) {
            for (int k = 0; k < 27; k++) {
                int[] a = {k%3, (k/3)%3, k/9};
                if (!valido(a, cap)) continue;
                for (int i = 0; i < 3; i++) {
                    for (int f = 1; f <= 2; f++) {
                        CadastroOficina m = preparar(a, cap);
                        int[] candidato = a.clone();
                        candidato[i] = f;
                        boolean ok = a[i] == 0 && valido(candidato, cap);
                        conferir(m.associar(i+1, 1, funcao(f)) == ok);
                        verificarVinculos(m, ok ? candidato : a);
                    }
                    CadastroOficina m = preparar(a, cap);
                    conferir(m.retirar(i+1,1) == (a[i] != 0));
                    int[] depois = a.clone(); depois[i] = 0;
                    verificarVinculos(m, depois);
                    conferir(m.excluirParticipante(i+1));
                    conferir(m.buscarParticipante(i+1) == null);
                }
            }
        }
    }
    static void sequencia() {
        CadastroOficina m = new CadastroOficina();
        CadastroOficina outro = new CadastroOficina();
        conferir(!m.cadastrarParticipante(0,"Lia"));
        conferir(!m.cadastrarParticipante(-1,"Lia"));
        conferir(!m.cadastrarParticipante(1,null));
        conferir(!m.cadastrarParticipante(1," "));
        conferir(m.cadastrarParticipante(1," Lia "));
        conferir(m.cadastrarParticipante(2,"Lia"));
        conferir(m.cadastrarParticipante(3,"Nilo"));
        CadastroOficina.Participante p = m.buscarParticipante(1);
        conferir(!m.cadastrarParticipante(1,"Outro"));
        conferir(m.buscarParticipante(1) == p && p.nome().equals("Lia"));
        conferir(!m.cadastrarProjeto(0,"Oficina",1));
        conferir(!m.cadastrarProjeto(1,null,1));
        conferir(!m.cadastrarProjeto(1," ",1));
        conferir(!m.cadastrarProjeto(1,"Oficina",0));
        conferir(!m.cadastrarProjeto(1,"Oficina",4));
        conferir(m.cadastrarProjeto(1," Oficina ",2));
        conferir(m.cadastrarProjeto(2,"Oficina",1));
        conferir(!m.cadastrarProjeto(1,"Outro",3));
        conferir(m.buscarProjeto(1).titulo().equals("Oficina"));
        conferir(m.buscarProjeto(1).capacidade() == 2);
        conferir(!m.associar(4,1,C));
        conferir(!m.associar(1,4,C));
        conferir(!m.associar(1,1,null));
        conferir(m.participacoes().isEmpty());
        conferir(m.associar(1,1,R));
        conferir(m.associar(2,1,C));
        conferir(m.associar(1,2,C));
        conferir(!m.associar(3,1,C));
        conferir(!m.associar(2,2,C));
        conferir(!m.associar(1,1,C));
        conferir(m.porParticipante(1).size() == 2);
        conferir(m.porProjeto(1).size() == 2);
        conferir(m.porProjeto(2).size() == 1);
        conferir(m.porParticipante(4).isEmpty());
        conferir(m.porProjeto(4).isEmpty());
        conferir(!m.excluirParticipante(1));
        conferir(!m.excluirProjeto(1));
        conferir(!m.excluirParticipante(4));
        conferir(!m.excluirProjeto(4));
        conferir(!m.retirar(3,1));
        conferir(m.participacoes().size() == 3);
        conferir(m.retirar(2,1));
        conferir(!m.associar(3,1,R));
        conferir(m.associar(3,1,C));
        conferir(m.buscarParticipante(2) != null);
        conferir(m.retirar(1,2));
        conferir(m.excluirProjeto(2));
        conferir(m.buscarProjeto(2) == null);
        CadastroOficina.Participacao antiga = m.porParticipante(3).get(0);
        conferir(m.retirar(3,1));
        conferir(m.associar(3,1,C));
        conferir(m.porParticipante(3).get(0) != antiga);
        m.participacoes().clear();
        m.participantes().clear();
        m.projetos().clear();
        m.porProjeto(1).clear();
        m.porParticipante(1).clear();
        conferir(m.participacoes().size() == 2);
        conferir(m.participantes().size() == 3);
        conferir(m.projetos().size() == 1);
        conferir(m.porProjeto(1).size() == 2);
        conferir(m.porParticipante(1).size() == 1);
        conferir(outro.participantes().isEmpty() && outro.projetos().isEmpty()
            && outro.participacoes().isEmpty());
        conferir(outro.cadastrarParticipante(1,"Outro"));
        conferir(outro.buscarParticipante(1) != p);
        conferir(m.buscarParticipante(1) == p);
    }
    public static void main(String[] args) {
        enumerar();
        sequencia();
        System.out.println(verificacoes + " verificacoes aprovadas");
    }
}
```

Compilar no JDK 8: javac -encoding UTF-8 CadastroOficina.java TesteOficina.java; em JDK moderno que suporte o alvo, acrescentar --release 8. Executar java TesteOficina. clone em vetor cria cópia do vetor, suficiente para valores primitivos. % obtém resto; divisão de int descarta parte fracionária; k de 0 a 26 enumera três dígitos de base 3. A cobertura é finita: 43 configurações admissíveis, 258 tentativas de associação e 129 tentativas de retirada seguidas de exclusão. As verificações agrupam condições e não são casos independentes. A sequência acrescenta outras situações. Não declarar execução ou aprovação antes de obter resultado real.

## 7. Critérios de avaliação e relatório

Entrega escrita suficiente: diagrama com legenda, dicionário, tabela de restrições, esquema e pseudocódigo, rastreamento e relatório. Não exigir a enumeração de todos os casos manualmente: escolher fronteiras e contraexemplos representativos, justificando cobertura. Preencher estado inicial, ação, esperado, observado (ou previsão quando não executado) e estado final. Verificar não apenas booleano, mas também fatos preservados.

Pista: para rejeitar segundo coordenador, deixe vaga disponível; para rejeitar par repetido, não use simultaneamente projeto cheio como única evidência. Testar nomes iguais com IDs distintos; ID igual em categorias distintas; duas instâncias independentes; excluir referenciado; retirar, reassociar e consultar inversamente. Solução de referência: capítulos 2–6. Não confundir execução do modelo em memória com validação de banco real.

## 8. Síntese e continuidade

A transformação preserva significado, não apenas caixas. A classe de serviço controla o conjunto; objetos representam fatos e vínculos; o esquema relacional explicita restrições e lacunas de implementação. O M01 não persiste dados. A próxima Multidisciplina tratará persistência separadamente. Auditoria integral A–F ainda necessária; esta redação não integra conteúdo ao runtime.

## Registro editorial

Bases acadêmicas recuperadas durante A–E e contrato reconsultado nesta rodada. Apostilas originais não reabertas. Código de referência e testes elaborados, execução Java ainda não confirmada. Esquema relacional conceitual, não testado em SGBD. Manifestos, runtime e banco transversal preservados. CI pendente.

Auditoria corrigida: TesteOficina anunciou 5789 verificações aprovadas. Fontes extraídos diretamente dos blocos no [CI 46724744024](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46724744024), OpenJDK 21.0.13.1, alvo 8. Registro anterior de execução local não é evidência recuperável. Sem JVM 8 real ou SGBD; ver [relatório](multidisciplinas-validacao-java.md).
