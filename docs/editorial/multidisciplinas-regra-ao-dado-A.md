# Da regra de negócio ao dado válido — A. Do requisito à regra verificável

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aula202 (variáveis e tipos), aula204 (condições e testes), aula602 (domínio, requisitos e revisão), aula603 (atributos, domínio e dicionário de dados). Não exige a conclusão de Do bit à imagem, Java, SQL ou execução de programas.
**Áreas:** Lógica de Programação e Modelagem de Dados.

## Problema condutor

A coordenação de uma instituição fictícia pede: "Precisamos de um sistema que não aceite inscrições repetidas e não deixe as oficinas lotarem além do permitido."

Parece uma solicitação clara. Mas o que significa repetir uma inscrição? A mesma pessoa não pode participar de duas oficinas? Quem cancelou pode voltar? Uma oficina lotada deve impedir qualquer ação, inclusive cancelamentos? O que acontece com quem já está inscrito quando a oficina fecha?

Antes de programar, precisamos tornar a solicitação verificável. Nesta unidade, vamos construir um contrato de regras que possa ser discutido com quem conhece o domínio e traduzido posteriormente em decisões e restrições.

## Objetivos

- Distinguir necessidade, fato, regra de negócio, requisito de comportamento e decisão de implementação.
- Identificar ambiguidades de sujeito, escopo, limite, quantificador e momento.
- Reformular requisitos em condições verificáveis, explicitando pressupostos e exceções.
- Distinguir condições necessárias de condições suficientes.
- Associar regras a casos que as satisfaçam e contraexemplos que as violem.
- Documentar decisões e perguntas em aberto com rastreabilidade.

## 1. Antes da condição, o significado

A aula602 ensina que o domínio de aplicação é um recorte da realidade e que regras precisam ser verificadas com pessoas que o conhecem. A aula603 distingue atributo, valor e domínio; a aula202 distingue tipo e valor, e a aula204 transforma condições em decisões.

A conexão desta unidade é anterior à sintaxe: determinar o significado da condição que pretendemos escrever.

| Enunciado | Natureza | Consequência |
|---|---|---|
| A oficina O01 tem capacidade 12 | Fato de um estado de exemplo | Pode mudar por uma operação permitida |
| Toda oficina deve ter capacidade inteira positiva | Regra de domínio | Define quais valores são aceitos |
| O sistema informa o motivo de uma rejeição | Requisito de comportamento | Define resposta esperada |
| O botão Aplicar terá fundo azul | Decisão de interface, salvo exigência expressa | Não garante integridade |
| O sistema deve responder em até dois segundos sob carga especificada | Requisito de desempenho | Exige condições de medição; não define vagas válidas |

As categorias podem se relacionar; uma regra de negócio frequentemente origina requisitos funcionais. Não confundir a regra com a tecnologia que a implementa. O domínio pode exigir unicidade de identificadores sem exigir uma linguagem ou um banco específico.

## 2. Uma frase, duas interpretações

Considere um serviço fictício de empréstimo de materiais: "Cada pessoa pode retirar até três itens."

Interpretação I: cada retirada pode conter no máximo três itens, mas a pessoa pode realizar várias retiradas.
Interpretação II: cada pessoa pode manter no máximo três itens simultaneamente em seu poder, mesmo que retirados em operações diferentes.

Uma pessoa já possui dois itens e tenta retirar outros dois. A interpretação I permite a nova retirada; a II rejeita porque o total passaria a quatro. Ambas são compatíveis com a frase inicial. Escolher uma sem consultar o responsável pode produzir um programa impecável para a regra errada.

Pergunta útil: "O limite de três se aplica à quantidade de uma retirada ou ao total de itens ainda não devolvidos por pessoa?"

Neste exemplo, adotaremos II como decisão fictícia explicitamente confirmada para fins de estudo. Seja ativos a quantidade ainda não devolvida e pedido a quantidade solicitada, ambos inteiros previamente validados. A condição de limite é ativos + pedido <= 3. A validade do pedido, incluindo quantidade positiva, é uma regra adicional; não fingir que a comparação de limite sozinha garante toda a operação.

