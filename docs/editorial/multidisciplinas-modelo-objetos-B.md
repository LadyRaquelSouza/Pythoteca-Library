# Do modelo aos objetos — B. Identidade e referências

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas603,303,607 e unidade A. Etapa 5 do percurso; entrega escrita suficiente, Java opcional.

## Objetivos

- Distinguir identidade de negócio, identidade de objeto e referência.
- Interpretar aliases, new, null, == e equals de String.
- Explicar chaves candidatas, primárias, alternativas e estrangeiras.
- Introduzir coleções e busca por identificador em um registro canônico.
- Preservar unicidade e independência dos cadastros.

## 1. Recuperação: identificar não é descrever

603 distingue domínio, obrigatoriedade e identificadores; 303 ensina classes, referências, métodos e encapsulamento; 607 trata superchaves, chaves e referências relacionais. O registro canônico em memória é aprofundamento autoral. A unidade A estabeleceu os domínios individuais de M01.

Duas ocorrências de Equipamento com descrição Notebook podem ter códigos patrimoniais diferentes. A descrição não identifica por si só. Um identificador deve distinguir ocorrências em todos os estados admitidos, não apenas na amostra atual. Alterar uma descrição não significa necessariamente criar nova identidade. Em M01, IDs positivos são imutáveis, únicos dentro de cada categoria; nomes podem repetir.

## 2. Identidade de objeto e aliases

Java cria uma instância com new quando a construção termina normalmente. Uma variável de tipo de classe guarda uma referência ou null, não uma cópia integral do objeto. A atribuição b=a copia o valor da referência. Dois nomes podem acessar o mesmo objeto: isso é alias.

Exemplo de rastreamento, supondo a classe Participante de A disponível:

```java
Participante a = new Participante(1, "Lia");
Participante b = a;
Participante c = new Participante(1, "Lia");
Participante d = new Participante(2, "Lia");
```

```text
a ──┐
    ├──► objeto X: id=1, nome=Lia
b ──┘
c ─────► objeto Y: id=1, nome=Lia
d ─────► objeto Z: id=2, nome=Lia
```

Há quatro variáveis e três objetos Participante. X e Y são objetos distintos que representam a mesma identidade de negócio sob o contrato M01, se ambos se referem ao mesmo domínio de cadastro. Z representa outra identidade. O diagrama não indica endereços físicos. A identidade de objeto não deve ser usada como identificador persistente. Referências podem deixar de apontar para um objeto; isso não é exclusão de uma ocorrência do banco.

## 3. Comparações e ausência

| Expressão | Resultado | Motivo |
|---|---|---|
| a == b | true | mesma referência |
| a == c | false | instâncias distintas |
| a.id() == c.id() | true | inteiros iguais |
| a.id() == d.id() | false | IDs distintos |
| a.nome().equals(d.nome()) | true | conteúdo textual igual |

== entre referências compatíveis compara se apontam ao mesmo objeto ou se ambas são null. Entre int, compara valores. equals é método cuja semântica depende da classe: String compara conteúdo, Object por padrão compara identidade; não pressupor que Participante implemente igualdade por ID. Não é necessário sobrescrever equals/hashCode nesta trilha. Para comparar identidades de negócio, compare IDs dentro da mesma categoria e contexto.

null indica ausência de referência. Não é objeto vazio, zero ou string vazia. Se busca retorna null, testar antes de acessar membros: p != null && p.id() == 1. Curto-circuito evita chamada sobre null. SQL NULL tem semântica própria; não transportar automaticamente == ou regras de Java para consultas SQL.

## 4. Chaves e referências relacionais

607 define superchave como conjunto de atributos que identifica uma tupla; chave candidata é superchave mínima por inclusão. Se id identifica Participante, (id,nome) é superchave não mínima. Nome não é candidato porque pode repetir. Uma chave candidata pode ser composta, como (predio,numero) para salas quando números se repetem entre prédios. Não precisa concatenar valores.

A PK é a candidata escolhida; as demais candidatas são alternativas. Em SQL, PK exige unicidade e ausência de NULL. UNIQUE sozinho não garante obrigatoriedade. Chave substituta é criada para identificação, sem significado de negócio necessário; uma chave natural utiliza atributos já significativos. Nenhuma escolha elimina outras regras de unicidade.

