# Biblioteca de empréstimos — C. Objetos, operações e validação

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas204,205,303,307,608,612; A,B. Etapa 7. Entrega escrita suficiente; referência Java 8 opcional.

## Objetivos

- Representar fatos e encapsular operações do B01.
- Validar formato, calendário, referências, estado e cronologia.
- Definir resultados determinísticos e preservar estado em rejeição.
- Verificar sequência e limites do exemplo Java 8.

## 1. Da relação ao objeto

A aula 303 apresenta classes, instâncias, referências, construtores, métodos e encapsulamento. As aulas 204/205 orientam decisões e seleção de operação; 307 distingue conversão, validação e exceções; 608 e 612 definem integridade. A e B estabelecem o contrato. Uma tabela não é automaticamente uma classe: a implementação pode representar fatos em objetos e concentrar invariantes entre registros em um serviço. A referência Java 8 desta unidade é opcional; o modelo escrito é suficiente.

Representamos Obra, Edicao, Exemplar, Leitor e Emprestimo como classes internas estáticas de uma classe pública BibliotecaB01, para um único arquivo didático. Campos final e tipos imutáveis preservam fatos; Integer admite ano ausente, LocalDate admite devolução ausente pela referência null. boolean emAcervo traduz as duas situações do contrato, não substitui o significado do atributo. O serviço mantém cadastro fixo privado e histórico privado. Não é importador de conjuntos arbitrários: os construtores internos não validam toda entrada possível; apenas a fixture conhecida é criada e as operações públicas ao contexto didático validam novos eventos. Não é um modelo de produção com fronteiras de segurança entre pacotes.

ArrayList representa sequência de eventos; a busca percorre elementos por ID, não por índice. A cópia não modificável de histórico contém objetos imutáveis; alterar a lista retornada não altera o serviço. Devolver cria outro objeto com mesmo ID e fatos preservados, substituindo somente a ocorrência na lista. Uma fotografia anterior permanece estável. Não confundir identidade de domínio com identidade da referência Java.

## 2. Formato, conversão e calendário

P03 exige ID decimal ASCII canônico positivo até 2147483647. A expressão [1-9][0-9]* com matches verifica a string inteira; null é rejeitado antes do acesso. Integer.valueOf converte e detecta excesso da faixa por NumberFormatException. Não aplicar trim, aceitar sinal ou interpretar dígito de outro alfabeto. O retorno null do conversor significa entrada inválida, não ID válido.

P04 exige quatro dígitos de ano, dois de mês e dois de dia, com hífens, ano 0001..9999 e data real. A expressão regular controla forma; LocalDate.parse usa ISO_LOCAL_DATE para interpretar calendário. Ano zero é possível no tipo LocalDate mas proibido no B01; por isso o teste explícito. LocalDate é imutável, representa data sem fuso/horário; isBefore compara cronologia. 2024-02-29 é válido, 2026-02-29 não; 2026-02-30 não é data real. Não usar relógio de sistema para o laboratório. O formato textual não é equivalente a um padrão de formatação Java literal YYYY-MM-DD: aqui a notação apenas descreve a estrutura.

