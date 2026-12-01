# Do modelo aos objetos — D. Objetos que representam vínculos

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas604,605,606,607,303 e unidades B,C. Etapa 5. Entrega escrita suficiente; Java opcional.

## Objetivos

- Identificar propriedades que pertencem a uma associação.
- Representar o vínculo com referências e atributos próprios.
- Distinguir identidade do par, identidade de objeto e histórico.
- Verificar unicidade, capacidade, função e pertencimento ao cadastro.
- Reconhecer perda de fatos na decomposição de associações ternárias.

## 1. Recuperação: o fato pertence ao vínculo

604 apresenta grau, papéis e atributos de relacionamento; 605 trata N:M e escopo temporal; 606 introduz relações associativas; 607 explica chaves compostas e estrangeiras; 303 fornece referências, construtores e encapsulamento. B ensina registro canônico; C ensina cardinalidades. A classe de vínculo e os métodos de operação são aprofundamentos autorais.

No exemplo acadêmico Pessoa participa de Projeto, função depende dos dois participantes. No M01, P1 coordena J1 e colabora em J2. Guardar função em P1 permitiria somente uma função global; guardar função em J1 não distinguiria seus participantes. O fato completo é (participante, projeto, função). Função é atributo do vínculo, não terceiro participante independente; a associação continua binária.

## 2. Modelo conceitual e objeto de associação

```text
[Participante] 1 ─── possui ─── 0..* [Participação]
[Projeto]      1 ─── recebe ─── 0..* [Participação]
Participação: função
```

Legenda: caixas representam conceitos; linhas são associações; multiplicidades nas extremidades. Cada Participação refere exatamente um Participante e um Projeto; cada participante pode possuir zero ou muitos vínculos; cada projeto recebe zero até sua capacidade (1–3), restrição adicional ao desenho genérico. A associação original N:M não deixa de existir como fato conceitual. Na convenção acadêmica, nomes de entidades são substantivos singulares e relacionamentos verbos na terceira pessoa. A representação intermediária explicita atributos do vínculo.

Em Java, Participacao guarda duas referências e uma função. A classe de serviço CadastroOficina mantém uma coleção única de vínculos. Não precisa manter também listas independentes em Participante e Projeto. Consultas derivadas podem percorrer a coleção em ambas as direções.

## 3. Identificação do par e histórico

| Participante | Projeto | Função |
|---|---|---|
| P1 | J1 | COORDENADOR |
| P2 | J1 | COLABORADOR |
| P1 | J2 | COLABORADOR |

No M01, o par (idParticipante,idProjeto) identifica a participação atual. Uma nova função não permite duplicar o par. Uma retirada remove o vínculo atual; reingresso pode criar novo objeto com o mesmo par. A identidade do objeto Java antigo não é conservada pelo cadastro. Não registrar histórico implicitamente. Se fosse necessário preservar cada período, o par sozinho deixaria de identificar cada evento; um ID de participação ou combinação temporal comprovadamente única seria necessário.

Esquema textual parcial:
```text
PARTICIPACAO(id_participante, id_projeto, funcao)
PK(id_participante,id_projeto)
FK(id_participante) → PARTICIPANTE(id)
FK(id_projeto) → PROJETO(id)
```
A PK composta restringe o par, não cada coluna separadamente. FKs exigem participantes cadastrados no esquema. A função é obrigatória e restrita ao conjunto definido. Capacidade e máximo um coordenador não são garantidos apenas por PK/FK. Não é DDL executável; E discutirá integridade.

## 4. Construção e guardas

Um enum Java declara conjunto finito de constantes nomeadas. Funcao pode admitir COLABORADOR e COORDENADOR; ainda é possível receber null e é necessário rejeitá-lo. A referência canônica é obtida por busca no registro, não por criar novo Participante com ID igual. A sequência de associação verifica:

1. Existência dos dois objetos cadastrados e função não nula.
2. Ausência do par atual.
3. Ocupação inferior à capacidade do projeto.
4. Se função COORDENADOR, inexistência de coordenador no projeto.
5. Só então construir e acrescentar o vínculo.

