# Do modelo aos objetos — E. Integridade e alternativas de representação

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas303,308,608,609,610 e unidades B–D. Etapa 6. Entrega escrita suficiente; sem exigência de SQL executável, herança Java ou banco.

## Objetivos

- Distinguir integridade de domínio, entidade, referência e regras adicionais.
- Preservar associações ao incluir, retirar e excluir objetos.
- Separar dependência de existência e identificação.
- Interpretar especializações totais, parciais, exclusivas e compartilhadas.
- Comparar alternativas de representação e verificar fatos preservados.

## 1. Recuperação: integridade não é apenas tipo válido

608 apresenta domínio, entidade, integridade referencial, ações de exclusão e regras além das chaves. 609 trata entidades fracas e especialização; 610 transforma modelos preservando fatos; 303 oferece encapsulamento e referências; 308 distingue mensagem de sucesso de persistência. A aplicação sistemática dessas ideias ao M01 é aprofundamento autoral.

| Regra M01 | Categoria |
|---|---|
| Capacidade inteira 1–3 | Domínio |
| ID positivo, obrigatório, único por categoria | Domínio e identidade |
| Par participante/projeto não repetido | Unicidade de negócio |
| Ambos os extremos cadastrados | Referencial |
| Ocupação <= capacidade e até um coordenador | Regras sobre conjunto de vínculos |

Um projeto vazio é válido. Um projeto com capacidade 2 e três participações viola regra mesmo que todos os IDs, referências e funções sejam válidos isoladamente. Validade dos dados não prova veracidade no mundo real. Neste cenário fictício não coletamos dados pessoais.

Em SQL, NOT NULL protege obrigatoriedade; CHECK pode limitar valores de uma linha, conforme tecnologia; PK protege identificação; FK protege referências. CHECK não substitui automaticamente NOT NULL. SQL NULL usa semântica de ausência e lógica de três valores; Java null é ausência de referência. Não transportar comparações entre linguagens por analogia.

## 2. Exclusão e integridade referencial

Uma associação só pode existir entre objetos cadastrados. M01 adota exclusão restrita: se houver participação referenciando o participante ou projeto, rejeitar sua exclusão. Retirar vínculo é ação diferente de excluir entidade.

| Política relacional (conceito) | Efeito |
|---|---|
| RESTRICT / NO ACTION | Pode impedir exclusão se referências permanecerem; momento de verificação depende do SGBD |
| ON DELETE CASCADE | Exclui linhas dependentes alcançadas pelas referências configuradas |
| SET NULL | Desvincula se a referência admite ausência |
| SET DEFAULT | Substitui por valor padrão que ainda satisfaz restrições |

ON UPDATE CASCADE propaga mudanças da chave, não é o mesmo que ON DELETE CASCADE. M01 não oferece mudança de ID nem cascata. SET NULL não é apropriado à participação, pois cada vínculo exige os dois extremos. Escolha de política depende do significado e da retenção de fatos; não usar cascata apenas para evitar erro.

Em Java, retirar referência de uma lista não destrói automaticamente o objeto. Outras referências podem continuar existindo. Coleta de lixo diz respeito à memória e alcançabilidade, não à integridade do domínio. Excluir do registro significa deixar de representar aquela identidade no estado atual. Um objeto externo pode continuar acessível sem estar cadastrado.

Pseudocódigo de exclusão restrita:

```text
excluir participante(id):
    localizar participante no cadastro
    se inexistente: rejeitar
    se algum vínculo refere participante: rejeitar
    remover participante do registro
    aceitar
```

Aplicar simetricamente a Projeto. Retirar vínculo localiza o par atual, rejeita se inexistente e remove apenas a participação. Não apagar entidades por consequência. As operações validam antes de modificar; são sequenciais, sem promessa de atomicidade concorrente.

## 3. Dependência de existência e de identificação

609 diferencia duas perguntas: a ocorrência depende de outra para existir no domínio? Precisa da identidade dessa outra para ser identificada?

Item de Pedido pode depender do pedido para existir, mas ter id_item globalmente único. Nesse caso a existência é dependente e a identificação não precisa ser. Se número_item reinicia em cada pedido, é identificador parcial: (pedido,numero_item) distingue a ocorrência. Na abordagem acadêmica, uma entidade fraca depende da identificação de sua proprietária. Não basta ter FK obrigatória para ser considerada fraca.

```text
[Pedido] ══ <contém> ══ [[Item]]
Item: identidade (pedido,numero_item)
```

Legenda textual autoral: [[ ]] entidade fraca; ═ relacionamento identificador. A apostila utiliza linha mais espessa no relacionamento identificador; outras notações empregam retângulo e losango duplos. Não misturar símbolos sem legenda. A regra de mínimo de itens por pedido depende do estado e não é deduzida da dependência.

Dependências em cadeia: gaveta pode ser identificada por unidade, armário e número local. Identificador substituto pode reduzir extensão da PK física, mas não elimina a regra de unicidade local. Mover ocorrência entre proprietários pode alterar sua identidade conceitual; depende do fato representado.