FK referencia chave admissível de outra relação ou da própria relação. Em Funcionario(id_funcionario,id_setor), vários funcionários podem referenciar o mesmo setor. Uma referência Java permite acessar objeto; não é FK e não garante por si só que o objeto pertença ao cadastro correto. Uma FK relaciona valores segundo restrições do esquema; não é ponteiro de memória. A FK também não implica unicidade na direção inversa.

## 5. Coleções e registro canônico

Uma ArrayList é coleção ordenada de elementos que pode crescer ou diminuir. ArrayList<Participante> limita o tipo dos elementos em código Java tipado, mas não impede duplicidade, null ou regra de negócio inválida. add acrescenta; size informa quantidade; o laço for-each percorre elementos. Para buscar ID, comparar cada objeto até encontrar; retornar null se não houver. A lista não é tabela relacional nem garante persistência.

No M01, o registro mantém uma instância cadastrada por ID dentro de cada categoria. Chamamos essa instância de canônica no contexto do registro. Uma nova construção fora do registro não se torna cadastrada automaticamente. A associação futura recuperará objetos cadastrados por IDs, não aceitará objetos arbitrários com mesmo ID. Usar lista privada e método de cadastro que verifica domínio e duplicidade antes de acrescentar.

Exemplo de rastreamento: cadastro vazio; cadastrar (1,Lia) aceita; cadastrar (2,Lia) aceita; cadastrar (1,Nilo) rejeita; buscar 1 retorna objeto inicialmente cadastrado; buscar 3 retorna null. Cada Cadastro possui sua própria coleção, não static.

## 6. Exemplo Java opcional

Salvar IdentidadeM01.java. O exemplo é recorte de participantes; projetos terão registro separado no projeto final. As classes internas static apenas agrupam o exemplo em um arquivo; seus campos continuam de instância. O método cadastrar retorna booleano para aceitação; não diferencia motivo nesta versão. A lista não é exposta.

```java
import java.util.ArrayList;

public class IdentidadeM01 {
    static class Participante {
        private final int id;
        private final String nome;
        Participante(int id, String nome) {
            if (id <= 0 || nome == null || nome.trim().isEmpty())
                throw new IllegalArgumentException("Participante invalido");
            this.id = id;
            this.nome = nome.trim();
        }
        int id() { return id; }
        String nome() { return nome; }
    }
    static class Cadastro {
        private final ArrayList<Participante> pessoas = new ArrayList<>();
        Participante buscar(int id) {
            for (Participante p : pessoas) {
                if (p.id() == id) return p;
            }
            return null;
        }
        boolean cadastrar(int id, String nome) {
            if (id <= 0 || nome == null || nome.trim().isEmpty()
                    || buscar(id) != null) return false;
            pessoas.add(new Participante(id, nome));
            return true;
        }
        int tamanho() { return pessoas.size(); }
    }
    static int testes;
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError();
        testes++;
    }
    public static void main(String[] args) {
        Cadastro a = new Cadastro();
        Cadastro b = new Cadastro();
        conferir(a.cadastrar(1, "Lia"));
        conferir(a.cadastrar(2, " Lia "));
        Participante p = a.buscar(1);
        conferir(p != null);
        conferir(a.buscar(1) == p);
        conferir(a.buscar(2) != p);
        conferir(a.buscar(2).nome().equals(p.nome()));
        Participante externo = new Participante(1, "Lia");
        conferir(externo != p);
        conferir(externo.id() == p.id());
        conferir(!a.cadastrar(1, "Nilo"));
        conferir(a.buscar(1) == p && p.nome().equals("Lia"));
        conferir(!a.cadastrar(0, "Nilo"));
        conferir(!a.cadastrar(3, null));
        conferir(!a.cadastrar(3, " "));
        conferir(a.buscar(3) == null);
        conferir(a.tamanho() == 2);
        conferir(b.tamanho() == 0 && b.buscar(1) == null);
        conferir(b.cadastrar(1, "Nilo"));
        conferir(b.buscar(1) != p);
        conferir(a.tamanho() == 2 && b.tamanho() == 1);
        System.out.println(testes + " verificacoes aprovadas");
    }
}
```

O operador <> na criação da coleção permite inferir o argumento de tipo; o for-each atribui a cada iteração a referência de um elemento à variável local p. final na referência pessoas não torna a lista imutável; a privacidade e os métodos de acesso controlam as modificações. O exemplo usa construtor e validação antecipada redundante para retornar false em vez de lançar exceção no cadastro; em projeto maior, pode-se centralizar a validação. São 19 verificações previstas, não declaradas executadas. Compilar com javac -encoding UTF-8 IdentidadeM01.java e executar java IdentidadeM01; em JDK moderno compatível, acrescentar --release 8. Sem banco ou interface.