Referências oficiais Java 8: [LocalDate](https://docs.oracle.com/javase/8/docs/api/java/time/LocalDate.html), [DateTimeFormatter](https://docs.oracle.com/javase/8/docs/api/java/time/format/DateTimeFormatter.html). A captura específica das exceções de conversão permite retornar resultado FORMATO; não capturar toda Exception para esconder falhas. A rejeição normal da regra de negócio usa enum Resultado, não exceção. A consulta atrasados recebe LocalDate já convertida e lança IllegalArgumentException se o chamador viola a pré-condição de referência; a interface deve validar isso antes de consultar.

## 3. Ordem determinística e operações

Definir prioridade quando várias falhas coexistem. Retirada: (1) formato de todos os IDs/datas, (2) ID de empréstimo usado, (3) leitor inexistente, (4) exemplar inexistente, (5) leitor inativo, (6) exemplar baixado, (7) exemplar ocupado, (8) prevista anterior à retirada, (9) retirada anterior ao último evento. Devolução: (1) formato, (2) empréstimo inexistente, (3) já devolvido, (4) devolução anterior à retirada, (5) cronologia global. Resultado OK significa condições satisfeitas. A ordem é escolha autoral, não regra universal. A precedência de estado antes da comparação de datas segue o planejamento.

Pseudocódigo completo suficiente:
```text
conferir retirada:
  converter IDs e datas; se falha retornar FORMATO
  verificar na ordem declarada ID livre, referências, estado e datas
  retornar primeiro motivo de rejeição ou OK
retirar:
  chamar conferir retirada novamente
  se resultado diferente de OK retornar sem mudança
  acrescentar evento com devolução ausente; retornar OK
conferir devolução:
  converter ID e data; verificar existência, ativo, ordem e cronologia
  retornar primeiro motivo ou OK
devolver:
  chamar conferir devolução novamente
  se resultado diferente de OK retornar sem mudança
  substituir evento pelo mesmo fato com devolução preenchida; retornar OK
consultar:
  exigir referência válida que cubra os eventos; derivar estado sem mutação
```
Conferir não autoriza alteração posterior automaticamente; a operação mutável revalida. Não há concorrência real, reserva de exemplar nem controle transacional de banco. Último evento é máximo das datas de retirada/devolução existentes (cada devolução não antecede retirada), não máxima data prevista. Rejeição não avança esse valor nem consome ID. Igualdade é permitida. Devolver não testa atividade do leitor ou situação do exemplar, conforme A.

## 4. Referência executável Java 8

O bloco integral abaixo é BibliotecaB01.java, console headless, sem dependências externas. O método main executa verificações didáticas; não constitui menu interativo nem interface pronta. Os métodos de conferência e operação permanecem separados. A solução escrita pode usar o pseudocódigo anterior e os rastros sem compilar. Em JDK 8, javac -encoding UTF-8 BibliotecaB01.java; em JDK moderno compatível, javac --release 8 -encoding UTF-8 BibliotecaB01.java. Em pasta nova, após sucesso, java BibliotecaB01. Não executar os dois perfis sobre as mesmas saídas. O CI usa alvo 8 em JDK moderno; não comprova JVM 8 real.

```java
import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public final class BibliotecaB01 {
    // Cadastro fixo: tipos distintos, fatos imutaveis.
    static final class Obra {
        final int id; final String titulo;
        Obra(int id, String titulo) { this.id = id; this.titulo = titulo; }
    }
    static final class Edicao {
        final int id, obra; final Integer ano; final String descricao;
        Edicao(int id, int obra, Integer ano, String descricao) {
            this.id = id; this.obra = obra; this.ano = ano; this.descricao = descricao;
        }
    }
    static final class Exemplar {
        final int id, edicao; final String patrimonio; final boolean emAcervo;
        Exemplar(int id, int edicao, String patrimonio, boolean emAcervo) {
            this.id = id; this.edicao = edicao; this.patrimonio = patrimonio;
            this.emAcervo = emAcervo;
        }
    }
    static final class Leitor {
        final int id; final String nome; final boolean ativo;
        Leitor(int id, String nome, boolean ativo) {
            this.id = id; this.nome = nome; this.ativo = ativo;
        }
    }
    static final class Emprestimo {
        final int id, leitor, exemplar;
        final LocalDate retirada, prevista, devolucao;
        Emprestimo(int id, int leitor, int exemplar, LocalDate retirada,
                   LocalDate prevista, LocalDate devolucao) {
            this.id = id; this.leitor = leitor; this.exemplar = exemplar;
            this.retirada = retirada; this.prevista = prevista; this.devolucao = devolucao;
        }
        boolean ativo() { return devolucao == null; }
        boolean atrasado(LocalDate ref) { return ativo() && prevista.isBefore(ref); }
        Emprestimo devolver(LocalDate dia) {
            return new Emprestimo(id, leitor, exemplar, retirada, prevista, dia);
        }
        public String toString() {
            return id + ":" + leitor + ":" + exemplar + ":" + retirada + ":"
                   + prevista + ":" + devolucao;
        }
    }

    enum Resultado {
        OK, FORMATO, ID_USADO, LEITOR_AUSENTE, EXEMPLAR_AUSENTE,
        EMPRESTIMO_AUSENTE, LEITOR_INATIVO, EXEMPLAR_BAIXADO,
        EXEMPLAR_OCUPADO, JA_DEVOLVIDO, ORDEM_DATAS, CRONOLOGIA
    }

    static Integer id(String texto) {
        if (texto == null || !texto.matches("[1-9][0-9]*")) return null;
        try { return Integer.valueOf(texto); }
        catch (NumberFormatException ex) { return null; }
    }
    static LocalDate data(String texto) {
        if (texto == null || !texto.matches("[0-9]{4}-[0-9]{2}-[0-9]{2}")) return null;
        try {
            LocalDate dia = LocalDate.parse(texto);
            return dia.getYear() >= 1 ? dia : null;
        } catch (DateTimeParseException ex) { return null; }
    }

    static final class Servico {
        private final Obra[] obras = {new Obra(1,"Atlas"), new Obra(2,"Atlas")};
        private final Edicao[] edicoes = {new Edicao(1,1,2020,"Primeira"),
            new Edicao(2,1,null,"Revisada"), new Edicao(3,2,2021,"Unica")};
        private final Exemplar[] exemplares = {new Exemplar(1,1,"P001",true),
            new Exemplar(2,1,"P002",true), new Exemplar(3,2,"P003",false),
            new Exemplar(4,3,"P004",true)};
        private final Leitor[] leitores = {new Leitor(1,"Leitor A",true),
            new Leitor(2,"Leitor B",false), new Leitor(3,"Leitor A",true)};
        private final List<Emprestimo> historico = new ArrayList<Emprestimo>();

        Servico() {
            // Fixture fixa, nao importador: cadastrada conforme A e B.
            historico.add(new Emprestimo(1,1,2,data("2026-06-01"),
                data("2026-06-09"),null));
            historico.add(new Emprestimo(2,2,1,data("2026-05-01"),
                data("2026-05-05"),data("2026-05-04")));
        }
        private Leitor leitor(int id) {
            for (Leitor l : leitores) if (l.id == id) return l;
            return null;
        }
        private Exemplar exemplar(int id) {
            for (Exemplar x : exemplares) if (x.id == id) return x;
            return null;
        }
        private Emprestimo emprestimo(int id) {
            for (Emprestimo e : historico) if (e.id == id) return e;
            return null;
        }
        private boolean ocupado(int id) {
            for (Emprestimo e : historico)
                if (e.exemplar == id && e.ativo()) return true;
            return false;
        }
        LocalDate ultimoEvento() {
            LocalDate ultimo = null;
            for (Emprestimo e : historico) {
                LocalDate dia = e.ativo() ? e.retirada : e.devolucao;
                if (ultimo == null || dia.isAfter(ultimo)) ultimo = dia;
            }
            return ultimo;
        }
        private boolean anteriorAoUltimo(LocalDate dia) {
            LocalDate ultimo = ultimoEvento();
            return ultimo != null && dia.isBefore(ultimo);
        }
        Resultado conferirRetirada(String i, String l, String x, String r, String p) {
            Integer ei = id(i), li = id(l), xi = id(x);
            LocalDate retirada = data(r), prevista = data(p);
            if (ei == null || li == null || xi == null || retirada == null || prevista == null)
                return Resultado.FORMATO;
            if (emprestimo(ei) != null) return Resultado.ID_USADO;
            Leitor leitor = leitor(li);
            if (leitor == null) return Resultado.LEITOR_AUSENTE;
            Exemplar exemplar = exemplar(xi);
            if (exemplar == null) return Resultado.EXEMPLAR_AUSENTE;
            if (!leitor.ativo) return Resultado.LEITOR_INATIVO;
            if (!exemplar.emAcervo) return Resultado.EXEMPLAR_BAIXADO;
            if (ocupado(xi)) return Resultado.EXEMPLAR_OCUPADO;
            if (prevista.isBefore(retirada)) return Resultado.ORDEM_DATAS;
            if (anteriorAoUltimo(retirada)) return Resultado.CRONOLOGIA;
            return Resultado.OK;
        }
        Resultado retirar(String i, String l, String x, String r, String p) {
            Resultado resultado = conferirRetirada(i,l,x,r,p);
            if (resultado != Resultado.OK) return resultado;
            historico.add(new Emprestimo(id(i),id(l),id(x),data(r),data(p),null));
            return Resultado.OK;
        }
        Resultado conferirDevolucao(String i, String d) {
            Integer ei = id(i); LocalDate dia = data(d);
            if (ei == null || dia == null) return Resultado.FORMATO;
            Emprestimo e = emprestimo(ei);
            if (e == null) return Resultado.EMPRESTIMO_AUSENTE;
            if (!e.ativo()) return Resultado.JA_DEVOLVIDO;
            if (dia.isBefore(e.retirada)) return Resultado.ORDEM_DATAS;
            if (anteriorAoUltimo(dia)) return Resultado.CRONOLOGIA;
            return Resultado.OK;
        }
        Resultado devolver(String i, String d) {
            Resultado resultado = conferirDevolucao(i,d);
            if (resultado != Resultado.OK) return resultado;
            Emprestimo e = emprestimo(id(i));
            historico.set(historico.indexOf(e), e.devolver(data(d)));
            return Resultado.OK;
        }
        boolean disponivel(int id) {
            Exemplar x = exemplar(id);
            return x != null && x.emAcervo && !ocupado(id);
        }
        List<Emprestimo> historico() {
            return Collections.unmodifiableList(new ArrayList<Emprestimo>(historico));
        }
        // Consultas atuais: referencia deve cobrir todos os eventos.
        int atrasados(LocalDate ref) {
            if (ref == null || ref.getYear() < 1 || ref.getYear() > 9999
                    || anteriorAoUltimo(ref))
                throw new IllegalArgumentException("Referencia invalida");
            int n = 0;
            for (Emprestimo e : historico) if (e.atrasado(ref)) n++;
            return n;
        }
        String resumo(LocalDate ref) {
            int livres = 0, ativos = 0;
            for (Exemplar x : exemplares) if (disponivel(x.id)) livres++;
            for (Emprestimo e : historico) if (e.ativo()) ativos++;
            return livres + "," + ativos + "," + atrasados(ref) + ","
                + (historico.size()-ativos);
        }
        String estado() {
            // Cadastro fixo imutavel; historico e ultimo evento determinam o estado variavel.
            return historico.toString() + "|" + ultimoEvento();
        }
    }

    private static int verificacoes;
    private static void conferir(boolean condicao) {
        if (!condicao) throw new AssertionError("Verificacao " + (verificacoes+1));
        verificacoes++;
    }
    private static void rejeitarRetirada(Servico s, Resultado esperado,
            String i,String l,String x,String r,String p) {
        String antes = s.estado();
        conferir(s.conferirRetirada(i,l,x,r,p) == esperado
            && s.retirar(i,l,x,r,p) == esperado && antes.equals(s.estado()));
    }
    private static void rejeitarDevolucao(Servico s, Resultado esperado,String i,String d) {
        String antes = s.estado();
        conferir(s.conferirDevolucao(i,d) == esperado
            && s.devolver(i,d) == esperado && antes.equals(s.estado()));
    }
    public static void main(String[] args) {
        String hoje = "2026-06-10", prazo = "2026-06-17";
        LocalDate ref = data(hoje);
        Servico s = new Servico();
        conferir("2,1,1,1".equals(s.resumo(ref)));
        conferir(s.obras[0].titulo.equals(s.obras[1].titulo)
            && s.obras[0].id != s.obras[1].id
            && s.leitores[0].nome.equals(s.leitores[2].nome));
        conferir(s.edicoes[1].ano == null && s.exemplares[2].emAcervo == false);
        conferir(id("2147483647") == Integer.MAX_VALUE && id("2147483648") == null);
        for (String invalido : new String[]{null,"","0","01","+1","-1"," 1","1 ","٣"})
            conferir(id(invalido) == null);
        conferir(data("2024-02-29") != null && data("2026-02-29") == null);
        for (String invalida : new String[]{null,"","2026-02-30","2026-6-10",
                "0000-01-01","+10000-01-01","2026-06-10 ","２０２６-06-10"})
            conferir(data(invalida) == null);
        conferir(data("0001-01-01") != null && data("9999-12-31") != null);
        rejeitarRetirada(s,Resultado.FORMATO,"03","3","1",hoje,prazo);
        rejeitarRetirada(s,Resultado.ID_USADO,"1","3","1",hoje,prazo);
        rejeitarRetirada(s,Resultado.LEITOR_AUSENTE,"3","9","1",hoje,prazo);
        rejeitarRetirada(s,Resultado.EXEMPLAR_AUSENTE,"3","3","9",hoje,prazo);
        rejeitarRetirada(s,Resultado.LEITOR_INATIVO,"3","2","4",hoje,prazo);
        rejeitarRetirada(s,Resultado.EXEMPLAR_BAIXADO,"3","1","3",hoje,prazo);
        rejeitarRetirada(s,Resultado.EXEMPLAR_OCUPADO,"3","3","2",hoje,prazo);
        rejeitarRetirada(s,Resultado.ORDEM_DATAS,"3","3","1",hoje,"2026-06-09");
        rejeitarRetirada(s,Resultado.CRONOLOGIA,"3","3","1","2026-05-31",prazo);
        rejeitarRetirada(s,Resultado.FORMATO,"3","3","1","2026-02-30",prazo);
        rejeitarDevolucao(s,Resultado.FORMATO,"01",hoje);
        rejeitarDevolucao(s,Resultado.EMPRESTIMO_AUSENTE,"9",hoje);
        rejeitarDevolucao(s,Resultado.JA_DEVOLVIDO,"2",hoje);
        rejeitarDevolucao(s,Resultado.ORDEM_DATAS,"1","2026-05-31");
        String antes = s.estado();
        conferir(s.conferirRetirada("3","3","1",hoje,prazo) == Resultado.OK
            && antes.equals(s.estado()));
        conferir(s.retirar("3","3","1",hoje,prazo) == Resultado.OK
            && "1,2,1,1".equals(s.resumo(ref)));
        rejeitarRetirada(s,Resultado.EXEMPLAR_OCUPADO,"4","1","1",hoje,prazo);
        rejeitarDevolucao(s,Resultado.CRONOLOGIA,"1","2026-06-09");
        List<Emprestimo> foto = s.historico();
        conferir(s.devolver("1",hoje) == Resultado.OK
            && "2,1,0,2".equals(s.resumo(ref)));
        conferir(foto.get(0).ativo() && s.historico().get(0).devolucao.equals(ref)
            && s.historico().get(0).retirada.equals(data("2026-06-01"))
            && s.historico().get(0).prevista.equals(data("2026-06-09"))
            && s.historico().get(0).id == 1 && s.historico().get(0).leitor == 1
            && s.historico().get(0).exemplar == 2);
        conferir(s.retirar("4","1","2",hoje,hoje) == Resultado.OK
            && "1,2,0,2".equals(s.resumo(ref)));
        conferir(s.devolver("4",hoje) == Resultado.OK
            && "2,1,0,3".equals(s.resumo(ref)));
        conferir(s.retirar("5","1","2",hoje,prazo) == Resultado.OK
            && "1,2,0,3".equals(s.resumo(ref)));
        conferir(s.historico().size() == 5 && s.disponivel(4)
            && !s.disponivel(1) && !s.disponivel(2) && !s.disponivel(3));
        conferir(s.historico().get(3).leitor == s.historico().get(4).leitor
            && s.historico().get(3).exemplar == s.historico().get(4).exemplar
            && s.historico().get(3).id != s.historico().get(4).id);
        conferir(s.atrasados(data("2026-06-17")) == 0
            && s.atrasados(data("2026-06-18")) == 2);
        boolean bloqueado = false;
        try { s.historico().clear(); }
        catch (UnsupportedOperationException ex) { bloqueado = true; }
        conferir(bloqueado && s.historico().size() == 5);
        boolean refInvalida = false;
        try { s.atrasados(data("2026-06-09")); }
        catch (IllegalArgumentException ex) { refInvalida = true; }
        conferir(refInvalida);
        if (verificacoes != 51) throw new AssertionError("Inventario " + verificacoes);
        System.out.println("51 verificacoes B01 aprovadas");
    }
}
```
As classes internas servem à organização do exemplo único, não são uma exigência de arquitetura. O validador existente registra a classe pública e o main; classes internas são compiladas no mesmo fonte. O inventário de testes e a saída esperada são conferidos no CI. Não duplicar fonte nas próximas unidades. O código não implementa importação, CRUD, alteração cadastral, persistência, GUI ou concorrência. O relatório de E poderá usar a especificação das consultas por IDs, sem presumir que esta API já expõe todos os dados necessários à interface.

## 5. Rastros e encapsulamento

Recuperar S0–S6 de A. Resultado resumo tem ordem livres, ativos, atrasados, encerrados. Referência 2026-06-10. S0=2,1,1,1; S1=1,2,1,1; S2=1,2,1,1; S3=2,1,0,2; S4=1,2,0,2; S5=2,1,0,3; S6=1,2,0,3. S2 rejeita E4 por X1 ocupado; E4 pode ser utilizado depois em S4. E1/E4/E5 têm par repetido e IDs distintos. Igualdade da prevista com referência não configura atraso. Em S6, referência 17/06 produz zero atrasados; 18/06 produz dois. Não somar atrasados a ativos como categoria distinta.

Exemplo: conferir E3 L3/X1 com datas válidas retorna OK sem criar evento. Retirar verifica novamente e acrescenta o evento. Ao devolver E1, histórico mantém id 1, leitor 1, exemplar 2, retirada 01/06, prevista 09/06; apenas devolução 10/06 é preenchida. A fotografia anterior conserva referência ao objeto imutável antigo. A lista nova de consulta não permite clear. Isso protege estado variável de alteração acidental pelo consumidor, mas não constitui isolamento concorrente. O cadastro fixo e suas classes não são APIs de importação.

Para testar rejeição, comparar resultado e fotografia do estado antes/depois, não apenas contar registros. O método estado representa todos os campos do histórico e último evento; os cadastros são fixos e imutáveis. Comparação textual aqui é oráculo didático restrito aos campos representados, não serialização persistente. Verificar também sucesso e transições. Não confundir snapshot em memória com backup.

## 6. Laboratório e critérios de aceitação

A matriz abaixo organiza os grupos de verificações do fonte. Cada chamada conferir corresponde a uma verificação agrupada; expressões compostas podem testar vários fatos. Não contar como testes independentes todas as subexpressões ou chamadas de operação.

| Grupo | Cobertura prevista |
|---|---|
| C-T01 | fixture inicial e identidades repetidas, ausência de ano, baixa |
| C-T02 | faixa int e nove entradas de ID inválidas |
| C-T03 | bissexto, oito datas inválidas e limites de ano |
| C-T04 | dez rejeições de retirada: formato, ID usado, referências, estado, ordem e cronologia |
| C-T05 | quatro rejeições iniciais de devolução |
| C-T06 | conferência sem efeito, retirada E3 e rejeição E4 |
| C-T07 | devolução fora da cronologia, devolução E1 e preservação dos campos |
| C-T08 | retirada/devolução E4 e retirada E5 no mesmo dia |
| C-T09 | histórico final, disponibilidade, repetição legítima do par |
| C-T10 | atraso estrito, fotografia não modificável e referência inválida |

São grupos de cobertura, não dez novos testes de banco. O programa exige 51 verificações agrupadas e stdout 51 verificacoes B01 aprovadas; status 0 e stderr vazio quando tudo passa. Qualquer divergência lança AssertionError. O CI ainda deve comprovar o resultado. Os 12 cenários A e 18 B incluem conjuntos iniciais hipotéticos inválidos; este código não é importador e não executa todos esses cenários. A fixture fixa foi construída conforme A/B. Testes independentes podem criar novo Servico; a sequência utiliza o mesmo. Não alterar cadastro privado para forçar caso fora do contrato obrigatório.

Entrega: pseudocódigo, ordem de rejeição, tabela de objetos/atributos, rastro S0–S6, casos de formato/calendário, testes de rejeição sem efeito e revisão de limites. Oito critérios: identidade por ID; dados e serviço separados; formato/domínio; prioridade de validação; nenhuma mutação em conferência/rejeição; preservação de histórico; estados derivados e datas; evidências e limites. Prática opcional com mesma pontuação possível. Não exigir execução externa, instalação, GUI ou SQL.

## 7. Atividades de aplicação

### C1. Responsabilidades
Qual componente verifica R8?
Pista: Regra entre eventos.
Solução: Serviço de domínio, não apenas botão ou objeto isolado.

### C2. Identidade
Índice da lista equivale a ID?
Pista: Busca por atributo.
Solução: Não; ID identifica evento independentemente da posição.

### C3. Referência
Atribuir referência Java cria cópia do objeto?
Pista: Aula 303.
Solução: Não; copia o valor da referência.

### C4. Formato
ID 01 deve ser convertido e aceito?
Pista: P03.
Solução: Não; formato não canônico.

### C5. Faixa
2147483648 é aceito como ID int?
Pista: Limite.
Solução: Não; fora da faixa.

### C6. Calendário
2026-02-29 atende P04?
Pista: Ano não bissexto.
Solução: Não.

### C7. Ano
LocalDate aceita ano zero; B01 aceita?
Pista: Política adicional.
Solução: Não; verificar ano positivo.

### C8. Prioridade
ID inválido e leitor inexistente, qual resultado?
Pista: Primeira etapa.
Solução: FORMATO.

### C9. Estado
ID novo e exemplar ocupado, resultado?
Pista: R8.
Solução: EXEMPLAR_OCUPADO se demais anteriores válidos.

### C10. Conferência
Conferir OK acrescenta empréstimo?
Pista: Método sem efeito.
Solução: Não.

### C11. Revalidação
Após conferência OK, deve retirar sem conferir novamente?
Pista: Estado pode mudar.
Solução: Não; revalidar na operação.

### C12. Cronologia
Data prevista máxima determina último evento?
Pista: Fato versus previsão.
Solução: Não; máximo das retiradas/devoluções.

### C13. Rejeição
Uma retirada rejeitada consome ID?
Pista: P06.
Solução: Não.

### C14. Devolução
Devolver evento ativo cria novo ID?
Pista: Preservação.
Solução: Não; manter ID e fatos, preencher devolução.

### C15. Fotografia
Uma lista não modificável com objetos mutáveis seria suficiente?
Pista: Encapsulamento profundo.
Solução: Não; elementos poderiam mudar. Aqui são imutáveis.

### C16. Atraso
Em S6, referência 17/06 produz quantos atrasados?
Pista: Anterior estrita.
Solução: Zero.

### C17. Teste
Status de rejeição correto basta para garantir ausência de mutação?
Pista: Comparar estado.
Solução: Não; conferir antes/depois.

### C18. Escopo
O exemplo fixo prova que importação de qualquer conjunto inválido é rejeitada?
Pista: Fixture versus importador.
Solução: Não; importação não implementada.

## 8. Síntese e continuidade

A lógica escolhe e valida operações; objetos representam fatos; o serviço protege invariantes entre registros. O resultado de conferência é uma previsão do estado atual, não autorização irrevogável. Formato textual, validade de calendário e cronologia de domínio são condições diferentes. Rejeição preserva estado, devolução preserva identidade e fatos históricos, e consultas não alteram registros.

Em D, projetaremos interface e eventos sobre as operações de conferência e mutação, sem copiar regras para os botões. Esboços e tabelas são suficientes. O fonte Java 8 é referência headless condicionada à aprovação do CI, não comprovação de Swing interno, persistência ou concorrência. Revisão futura Java/Swing e teste em JVM 8 real permanecem pendentes.

## Registro editorial

Reconsultados capítulos pertinentes de [204](../../modules/aula204.json), [205](../../modules/aula205.json), [303](../../modules/aula303.json), [307](../../modules/aula307.json), [608](../../modules/aula608.json) e [612](../../modules/aula612.json). Documentação oficial Java 8 LocalDate e DateTimeFormatter consultada; apostilas originais não reabertas. Fonte completo BibliotecaB01, ordem de validação, pseudocódigo e verificações autorais. Fixture fixa, não importador; CI pendente. Nenhuma execução em JVM 8 real, GUI, banco, persistência ou concorrência declarada. Java 8 curricular, contrato B01, manifestos distribuídos, runtime, banco transversal e revisão futura Java/Swing preservados.