Rejeições não modificam a coleção. A ordem entre motivos é escolha de implementação; neste recorte, booleano indica aceitação sem diagnóstico detalhado. O modelo é sequencial, sem garantia de atomicidade concorrente. A classe Participacao com campos final não garante sozinha unicidade nem capacidade.

## 5. Exemplo de implementação e consulta

Fragmento Java de leitura, a ser inserido em CadastroOficina, pressupõe classes Participante e Projeto de A/B, métodos buscarParticipante(int), buscarProjeto(int), capacidade() e id(), e import java.util.ArrayList. Não é programa independente. Enum e classe abaixo são auxiliares do cadastro.

```java
enum Funcao { COLABORADOR, COORDENADOR }
class Participacao {
    final Participante participante;
    final Projeto projeto;
    final Funcao funcao;
    Participacao(Participante p, Projeto j, Funcao f) {
        if (p == null || j == null || f == null)
            throw new IllegalArgumentException("Vinculo invalido");
        participante = p;
        projeto = j;
        funcao = f;
    }
}
```

No serviço (fragmento separado):
```java
private final ArrayList<Participacao> vinculos = new ArrayList<>();

boolean associar(int idP, int idJ, Funcao f) {
    Participante p = buscarParticipante(idP);
    Projeto j = buscarProjeto(idJ);
    if (p == null || j == null || f == null) return false;
    int ocupacao = 0;
    boolean temCoordenador = false;
    for (Participacao v : vinculos) {
        if (v.projeto == j) {
            if (v.participante == p) return false;
            ocupacao++;
            if (v.funcao == Funcao.COORDENADOR)
                temCoordenador = true;
        }
    }
    if (ocupacao >= j.capacidade()) return false;
    if (f == Funcao.COORDENADOR && temCoordenador) return false;
    vinculos.add(new Participacao(p, j, f));
    return true;
}
```

== entre objetos é adequado neste trecho porque o serviço garante instância canônica única por ID e todos os vínculos são criados a partir de buscas. Sem essa garantia, comparar referências não basta para detectar par de mesma identidade. A comparação de enum por == identifica a constante. Os campos final do exemplo permitem leitura no contexto do cadastro; a versão final pode usar campos privados e métodos de consulta. A lista privada impede inserção direta por código externo.

Consulta inversa: buscar projeto canônico, percorrer vinculos e coletar participantes cujas referências de projeto coincidam. Para projetos de um participante, inverter o filtro. Devolver coleção nova evita que remoção na lista de resultado altere a fonte. A cópia é superficial: os objetos referidos não são duplicados; no M01 são imutáveis no recorte. Não usar remoção dentro de for-each sobre a mesma lista; a operação de retirada será completada em F.

## 6. Rastreamento e fatos ternários

J1 capacidade 2, J2 capacidade 1. P1,P2,P3 cadastrados.

| Ação | Resultado | Ocupação J1 | Coordenador J1 |
|---|---|---:|---|
| P1/J1 COORDENADOR | aceita | 1 | P1 |
| P2/J1 COLABORADOR | aceita | 2 | P1 |
| P1/J2 COLABORADOR | aceita | 2 | P1 |
| P3/J1 COLABORADOR | rejeita capacidade | 2 | P1 |
| Retirar P2/J1 | aceita | 1 | P1 |
| P3/J1 COORDENADOR | rejeita segundo coordenador | 1 | P1 |
| P3/J1 COLABORADOR | aceita | 2 | P1 |

P1 permanece coordenador em J1 e colaborador em J2; P2 continua cadastrado mesmo sem vínculo. Remover associação não remove automaticamente participantes.

Recuperação de 604: fatos (F1,Peça1,J1), (F1,Peça2,J2), (F2,Peça1,J2). As projeções binárias contêm F1/Peça1, F1/J2 e Peça1/J2. Recombinar esses pares pode inventar (F1,Peça1,J2), que não estava nos fatos originais. Preservar a tripla em um objeto Fornecimento é alternativa quando o fato realmente depende dos três. Em 605, máximo um distribuidor por par produto/região não significa máximo um distribuidor global por produto. M01 não exige associação ternária: função é valor do vínculo. Não implementar fornecimentos neste projeto.