## 3. Sujeito, escopo e quantificadores

Compare:
- Existe uma oficina com vagas.
- Toda oficina tem vagas.
- Nenhuma oficina está acima da capacidade.

A primeira é satisfeita quando pelo menos uma oficina tem vagas. A segunda exige vaga em cada oficina. A terceira permite oficinas lotadas, desde que nenhuma exceda a capacidade.

| Oficina | Capacidade | Confirmadas |
|---|---:|---:|
| O01 | 2 | 2 |
| O02 | 3 | 1 |
| O03 | 1 | 1 |

Neste conjunto, a primeira e a terceira frases são verdadeiras; a segunda é falsa. Uma oficina lotada não é necessariamente inválida.

Usamos "existe" para pelo menos uma ocorrência, "toda" para cada ocorrência do conjunto e "nenhuma" para ausência de ocorrência que satisfaça a condição. Um contraexemplo basta para refutar uma afirmação universal. Se o conjunto de oficinas estiver vazio, "nenhuma oficina excede a capacidade" continua verdadeiro, mas "existe oficina com vagas" é falso. Se a instituição exige pelo menos uma oficina cadastrada, essa obrigação deve ser registrada separadamente.

O escopo é essencial. O limite de capacidade deve ser verificado para cada oficina, não para o total de todas as oficinas somado. Uma oficina com capacidade 2 e 3 confirmadas não se torna válida porque outra tem vagas sobrando.

## 4. Condição necessária não é garantia suficiente

A frase "Só confirmar se houver vaga" estabelece uma condição necessária: uma confirmação válida exige vaga. Não afirma que basta existir vaga para confirmar.

Para o cenário das oficinas, a regra R7 estabelece que, além da vaga, a oficina precisa estar aberta e a inscrição não pode já estar confirmada. As referências e os dados precisam ser válidos. Admitindo essas definições, um fragmento ilustrativo de Portugol pode combinar resultados previamente obtidos:

```portugol
logico podeConfirmar = referenciasValidas e
                       oficinaAberta e
                       vagaDisponivel e
                       parElegivel
```

As quatro variáveis logicas são resultados de verificações já realizadas, não funções prontas nem atributos necessariamente armazenados. parElegivel significa que o par participante–oficina não tem registro ou tem registro cancelado, segundo R4 e R7. vagaDisponivel significa que a contagem de confirmadas da oficina é menor que sua capacidade. Não implementar a consulta ao conjunto nesta unidade.

Essas quatro condições cobrem a autorização de negócio da confirmação no modelo sequencial simplificado, supondo estado inicial válido. Para criar um vínculo novo, também será necessário obter um identificador obrigatório e único, como veremos em C e D. Se surgir nova regra, por exemplo um requisito de autorização, o contrato precisa ser revisado. A condição representa uma decisão sobre o estado observado, não uma garantia de concorrência.

## 5. Registrar regras e suas evidências

A ficha de regra complementa o dicionário de dados da aula603. Enquanto o dicionário descreve o significado dos atributos, a ficha registra o que deve ser preservado e como verificar.

| Campo da ficha | Exemplo |
|---|---|
| Identificador | R6 |
| Fonte | Contrato fictício de inscrições |
| Situação da decisão | Definida para estudo |
| Sujeito e escopo | Cada oficina, no estado após operação concluída |
| Regra | Total de confirmadas não excede capacidade |
| Dados necessários | Capacidade, identificação da oficina, situação de inscrições |
| Evidência positiva | Capacidade 3, duas confirmadas e uma cancelada |
| Contraexemplo | Capacidade 3, quatro confirmadas |
| Questão pendente | Como garantir a regra sob acesso simultâneo? |

As evidências descrevem estados, não necessariamente operações. O contraexemplo é um estado propositalmente inválido para diagnóstico. Não é uma entrada que o sistema deveria aceitar.

Uma decisão em aberto não deve aparecer como requisito confirmado. Registrar uma pergunta permite continuar partes independentes do projeto, deixando visível o que ainda não sabemos. Não atribuir uma resposta real a uma pessoa que não foi consultada.

