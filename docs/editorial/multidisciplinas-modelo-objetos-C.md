# Do modelo aos objetos — C. Associações e cardinalidades

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas604,605,303 e unidade A. Etapa 4 do percurso. B não é pré-requisito; não exige chaves relacionais, Java executável ou banco de dados.

## Objetivos

- Ler associações nos dois sentidos, distinguindo mínimo e máximo.
- Interpretar 1:1, 1:N e N:M sem inferir obrigatoriedade indevida.
- Comparar representação conceitual e referências/coleções de objetos.
- Reconhecer restrições que não são garantidas pela estrutura escolhida.
- Rastrear cardinalidades e limites individuais no projeto M01.

## 1. Recuperação: fatos que unem ocorrências

604 distingue entidade, relacionamento e ocorrência de relacionamento; 605 ensina cardinalidade e participação; 303 apresenta objetos, referências e métodos. A passagem a representações em memória é aprofundamento autoral.

Cliente e Reserva podem existir no mesmo domínio. Cliente realiza Reserva expressa um fato que os une. C07 realiza R12 é uma ocorrência da associação, não outra entidade Cliente. Ler Reserva é realizada por Cliente descreve o mesmo vínculo em sentido inverso. Não duplicar fatos apenas porque há duas maneiras de consultá-los.

Convenção acadêmica vigente: entidades com substantivo singular e inicial maiúscula; relacionamentos com verbo na terceira pessoa do singular do presente, em minúsculas. Exemplo Cliente realiza Reserva. Uma entidade associativa mantém nome substantivo. Essa convenção pertence ao curso, não é regra universal de UML ou Java.

## 2. Ler a direção e a legenda

Sempre fixe uma ocorrência de origem e pergunte quantos elementos do outro tipo podem estar associados a ela. Depois inverta a pergunta.

Exemplo acadêmico: Cliente pode realizar zero ou muitas reservas; Reserva pertence a exatamente um cliente.

```text
UML / extremidades:
[Cliente] 1 ─── realiza ─── 0..* [Reserva]

Min–máx por participação:
[Cliente] (0,N) ── <realiza> ── (1,1) [Reserva]
```

Legenda: [ ] representa tipo de elemento; < > representa relacionamento na aproximação textual ER. Em UML, o número junto de Reserva responde quantas reservas por cliente; em min–máx por participação o par junto de Cliente responde quantas vezes cada cliente participa. A leitura textual de referência é Cliente→Reserva 0..N e Reserva→Cliente 1..1. Não trocar posições sem identificar a convenção. MER inclui regras que podem não caber no DER.

## 3. Mínimo, máximo e classificação

| Regra | Interpretação |
|---|---|
| 0..1 | Nenhum ou um |
| 1..1 | Exatamente um |
| 0..* | Nenhum ou muitos, sem limite numérico especificado |
| 1..* | Pelo menos um |
| 2..5 | De dois a cinco, inclusive |

1:1, 1:N e N:M classificam máximos, não mínimos. Exemplos: armário atribuído a no máximo uma pessoa e pessoa a no máximo um armário (1:1, mínimos zero); unidade reúne zero ou muitos setores e setor pertence a exatamente uma unidade (1:N); participante integra zero ou muitos projetos e projeto admite vários participantes (N:M). O último tipo pode possuir limite numérico específico. Uma amostra vazia não significa que o máximo seja zero.

A apostila apresenta departamento com até 120 empregados; o máximo 120 não desaparece porque o relacionamento é classificado 1:N. O mínimo precisa ser informado. No contrato M01, projeto pode existir vazio, capacidade é individual e varia de 1 a 3. Um projeto com capacidade 1 não torna toda associação 1:1.

## 4. Referências e coleções não são guardas

Uma referência individual pode representar uma associação 0..1; validar não-null na construção pode impor mínimo 1 no objeto recém-criado, mas não garante que o destino pertença a um cadastro nem que não seja removido posteriormente. A exclusividade na direção inversa exige controle adicional.

Exemplo Java de leitura, não programa completo:

```java
class Unidade {
    private final String nome;
    Unidade(String nome) { this.nome = nome; }
}
class Setor {
    private final Unidade unidade;
    Setor(Unidade unidade) {
        if (unidade == null)
            throw new IllegalArgumentException("Unidade obrigatoria");
        this.unidade = unidade;
    }
    Unidade unidade() { return unidade; }
}
```

Dois setores podem referenciar a mesma unidade. O construtor impede setor sem referência, mas não garante que uma unidade tenha setor nem que seja cadastrada. final impede reatribuição do campo, não implica imutabilidade do objeto referido. O exemplo é propositalmente menor que um cadastro completo; nome não é identificador aqui.

Uma coleção representa vários elementos. ArrayList é sequência de tamanho variável: pode conter repetições e null. Se a unidade possuir uma coleção de setores e cada setor possuir referência à unidade, existem duas representações do mesmo vínculo; atualizar apenas uma gera incoerência. Alternativa: guardar a referência no setor e obter setores de uma unidade percorrendo a coleção geral. A sintaxe detalhada de ArrayList está em B, mas não é necessária para entender este capítulo.

## 5. N:M e projeto M01

Contrato autoral: cada Participante pode integrar zero ou muitos projetos; cada Projeto pode ter de zero à sua capacidade de participantes. Cada par participante/projeto aparece no máximo uma vez no estado atual. Capacidade 1–3, no máximo um coordenador por projeto, sem coordenador obrigatório. Não confundir o mínimo do projeto com sua capacidade máxima.

Contraexemplo proposital (incorreto):

```text
[Participante] 0..* ─── participa ─── 0..3 [Projeto]
```

A linha acima é um contraexemplo proposital de inversão. Na convenção de extremidades, a representação correta é:
```text
[Participante] 0..3 ─── participa ─── 0..* [Projeto]
```
A multiplicidade junto de Participante indica até três participantes por projeto como limite global; a capacidade individual pode ser menor. A multiplicidade junto de Projeto indica zero ou muitos projetos por participante. A primeira linha é um contraexemplo de inversão de extremidades, não modelo alternativo válido. Registre ainda as regras de capacidade, unicidade do par e máximo um coordenador em texto. A função pertence ao vínculo, não ao participante; D formalizará esse fato com objetos Participacao.

Uma fonte única de vínculos permite consultas nos dois sentidos, sem coleções redundantes. Nesta unidade use pares abstratos P/J, não chaves relacionais nem registro canônico. Uma lista de pares é representação conceitual dos vínculos em memória.

## 6. Rastreamento e verificação

Projetos J1 capacidade 2 e J2 capacidade 1. Participantes P1, P2, P3. Vínculos iniciais: P1/J1, P2/J1, P1/J2.

| Consulta | Resultado |
|---|---|
| Projetos de P1 | J1, J2 |
| Projetos de P3 | nenhum |
| Participantes de J1 | P1, P2 |
| Participantes de J2 | P1 |
| Vagas de J1 | 0 |
| Vagas de J2 | 0 |

P3/J1 deve ser rejeitado por capacidade; P1/J1 repetido deve ser rejeitado por unicidade do par, mesmo se houver vaga. Retirar P2/J1 deixa uma vaga em J1 e não exclui P2. Associar P3/J1 passa na guarda de capacidade; a função também precisa ser válida e respeitar máximo de coordenadores, estudado em D.

Pseudocódigo de consulta:
```text
participantes de projeto J:
    resultado recebe coleção vazia
    para cada vínculo V:
        se V.projeto corresponde a J:
            acrescentar V.participante ao resultado
    devolver resultado
```
Consulta inversa troca o elemento fixado e o elemento coletado, sem criar novos vínculos. O resultado é uma coleção derivada, não outra fonte de verdade. Não modificar a lista de vínculos ao consultar.

Escopo temporal: Equipamento pode ter zero ou um contrato vigente; ao guardar contratos históricos, pode ter vários ao longo do tempo. A cardinalidade vigente não é automaticamente cardinalidade histórica. M01 mantém apenas participações atuais. Em 604–605, associações ternárias exigem considerar combinação de participantes, não simplesmente três ligações binárias; D recuperará a perda de fatos ao decompor.

