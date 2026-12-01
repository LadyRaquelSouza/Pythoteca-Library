# Do modelo aos objetos — A. Entidades, classes e instâncias

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas603 e 303. Etapa 4 do percurso. Nenhuma Multidisciplina anterior exigida. Entrega escrita suficiente; Java opcional.

## Objetivos

- Distinguir entidade, ocorrência, classe, instância, atributo e valor.
- Escolher representações conforme significado e domínio.
- Identificar dados compostos, multivalorados e derivados.
- Relacionar construtores, campos e métodos a regras de domínio.
- Reconhecer classes que não representam entidades de negócio.

## 1. Recuperação: dois modelos, duas finalidades

603 descreve entidades e ocorrências, atributos, domínios e identificadores. 303 descreve classes, objetos, referências, construtores e encapsulamento. A comparação sistemática entre modelos é aprofundamento autoral. No recorte acadêmico, Equipamento representa o tipo de elemento relevante; EQ07, projetor portátil, é uma ocorrência. A entidade conceitual não é uma tabela pronta. Uma classe Java declara um tipo e seus membros; uma instância é um objeto concreto daquele tipo.

Um modelo conceitual procura descrever fatos e regras relevantes. Um modelo de objetos precisa também decidir como representar valores e realizar operações. Não se deve transformar cada caixa de um diagrama automaticamente em uma classe ou tabela. Uma classe de serviço pode organizar operações sobre muitas entidades, enquanto uma classe de valor pode representar parte de um atributo.

## 2. Entidade, ocorrência, classe e instância

No cenário autoral M01, uma oficina organiza projetos de estudo fictícios. Participante e Projeto são tipos de elementos relevantes. P1 e P2 serão abreviações de participantes de IDs inteiros 1 e 2; J1 e J2 serão projetos de IDs 1 e 2. Os prefixos são notação de leitura, não partes do identificador numérico.

| Conceito | Exemplo | Significado |
|---|---|---|
| Entidade | Participante | Tipo de elemento do domínio |
| Ocorrência | P1, Lia | Participante específico |
| Atributo | nome | Propriedade relevante |
| Valor | Lia | Conteúdo de uma propriedade |
| Classe | Participante em Java | Definição de tipo e membros |
| Instância | objeto criado com new | Representação concreta em memória |

Duas ocorrências podem ter o mesmo nome. O contrato M01 utiliza ID inteiro positivo para distingui-las dentro da categoria. A regra de identificação não depende de aparência. Java permite criar duas instâncias com os mesmos valores; somente um registro que controle o conjunto poderá impedir duplicidades de identificação. B aprofundará essa diferença; aqui não precisamos formalizar chaves relacionais.

## 3. Atributos, campos e métodos

603 distingue atributos simples, compostos, multivalorados e derivados. A classificação depende do propósito do modelo: uma data pode ser tratada como valor único mesmo que sua exibição tenha dia, mês e ano.

| Categoria | Exemplo fictício | Alternativa em objetos |
|---|---|---|
| Simples | nome de participante | String |
| Composto | endereço dividido em partes | Campos separados ou objeto de valor |
| Multivalorado | meios de contato de fornecedor | Coleção de valores ou objetos |
| Derivado | vagas restantes de um projeto | Método que calcula a partir de capacidade e ocupação |

Endereço e contatos são exemplos gerais, não requisitos de M01. Não adicionar dados pessoais sem finalidade. Uma coleção agrupa valores; sua sintaxe Java será ensinada em B. O método de vagas depende da quantidade real de participações, que será introduzida em C e D. Não armazenar automaticamente um segundo contador que possa divergir dos vínculos.

Uma classe pode possuir métodos que não correspondem a atributos. Por exemplo, reservar uma vaga é uma operação, não uma propriedade estática de Projeto. Um JTextField pode representar um campo visual sem ser a entidade que recebe o dado. Um formulário pode apresentar várias entidades simultaneamente.

## 4. Domínio, tipo, formato e identificação

O tipo int permite valores que M01 não admite. O domínio de capacidade de Projeto é o conjunto {1,2,3}; o domínio de id é inteiro positivo representável no modelo Java. Nome e título são obrigatórios e não vazios após trim. O método trim remove caracteres das extremidades até U+0020; não é uma normalização universal de espaços Unicode. O contrato é deliberadamente restrito a esse tratamento. Não confundir ausência (null) com string vazia. Nome repetido é válido.

Dicionário parcial de dados M01:

| Elemento | Significado | Domínio | Regra |
|---|---|---|---|
| Participante.id | Identidade de negócio | inteiro positivo | obrigatório, único na categoria |
| Participante.nome | nome de cadastro fictício | texto não vazio após trim | obrigatório, pode repetir |
| Projeto.id | Identidade de negócio | inteiro positivo | obrigatório, único na categoria |
| Projeto.titulo | título de estudo | texto não vazio após trim | obrigatório, pode repetir |
| Projeto.capacidade | máximo de vínculos atuais | inteiro 1–3 | obrigatório |

O mesmo número 1 pode identificar um participante e um projeto, pois são categorias diferentes. Os identificadores são imutáveis nesta versão. As regras de unicidade sobre conjuntos serão implementadas em unidades posteriores. Uma classe isolada pode validar o domínio dos seus próprios campos, mas não sabe automaticamente quais IDs já foram cadastrados.

## 5. Construtores e encapsulamento

303 apresenta construtor com nome da classe e sem tipo de retorno; this permite distinguir campo de parâmetro. private restringe acesso direto aos campos. final em campo de tipo primitivo impede nova atribuição após inicialização; em referência impede reatribuir a referência, não torna qualquer objeto referido imutável. String é imutável; por isso campos finais int/String são adequados neste exemplo. Não confundir ausência de setter com validação automática.

Exemplo Java opcional, completo em DemonstracaoM01.java. A classe pública contém duas classes estáticas internas somente para reunir o exemplo em um arquivo; static aqui não torna seus campos de instância compartilhados. IllegalArgumentException indica argumento rejeitado; o teste captura especificamente essa exceção. A construção válida não cadastra automaticamente o objeto.

```java
public class DemonstracaoM01 {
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
    static class Projeto {
        private final int id, capacidade;
        private final String titulo;
        Projeto(int id, String titulo, int capacidade) {
            if (id <= 0 || titulo == null || titulo.trim().isEmpty()
                    || capacidade < 1 || capacidade > 3)
                throw new IllegalArgumentException("Projeto invalido");
            this.id = id;
            this.titulo = titulo.trim();
            this.capacidade = capacidade;
        }
        int id() { return id; }
        String titulo() { return titulo; }
        int capacidade() { return capacidade; }
    }
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError();
    }
    public static void main(String[] args) {
        Participante a = new Participante(1, " Lia ");
        Participante b = new Participante(2, "Lia");
        Projeto j = new Projeto(1, "Oficina", 2);
        conferir(a.id() == 1);
        conferir(b.id() == 2);
        conferir(a.nome().equals("Lia"));
        conferir(b.nome().equals("Lia"));
        conferir(j.id() == 1);
        conferir(j.titulo().equals("Oficina"));
        conferir(j.capacidade() == 2);
        boolean rejeitou = false;
        try { new Projeto(2, "Oficina", 4); }
        catch (IllegalArgumentException e) { rejeitou = true; }
        conferir(rejeitou);
        System.out.println("Exemplo concluido");
    }
}
```

O curto-circuito de || impede chamada trim sobre null quando a condição anterior já é verdadeira. equals de String compara conteúdo; B aprofundará igualdade. O método conferir lança AssertionError se a previsão falhar. O teste contém oito verificações previstas; não afirmar aprovação sem executar. Compilar em JDK 8 com javac -encoding UTF-8 DemonstracaoM01.java; executar java DemonstracaoM01. Em JDK moderno que suporte o alvo, acrescentar --release 8. As classes de exemplo são distintas das classes finais do projeto.

## 6. Rastrear representações e responsabilidades

| Construção | Resultado esperado |
|---|---|
| Participante(1," Lia ") | id 1, nome Lia |
| Participante(2,"Lia") | id 2, nome Lia |
| Projeto(1,"Oficina",2) | projeto válido, capacidade 2 |
| Projeto(2,"Oficina",4) | argumento rejeitado |
| Participante(0,"Nilo") | argumento rejeitado |
| Projeto(3," ",1) | argumento rejeitado |

Nenhuma dessas construções isoladas registra participações. O futuro CadastroOficina será uma classe que organiza objetos e regras de conjunto. Não precisa corresponder a uma entidade conceitual nem a uma tabela própria. A classe Participacao representará um vínculo com função; não atribuir uma função global a Participante antes de estudar D.

Pista para decidir se um conceito merece classe ou entidade: pergunte quais fatos precisam ser preservados, se possuem identidade relevante, quais operações existem e como o conjunto será consultado. Não partir de uma caixa de interface ou nome de variável. A decisão pode mudar conforme requisitos, não por regra fixa de conversão.