## 6. Aplicando o método ao contrato das oficinas

O cenário desta trilha contém onze regras fictícias definidas para estudo no plano. Não são regras de uma instituição real.

| Regras | Significado resumido |
|---|---|
| R1–R3 | Identidade de pessoas/oficinas, capacidade positiva, situação e vínculos obrigatórios |
| R4–R5 | Um vínculo por par participante–oficina; situação CONFIRMADA ou CANCELADA |
| R6 | Apenas confirmadas ocupam vagas; total por oficina <= capacidade |
| R7–R8 | Confirmação/reativação condicionada; cancelamento de confirmada libera vaga |
| R9–R10 | Redução de capacidade válida; exclusão rejeitada quando há inscrições vinculadas |
| R11 | Operação rejeitada preserva dados anteriores |

Examine o enunciado "Não aceite inscrição repetida". Uma interpretação seria impedir que uma pessoa participe de qualquer outra oficina. Outra seria impedir repetição do mesmo par participante–oficina. R4 adota a segunda e preserva o vínculo cancelado para possível reativação. Não registra cada evento passado de cancelamento e reativação; isso exigiria um requisito de histórico mais detalhado.

Examine também "Oficina fechada não aceita inscrições". R7 proíbe novas confirmações ou reativações enquanto fechada, mas não invalida as antigas. Uma oficina fechada com duas confirmadas e capacidade três pode ser um estado válido. O momento da ação importa.

Perguntas ainda abertas e fora do núcleo: existe fila de espera? Como ordenar pedidos quando restar uma vaga? Há requisitos de idade ou horário? Quem pode realizar cancelamentos? Nenhuma resposta foi presumida. Não coletar dados pessoais adicionais sem finalidade definida.

## 7. Atividades de aplicação

Oito atividades autorais e opcionais, resolvíveis por escrito. Tente antes de consultar as soluções. Cenários independentes explicitamente fictícios.

### A1. Classificar sem confundir
Uma secretaria fictícia informa: (a) cada oficina tem capacidade positiva; (b) O04 tem capacidade 8; (c) o sistema mostra a razão de uma rejeição; (d) o programador pretende usar Java; (e) a confirmação deve responder em até dois segundos em uma carga de teste definida. Classifique cada item e explique por que (d) não garante (a).

Pista: separar restrição do domínio, fato, comportamento, tecnologia e desempenho.

Solução: a regra de domínio; b fato de estado; c requisito de comportamento; d escolha de implementação; e desempenho. A linguagem escolhida não impõe automaticamente a capacidade positiva. Aceitar categorias equivalentes justificadas.

### A2. O limite ambíguo
Uma sala de estudos permite "até duas reservas por estudante". Construa duas interpretações, um caso que produza decisões diferentes e uma pergunta ao responsável.

Pista: limite por dia ou limite de reservas futuras simultâneas.

Solução de referência: máximo de duas reservas no mesmo dia de uso versus máximo de duas reservas futuras ativas em qualquer data. Um estudante tem duas reservas futuras ativas para datas diferentes e solicita uma terceira em uma data sem reserva; a primeira política pode aceitar, a segunda rejeita. Perguntar qual período e quais situações entram na contagem. Outras interpretações coerentes são válidas.

### A3. O total engana
O01 tem capacidade 2 e três confirmadas; O02 tem capacidade 4 e uma confirmada. O total confirmado é quatro e a capacidade total seis. A regra "nenhuma oficina excede a capacidade" é satisfeita? E "existe uma oficina com vaga"?

Pista: o sujeito da regra é cada oficina.

Solução: o estado viola R6 em O01; O02 possui três vagas. A afirmação existencial é verdadeira, a universal é falsa. A soma global não substitui verificação por oficina.

### A4. Necessária ou suficiente?
Uma oficina fechada possui uma vaga livre. A pessoa não tem inscrição anterior e as referências são válidas. Um algoritmo confirma porque vagaDisponivel é verdadeiro. Explique o erro e escreva uma condição adequada ao contrato.

Pista: vaga é apenas uma parte da decisão.