M01: Participacao depende de dois extremos cadastrados e o par identifica o vínculo atual. Não a classificar automaticamente como entidade fraca clássica com identificador parcial; trata-se de representação associativa com identificação composta pelos participantes. Não inferir composição UML ou política de cascade pela presença de dependência.

## 4. Especialização: tipos, cobertura e sobreposição

Generalização reúne propriedades comuns; especialização distingue subconjuntos. Computador é um tipo de Equipamento e preserva a identidade geral, acrescentando dados específicos. Teclado faz parte de um computador, não é necessariamente um subtipo de Computador. Na notação acadêmica, triângulo representa especialização; UML usa ponta triangular vazada apontando para o tipo geral. Não confundir com relacionamento identificador.

Duas dimensões independentes: totalidade exige ao menos um subtipo; exclusividade impede mais de um. Para dois subtipos A,B:

| Especialização | Nenhum | Só A | Só B | A e B |
|---|---|---|---|---|
| Total exclusiva (tx) | Não | Sim | Sim | Não |
| Total compartilhada (tc) | Não | Sim | Sim | Sim |
| Parcial exclusiva (px) | Sim | Sim | Sim | Não |
| Parcial compartilhada (pc) | Sim | Sim | Sim | Sim |

Legenda t/p: total/parcial; x/c: exclusiva/compartilhada, conforme aula 609. Uma pessoa pode ser estudante e funcionária simultaneamente; se visitantes também forem cadastrados, a classificação é parcial compartilhada sob essas hipóteses. Se todos precisam ter ao menos um papel, é total compartilhada. Não inferir totalidade pela ausência de outros tipos no desenho.

Java permite uma superclasse direta por classe; não é tradução automática da herança múltipla conceitual. Interfaces, composição ou objetos de papel podem representar outras características, mas não são exigidos nesta unidade. M01 não precisa de subclasses Coordenador e Colaborador: o mesmo participante exerce funções diferentes em projetos distintos. A função é enum no vínculo. Usar herança apenas por existir um rótulo pode perder fatos.

## 5. Alternativas de representação

610 compara tabela própria, referência e fusão; as preferências da tabela 17 da apostila são orientações didáticas, não impossibilidades matemáticas. Uma associação 1:N pode ser representada por FK no lado N, obrigatória ou opcional conforme regra. 1:1 opcional pode usar referência única e anulável ou relação de associação com duas referências obrigatórias e únicas. Fusão pode ser adequada quando identidade, existência e ciclo de vida são compatíveis; não é regra universal. N:M costuma usar relação associativa.

Para especialização, tabela geral e tabelas de subtipo com PK/FK compartilhada preservam identidade geral e impedem subtipo sem geral. Não garantem por si só totalidade ou exclusividade. Tabela única com discriminador pode representar tipos exclusivos e exigir campos específicos; um único discriminador simples não representa sobreposição sem adaptação.

| Conceito | Alternativa Java | Alternativa relacional |
|---|---|---|
| Objeto de entidade | Campos e operações | Relação com atributos e chave |
| Associação obrigatória | Referência validada | FK obrigatória |
| Vínculo N:M | Coleção de objetos de vínculo | Relação associativa |
| Atributo derivado | Método de consulta | Cálculo ou consulta |
| Dependência de identificação | Consulta por combinação | PK composta ou unicidade equivalente |

As alternativas não garantem equivalência automática. Uma lista pode conter duplicidades; FK não impõe limite de ocupação; referência não garante pertencimento ao registro; objeto em memória não é dado persistido. Atributos derivados devem manter coerência com fatos de origem. M01 calcula ocupação a partir de vínculos, sem segundo contador.

Em 308, botão Salvar só apresenta mensagem na atividade acadêmica; não armazena dados. Cadastrar no M01 altera coleção em memória, não escreve arquivo ou banco. Não apresentar sucesso de persistência inexistente.

## 6. Verificar preservação e encapsulamento

Checklist de transformação: qual fato cada estrutura representa? Como identifica? Quais extremos devem existir? Quais estados são proibidos? O que exige mecanismos além de PK/FK ou tipos Java?

M01 usa PARTICIPANTE(id,nome), PROJETO(id,titulo,capacidade), PARTICIPACAO(id_participante,id_projeto,funcao). PKs dos dois primeiros são id; PK do vínculo é o par; ambas referências obrigatórias. IDs positivos, nomes/títulos não vazios após tratamento definido, capacidade 1–3 e função enumerada. A capacidade e o máximo de coordenadores exigem verificação adicional do conjunto. Não oferecer DDL como se garantisse todas as regras. Um banco real precisaria de mecanismos coordenados inclusive diante de acessos concorrentes.