## 7. Atividades de aplicação

### C1. Relacionamento
Cliente realiza Reserva e Reserva é realizada por Cliente são dois fatos independentes?
Pista: inverter a leitura.
Solução: não; são duas direções da mesma associação.

### C2. Direção
Cliente pode ter zero ou muitas reservas; cada reserva tem um cliente. Escreva as duas faixas.
Pista: fixe a origem.
Solução: Cliente→Reserva 0..N; Reserva→Cliente 1..1.

### C3. Legenda
Na UML, onde fica 0..* do exemplo anterior?
Pista: número junto ao destino.
Solução: junto de Reserva.

### C4. Participação
Na convenção min–máx por participação, onde fica (0,N)?
Pista: quantas vezes o cliente participa.
Solução: junto de Cliente.

### C5. Mínimo
1:N exige ao menos um elemento do lado N?
Pista: classificação por máximos.
Solução: não; mínimo precisa ser declarado.

### C6. Máximo
Departamento admite 120 empregados. 121 é válido?
Pista: limite explícito.
Solução: não, ainda que a classificação seja 1:N.

### C7. Associação opcional
Equipamento sem contrato vigente viola 0..1?
Pista: mínimo zero.
Solução: não.

### C8. Associação obrigatória
Contrato vigente sem equipamento respeita 1..1?
Pista: exatamente um.
Solução: não.

### C9. Referência
Uma referência Unidade em Setor garante que todos os setores possuem unidade?
Pista: campo pode ser null.
Solução: não sem validação e proteção das alterações.

### C10. Exclusividade
Duas pessoas referenciam o mesmo armário em regra 1:1. Cada uma possui uma única referência. O modelo é válido?
Pista: direção inversa.
Solução: não; armário teria duas pessoas associadas.

### C11. Coleção
ArrayList de três elementos garante três participantes distintos?
Pista: repetições e null.
Solução: não; validar elementos e unicidade.

### C12. Limite individual
J1 capacidade 2, ocupação 2; J2 capacidade 3, ocupação 2. Qual admite mais um participante distinto, supondo função válida?
Pista: capacidade de cada projeto.
Solução: J2; J1 está cheio.

### C13. Consulta inversa
P1/J1, P1/J2, P2/J1. Quais projetos de P1 e participantes de J1?
Pista: filtrar por origem em cada sentido.
Solução: J1,J2; P1,P2.

### C14. Vínculo repetido
J1 capacidade 3 contém somente P1. Pode repetir P1/J1?
Pista: unicidade do par é outra guarda.
Solução: não, mesmo havendo vagas.

### C15. Redundância
Setor muda referência para U2, mas permanece na coleção de U1. Qual problema?
Pista: duas fontes do mesmo fato.
Solução: incoerência; manter atualização consistente ou consultar a partir de uma única fonte.

### C16. Tempo
Um equipamento teve dois contratos em anos diferentes, nunca simultâneos. Viola máximo um contrato vigente?
Pista: distinguir histórico e presente.
Solução: não necessariamente; verificar vigência em cada instante.

## 8. Síntese e continuidade

Cardinalidade é regra sobre associações, não propriedade automática de uma referência ou coleção. Ler a legenda, escrever as duas direções e testar mínimos e máximos são etapas essenciais. M01 utiliza vínculos atuais, capacidade individual e fonte única. D combinará C e B para representar propriedades dos vínculos, identidade do par e referências cadastradas.

## Registro editorial

Reconsultados integralmente [604](../../modules/aula604.json), [605](../../modules/aula605.json) e capítulos pertinentes de [303](../../modules/aula303.json). Apostilas originais não reabertas. Exemplos de M01, fragmento Java e atividades autorais. Conferência em JavaScript: 160 comparações sobre os 16 subconjuntos possíveis de quatro pares entre dois participantes e dois projetos, verificando contagens nos dois sentidos e limites 1–3 por projeto. Não verifica função, duplicidade de lista, referências cadastradas nem execução Java. Fragmento de leitura não compilado. Manifestos, runtime e banco transversal preservados. CI pendente.