## 7. Atividades de aplicação

### B1. Identidade
Dois participantes chamados Lia, IDs 1 e 2, são a mesma ocorrência?
Pista: identidade não é descrição.
Solução: não; os IDs distinguem ocorrências.

### B2. Alias
a recebe new Participante(1,"Lia"); b recebe a. Quantos objetos Participante?
Pista: atribuição não copia objeto.
Solução: um objeto e duas referências.

### B3. Construção independente
a e b recebem new Participante(1,"Lia") separadamente. a==b?
Pista: cada new cria instância.
Solução: false, embora IDs coincidam.

### B4. Conteúdo
Como comparar dois nomes String pelo conteúdo?
Pista: método em vez de identidade.
Solução: equals, verificando null quando necessário.

### B5. Ausência
buscar(3) retorna null. Pode chamar id() diretamente?
Pista: não há objeto.
Solução: não; verificar null primeiro.

### B6. Curto-circuito
Por que p!=null && p.id()==1 é seguro quando p é null?
Pista: segundo operando dispensado.
Solução: a primeira condição falsa impede avaliar p.id().

### B7. Superchave
Se id é único, (id,nome) é candidata?
Pista: minimalidade por inclusão.
Solução: não; é superchave não mínima.

### B8. Chave composta
Salas A/12 e B/12 podem coexistir quando a chave é (predio,numero)?
Pista: unicidade do par.
Solução: sim; o número sozinho não identifica.

### B9. Chave estrangeira
Dois funcionários podem referenciar o mesmo setor?
Pista: FK não implica UNIQUE.
Solução: sim, se a regra permite muitos funcionários por setor.

### B10. Referência versus FK
Uma referência Java garante que o objeto está no cadastro oficial?
Pista: objeto externo pode ter mesmo ID.
Solução: não; verificar pertencimento ao registro.

### B11. Coleção
ArrayList<Participante> impede automaticamente IDs repetidos?
Pista: tipo não é restrição de negócio.
Solução: não; método de cadastro verifica duplicidade.

### B12. Busca
Lista com IDs 2,5,8. buscar(5) deve devolver índice ou objeto neste contrato?
Pista: assinatura retorna Participante.
Solução: objeto cadastrado de ID 5.

### B13. Duplicidade
Cadastrar (1,Lia), depois (1,Nilo). Qual estado?
Pista: rejeitar antes de alterar.
Solução: um participante, ID 1 e nome Lia.

### B14. Isolamento
Dois cadastros novos. A aceita ID 1. B pode aceitar ID 1?
Pista: registros independentes.
Solução: sim; unicidade é interna ao contexto de cadastro.

### B15. Objeto canônico
Um objeto externo com ID 1 deve substituir automaticamente o cadastrado?
Pista: cadastro controla a identidade.
Solução: não; recuperar o objeto cadastrado pelo ID e aplicar operações previstas.

### B16. Categorias
Participante ID 2 e Projeto ID 2 conflitam?
Pista: categoria de identidade.
Solução: não; são registros de tipos diferentes.

## 8. Síntese e continuidade

Identidade de negócio, referência e chave possuem funções distintas. A coleção é mecanismo de representação, e o registro protege unicidade e pertencimento. C abordará cardinalidades e associações sem exigir chaves relacionais como pré-requisito; D combinará as duas unidades para representar vínculos. Não há persistência ou exigência de execução Java.

## Registro editorial

Reconsultados integralmente os capítulos pertinentes de [603](../../modules/aula603.json), [303](../../modules/aula303.json) e todos os capítulos de [607](../../modules/aula607.json). Apostilas originais não reabertas. Código, exemplos e exercícios autorais. Conferência JavaScript: 96 comparações amostrais de busca e permissão de cadastro, oito subconjuntos de IDs 1–3 e seis IDs consultados. Não testa referências Java, validação de texto ou implementação compilada. Exemplo Java ainda não executado; 19 verificações previstas. Manifestos, runtime e banco transversal preservados. CI pendente.

Auditoria corrigida: IdentidadeM01 anunciou 19 verificações aprovadas. Fontes extraídos diretamente dos blocos no [CI 46724744024](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46724744024), OpenJDK 21.0.13.1, alvo 8. Registro anterior de execução local não é evidência recuperável. Sem JVM 8 real ou SGBD; ver [relatório](multidisciplinas-validacao-java.md).