## 7. Atividades de aplicação

### D1. Atributo do vínculo
P1 coordena J1 e colabora em J2. Onde guardar função?
Pista: depende do par.
Solução: em Participacao.

### D2. Grau
Função enum transforma a associação em ternária?
Pista: atributo versus participante independente.
Solução: não, continua binária.

### D3. Cardinalidade
Cada Participacao refere quantos projetos?
Pista: vínculo individual.
Solução: exatamente um.

### D4. Chave composta
P1/J1 e P1/J2 podem coexistir?
Pista: unicidade do par.
Solução: sim.

### D5. Duplicidade
P1/J1 já existe como COLABORADOR; cadastrar como COORDENADOR é permitido?
Pista: função não integra a chave.
Solução: não; par repetido.

### D6. FK
Quais referências relacionais a participação exige?
Pista: cada extremo cadastrado.
Solução: FK para Participante e FK para Projeto.

### D7. Canonicidade
Um novo objeto com ID P1 substitui a busca do cadastrado?
Pista: referência e identidade.
Solução: não; o serviço recupera o objeto canônico.

### D8. Enum
Funcao admite automaticamente apenas duas referências não nulas?
Pista: null ainda existe.
Solução: não; validar ausência.

### D9. Capacidade
J1 capacidade 2 possui dois vínculos. Pode associar terceiro colaborador?
Pista: contar vínculos atuais.
Solução: não.

### D10. Coordenador
J1 capacidade 3 possui um coordenador e vaga. Outro coordenador é permitido?
Pista: duas guardas independentes.
Solução: não.

### D11. Mínimo
Projeto recém-cadastrado sem coordenador viola o M01?
Pista: máximo não implica mínimo.
Solução: não.

### D12. Consulta
P1/J1, P1/J2, P2/J1. Quantos vínculos de P1 e de J1?
Pista: filtrar por cada extremo.
Solução: dois e dois.

### D13. Retirada
Retirar P2/J1 elimina P2?
Pista: distinguir vínculo e entidade.
Solução: não; apenas o vínculo.

### D14. Histórico
Retirar e reassociar P1/J1 preserva o período antigo no M01?
Pista: estado atual.
Solução: não; histórico exigiria outra regra de identificação.

### D15. Cópia
Remover elemento de coleção de consulta deve remover vínculo do cadastro?
Pista: coleção derivada.
Solução: não; devolver cópia e proteger objetos.

### D16. Ternário
Os três pares F1/Peça1, F1/J2, Peça1/J2 provam fornecimento F1/Peça1/J2?
Pista: fatos originais do capítulo 6.
Solução: não; combinação pode ser espúria.

## 8. Síntese e continuidade

A associação pode possuir identidade e atributos próprios. O par identifica somente vínculos atuais sob regra explícita; referências canônicas e coleção única permitem preservar fatos e consultar nos dois sentidos. E tratará integridade, exclusões, entidades fracas, especializações e alternativas de representação; F completará operações e testes.

## Registro editorial

Reconsultados capítulos pertinentes de [604](../../modules/aula604.json), [605](../../modules/aula605.json), [606](../../modules/aula606.json), [607](../../modules/aula607.json), [303](../../modules/aula303.json). Apostilas originais não reabertas. Exemplos M01 e fragmentos autorais. Conferência JavaScript: 43 configurações admissíveis de três participantes e um projeto, capacidade 1–3, cada participante ausente/colaborador/coordenador; 258 tentativas de associação, 774 comparações de aceitação e contagens posteriores. Oráculo constrói estado candidato e verifica limites; não testa referências reais, cadastro, retirada, histórico ou Java compilado. Fragmentos não compilados. Manifestos, runtime e banco transversal preservados. CI pendente.