Em Java, campos privados e operações controladas evitam que código externo acrescente vínculos sem guardar regras. Devolver uma cópia da lista protege sua estrutura; cópia superficial não duplica objetos. No recorte M01, participantes, projetos e participações são imutáveis, por isso compartilhar suas referências para leitura é suficiente. Não tornar todos os campos públicos nem criar setters que contornem validação.

Sequência de referência: cadastrar P1, P2 e J1 capacidade 2; associar P1/J1; excluir P1 rejeita, excluir J1 rejeita; excluir P2 aceita; retirar P1/J1 aceita; excluir P1 e J1 aceita. Nenhuma participação permanece órfã. Consultar coleção vazia não é falha. Uma mensagem de rejeição não basta: verificar que estado anterior permaneceu intacto.

## 7. Atividades de aplicação

### E1. Domínio
Projeto capacidade 4 com ID válido. Qual violação?
Pista: faixa.
Solução: domínio.

### E2. Identidade
Dois participantes com ID 1 e nomes diferentes. Qual violação?
Pista: unicidade por categoria.
Solução: identidade/unicidade.

### E3. Referência
Participação aponta para projeto não cadastrado. Qual violação?
Pista: pertencimento.
Solução: integridade referencial.

### E4. Regra adicional
Projeto capacidade 1 com dois participantes distintos e FKs válidas. Estado válido?
Pista: restrição sobre conjunto.
Solução: não; excede capacidade.

### E5. Exclusão restrita
P1 possui vínculo com J1. Pode excluir P1?
Pista: política M01.
Solução: não; retirar vínculo primeiro.

### E6. Cascata
ON DELETE CASCADE equivale a ON UPDATE CASCADE?
Pista: operação que dispara.
Solução: não; uma exclui dependentes, outra propaga alteração de chave.

### E7. Ausência
SET NULL seria compatível com participação obrigatória nos dois extremos?
Pista: mínimo 1.
Solução: não, sem mudar a regra do domínio.

### E8. Memória
Remover participante da lista garante destruição do objeto Java?
Pista: outras referências.
Solução: não; exclusão lógica e coleta de lixo são diferentes.

### E9. Entidade fraca
Item com número local ao pedido. Qual identidade?
Pista: proprietário e discriminador.
Solução: (id_pedido,numero_item).

### E10. Dependência
Item com ID global, obrigatório em pedido, é necessariamente fraco?
Pista: existência versus identificação.
Solução: não; identificação pode ser independente.

### E11. Totalidade
Todo equipamento é Computador ou Projetor, podendo ser ambos segundo hipótese. Classificação?
Pista: cobertura e sobreposição.
Solução: total compartilhada.

### E12. Parcialidade
Pessoa pode ser estudante, funcionária, ambas ou nenhuma. Classificação?
Pista: quatro estados possíveis.
Solução: parcial compartilhada.

### E13. Papel
P1 coordena J1 e colabora em J2. Criar subclasses de participante é necessário?
Pista: função depende do vínculo.
Solução: não; representar função em Participacao preserva o fato.

### E14. Especialização relacional
PK/FK do subtipo garante que todo objeto geral pertença a algum subtipo?
Pista: direção da referência.
Solução: não; totalidade exige verificação complementar.

### E15. Persistência
Cadastro em ArrayList e mensagem de sucesso garantem recuperação após fechar programa?
Pista: memória versus armazenamento.
Solução: não; não há persistência em M01.

### E16. Cópia
Uma lista retornada por consulta é removida ou alterada externamente. Deve modificar cadastro?
Pista: encapsulamento.
Solução: não; cópia estrutural da coleção e objetos imutáveis protegem o estado no recorte.

### E17. Sequência
P1/J1 existente; excluir J1; retirar vínculo; excluir J1. Quais resultados?
Pista: exclusão restrita.
Solução: rejeitar, aceitar retirada, aceitar exclusão; P1 permanece cadastrado.

## 8. Síntese e continuidade

Integridade exige preservar regras locais e coletivas; exclusão deve respeitar significado e dependências. Especialização não é sinônimo de herança de implementação. Transformar modelos significa preservar fatos permitidos e explicitar mecanismos para estados proibidos. F reunirá contrato, representação conceitual, esquema relacional, modelo em objetos e relatório de testes do M01.

## Registro editorial

Reconsultados capítulos pertinentes de [303](../../modules/aula303.json), [308](../../modules/aula308.json), [610](../../modules/aula610.json) e integralmente [608](../../modules/aula608.json), [609](../../modules/aula609.json). Apostilas originais não reabertas. Exemplos M01 e atividades autorais. Conferência JavaScript: 580 comparações agrupadas, enumerando subconjuntos de dois participantes, dois projetos e pares possíveis com extremos existentes; tentativas de exclusão restrita e preservação referencial; 16 comparações adicionais de especializações com dois subtipos. Não inclui funções/capacidade no espaço de estados de exclusão (somente integridade referencial), não executa Java, SQL, SGBD ou concorrência. Manifestos, runtime e banco transversal preservados. CI pendente.