## 7. Atividades de aplicação

### A1. Conceitos
Diferencie entidade Equipamento e ocorrência EQ07.
Pista: tipo versus elemento específico.
Solução: Equipamento descreve o tipo; EQ07 identifica uma ocorrência.

### A2. Classe e instância
O que new Participante(1,"Lia") cria?
Pista: definição versus objeto concreto.
Solução: uma instância da classe Participante, se a construção terminar normalmente.

### A3. Atributo e valor
nome e Lia representam a mesma coisa?
Pista: propriedade versus conteúdo.
Solução: não; nome é atributo, Lia é valor.

### A4. Nomes repetidos
P1 e P2 possuem nome Lia. São necessariamente a mesma ocorrência?
Pista: regra de identificação.
Solução: não; IDs distintos identificam participantes distintos.

### A5. Domínio
Capacidade int com valor 4 é válida no M01?
Pista: tipo mais amplo que domínio.
Solução: não; apenas 1,2,3 são admitidos.

### A6. Ausência
Nome null e nome "" são iguais?
Pista: referência ausente versus texto existente.
Solução: não, embora ambos sejam rejeitados pelo contrato.

### A7. Normalização
Qual nome resulta de " Lia "?
Pista: trim.
Solução: Lia, sem os espaços das extremidades.

### A8. Atributo composto
Um endereço com logradouro, número e bairro precisa sempre de três classes?
Pista: finalidade do modelo.
Solução: não; pode ser objeto de valor ou campos, conforme requisitos.

### A9. Multivalorado
Fornecedor com dois telefones tem atributo composto ou multivalorado?
Pista: quantidade de valores, não partes.
Solução: multivalorado no recorte de telefones tratados como valores individuais.

### A10. Derivado
Projeto capacidade 3 e ocupação 2. Quantas vagas?
Pista: diferença.
Solução: 1; calcular a partir de fatos de origem evita redundância.

### A11. Construtor
Qual a função de this.id = id?
Pista: distinguir campo e parâmetro.
Solução: atribuir ao campo da instância o valor recebido pelo parâmetro.

### A12. Encapsulamento
private final int id garante unicidade entre todos os objetos?
Pista: propriedade individual versus regra do conjunto.
Solução: não; impede alterações externas diretas e reatribuição do campo, não duplicidade de IDs.

### A13. Categorias
Participante ID 1 e Projeto ID 1 violam unicidade?
Pista: categoria da identidade.
Solução: não no contrato M01.

### A14. Classe sem entidade
CadastroOficina deve necessariamente virar tabela CadastroOficina?
Pista: responsabilidade de serviço.
Solução: não; classe pode organizar operações sem representar uma entidade persistente.

### A15. Interface
Um JTextField chamado txtNome determina que nome é uma entidade?
Pista: componente visual versus fato do domínio.
Solução: não; campo visual recebe texto, modelo define seu significado.

## 8. Síntese e continuidade

Entidade e classe não são equivalentes automáticos; ocorrência e instância se relacionam conforme a representação escolhida. Domínio define valores admitidos, e construtores/métodos podem proteger regras locais. Unicidade de identificação e associações exigem regras sobre conjuntos de objetos. B aprofundará identidade e referências; C poderá ser estudada após A para explorar cardinalidades. Não há dependência de banco, Swing ou outra Multidisciplina.

## Registro editorial

Reconsultados integralmente os capítulos de [603](../../modules/aula603.json) e [303](../../modules/aula303.json). Apostilas originais não reabertas. M01, dicionário parcial, código e atividades são complementos autorais. Exemplo Java e comandos fornecidos; execução ainda não confirmada. Manifestos, runtime e banco transversal preservados. CI pendente.

Conferência preliminar JavaScript: 100 combinações de ID, título e capacidade em domínio amostral, comparando predicado com conjuntos de valores esperados. Não substitui compilação Java nem verificação de trim Unicode; amostra limitada a textos ASCII e null.

Auditoria corrigida: DemonstracaoM01 terminou normalmente após oito chamadas de conferência previstas. Fontes extraídos diretamente dos blocos no [CI 46724744024](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46724744024), OpenJDK 21.0.13.1, alvo 8. Registro anterior de execução local não é evidência recuperável. Sem JVM 8 real ou SGBD; ver [relatório](multidisciplinas-validacao-java.md).