Solução: R7 exige também abertura. Usar referenciasValidas e oficinaAberta e vagaDisponivel e parElegivel; resultado falso neste cenário. Não transformar uma condição necessária em suficiente.

### A5. Fronteira de uma regra
Uma política fictícia admite pedidos de materiais de uma a cinco unidades inteiras, inclusive. Escreva a condição em Portugol para quantidade já interpretada como inteiro e proponha quatro testes nos limites.

Pista: igualdade faz parte dos dois extremos.

Solução: quantidade >= 1 e quantidade <= 5. Testes 0 rejeita, 1 aceita, 5 aceita, 6 rejeita. Valores fracionários exigem etapa anterior de interpretação; não presumir que tipo real foi aceito.

### A6. O que muda quando fecha?
Uma oficina aberta de capacidade 3 possui duas inscrições confirmadas. A coordenação fecha a oficina. Uma terceira pessoa tenta se inscrever. Diferencie a validade das confirmações antigas e a decisão sobre a nova tentativa.

Pista: distinguir o estado permitido da ação permitida.

Solução: as duas confirmadas permanecem válidas; a nova tentativa é rejeitada por R7, embora exista vaga; R11 mantém o estado anterior à tentativa. Não cancelar automaticamente as inscrições existentes.

### A7. Ficha e contraexemplo
Elabore uma ficha para R9: reduzir capacidade não pode deixar o total confirmado acima da capacidade, e o novo valor deve ser positivo. Use uma oficina com capacidade 5 e três confirmadas. Dê uma redução válida e uma inválida por ocupação nesse estado; use uma segunda oficina sem confirmações para isolar a violação de positividade.

Pista: igualdade com o total confirmado é permitida; positividade é outra regra.

Solução: ficha com ID R9, fonte contrato fictício, escopo oficina alterada, condição novaCapacidade > 0 e novaCapacidade >= confirmadas, além de novaCapacidade < capacidadeAtual para caracterizar redução. Reduzir 5→3 é válido; 5→2 viola limite de ocupação com capacidade positiva. Para isolar positividade, usar outra oficina de capacidade 5 e zero confirmadas: 5→0 não viola ocupação, mas viola positividade. Explicitar a mudança de estado inicial no terceiro teste. Se mantiver três confirmadas, 5→0 viola ambas e não isola a regra.

### A8. Uma exigência ainda desconhecida
O responsável fictício diz que deseja "guardar o histórico de inscrições". O contrato atual guarda o vínculo e sua situação atual. Aponte duas interpretações de histórico, uma pergunta de esclarecimento e um fato que o modelo atual não permite recuperar.

Pista: distinguir permanência do vínculo de registro de eventos.

Solução: histórico pode significar manter inscrições canceladas ou conservar todas as confirmações, cancelamentos e reativações com data e ordem. Perguntar se é necessário reconstruir cada mudança. Um vínculo atualmente confirmado não permite deduzir quantas vezes foi cancelado anteriormente. Não inventar campos ou coletar informações adicionais antes de esclarecer a necessidade.

## 8. Síntese e continuidade

Antes de escrever se ou senao, precisamos definir o sujeito da regra, o domínio, as condições necessárias, o escopo e o momento. Uma ficha rastreável e um contraexemplo concreto ajudam a descobrir interpretações incompatíveis. Um sistema pode executar exatamente seu código e ainda assim descumprir o requisito.

Na unidade B, passaremos das frases verificáveis às tabelas de decisão sobre presença, formato, domínio e contexto. Só depois aprofundaremos restrições do modelo relacional.

## Registro editorial

Reconsultados capítulos dos módulos202,204,602,603 e plano da trilha. Recuperação: tipos, operadores, domínio, requisitos e dicionário de dados. Complemento autoral: classificação de enunciados, escopo e quantificadores, condições necessárias/suficientes, ficha de regra e contraexemplos discriminantes. Oito exercícios próprios, sem IDs de runtime. Não reabertas apostilas originais. Não executado Portugol; verificações dos cenários finitos feitas em JavaScript, não em banco de dados. Não exige conhecimento prévio de PK/FK ou da primeira Multidisciplina.
