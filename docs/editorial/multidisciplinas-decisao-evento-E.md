# Da decisão ao evento — E. Organização e testes de comportamento

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas303,305,307,308,309,311 e unidades B–D. Etapa 7 do percurso. Estudo escrito suficiente; sem dependência de execução gráfica.

## Objetivos

- Distribuir responsabilidades entre modelo, tratamento de eventos e apresentação.
- Distinguir limpar campos, restaurar a sessão e finalizar uma operação.
- Evitar duplicação de regras em vários tratadores.
- Elaborar testes de fronteira, sequência, cancelamento e isolamento.
- Investigar defeitos por rastreamento e hipóteses verificáveis.

## 1. Recuperação: da Lista de Compras ao ciclo de uso

303 apresenta métodos, duração e encapsulamento. 305 associa ouvintes a tratadores. 307 recupera validação e conversão. 308 apresenta restauração de formulário; 309, seleção e eventos de combo. 311 integra subtotal, acumulador, append, doClick, setEnabled e limpeza da lista. Separação explícita de responsabilidades e testes de sequências são aprofundamentos autorais.

Na Lista de Compras acadêmica, adicionar um produto calcula o subtotal e atualiza o total acumulado. Calcular Total apresenta o valor já acumulado e desabilita o botão. Limpar Produto remove entradas; Limpar Lista apaga o texto da lista e reabilita Calcular Total. A Library aponta que o trecho acadêmico de limpeza da lista não zera o acumulador: a correção complementar total=0.0 evita que compras anteriores contaminem uma nova sessão.

Exemplo de rastreamento com valores exatos simples, sem explorar representação monetária: adicionar 2 unidades a 5 resulta em subtotal 10; adicionar 3 unidades a 4 resulta em subtotal 12 e total 22. Limpar Produto não altera 22. Se Limpar Lista apagar apenas a apresentação, o total continua 22; acrescentar uma unidade a 3 produz 25 em vez de 3. O teste precisa observar a próxima compra, não apenas o campo visual vazio.

O exercício curricular utiliza double. A representação decimal exata é assunto complementar, não será aprofundada aqui. Tampouco o projeto E01 exige dinheiro, lista de produtos ou armazenamento permanente.

## 2. Limpar, reiniciar e finalizar não são sinônimos

| Operação | Apresentação | Modelo |
|---|---|---|
| Limpar Produto (311) | Limpa entradas | Preserva acumulador |
| Limpar Lista (311, correção complementar) | Apaga lista e restaura habilitação | Zera acumulador |
| Calcular Total (311) | Mostra resumo e desabilita botão | Não precisa somar novamente |
| Limpar campo (E01) | Apaga quantidade digitada | Preserva q e fase |
| Reiniciar SIM (E01) | Limpa campo e restaura rótulos | ABERTA, q=0 |
| Encerrar SIM (E01, guarda satisfeita) | Atualiza fase e habilitação | ENCERRADA, q preservado |

Se uma lista permanece aberta após apresentação do total, novas adições podem tornar o resumo antigo incoerente. Duas políticas possíveis: impedir alterações depois da finalização, ou manter o resumo atualizado separadamente. Nenhuma decorre automaticamente de setEnabled. A primeira é a política autoral de E01; não é exigência da apostila 311. Encerrar não significa gravar arquivo. O botão Salvar da aula 308 apenas apresenta mensagem no exercício acadêmico.

Em 308, restaurar idade para 18 e selecionar primeiro curso não é simplesmente apagar todos os componentes. A restauração deve obedecer ao estado inicial previsto, inclusive modelo do spinner e quantidade de itens do combo.

## 3. Métodos auxiliares e eventos programáticos

311 aciona btnLimparProduto.doClick() após adicionar. É possível reutilizar a ação dessa maneira quando o botão está habilitado. Contudo, o método pode depender do botão e de seus ouvintes. Uma alternativa é extrair a operação comum para método auxiliar e chamá-lo nos dois locais.

Fragmento Java de leitura, pressupõe os campos da Lista de Compras e método de negócio já implementado:

```java
private void limparCamposProduto() {
    txtProduto.setText("");
    txtQuantidade.setText("");
    txtPreco.setText("");
    txtProduto.requestFocusInWindow();
}
```

O evento de Limpar Produto chama limparCamposProduto(). O evento de Adicionar chama o mesmo método somente após uma adição aceita. Se a validação falhar, mantém os campos. O método não altera total. Essa alternativa é autoral, não reescrita do arquivo acadêmico. O pedido de foco não garante que o foco foi obtido.

Em 309, selecionar um item de JComboBox por código pode disparar evento de ação; portanto, restaurar o formulário pode acionar um tratador. Não presumir que todo evento é causado pelo usuário. Um índice representa posição; antes de restaurar índice zero, conferir se há item. Se o tratador de seleção modifica o modelo, documentar quando essa reação é desejada. Preferir tratadores de seleção que apenas atualizam apresentação quando não há ação de negócio explícita. Se for necessário distinguir uma restauração programática, planejar a sinalização de atualização e restaurá-la mesmo em falha; não adicionar controles de reentrância sem necessidade. O E01 básico não depende de combo ou desses mecanismos.

## 4. Separação de responsabilidades em E01

Modelo: possui q e fase, verifica guardas, retorna aceitação/rejeição, calcula vagas a partir de q. Não conhece JTextField, JLabel, JButton nem JOptionPane.

Tratador: lê entrada textual, verifica presença/formato/conversão, solicita confirmação quando cabível, chama operação do modelo e decide mensagem. Somente limpa o campo após sucesso previsto no contrato. Não precisa reproduzir as regras de capacidade em todos os botões; modelo deve defendê-las. Consultar disponibilidade para apresentação não substitui revalidar na operação.

Apresentação: projeta q, vagas, fase e habilitação dos botões a partir do modelo após cada ação. Mensagem descreve o resultado e não determina q. Renderizar a interface não deve acrescentar reservas nem repetir operações de negócio.

```text
Componente -> evento -> tratador
                         |
                         v
               ler/validar/confirmar
                         |
                         v
                  operação do modelo
                         |
                         v
                    resultado + estado
                         |
                         v
                mensagem e renderização
```

A lista de dependências é conceitual: modelo pode ser estudado sem interface, tratador precisa do modelo e da apresentação, renderização lê o estado. Não exige padrão MVC formal. No código gerado pelo NetBeans, o método editável pode delegar a esses auxiliares; preservar regiões protegidas.

## 5. Projeção e pseudocódigo

Para qualquer estado admissível, derive a habilitação:

| Estado | Reservar | Retirar | Encerrar | Reiniciar / Consultar / Limpar |
|---|---|---|---|---|
| ABERTA,0 | Sim | Não | Não | Sim |
| ABERTA,1–7 | Sim | Sim | Sim | Sim |
| ABERTA,8 | Não | Sim | Sim | Sim |
| ENCERRADA,1–8 | Não | Não | Não | Sim |

Considerar interface utilizável, fora de diálogo modal. Campos de quantidade e mensagem não são variáveis de negócio. O contrato não condiciona habilitação ao texto digitado. Se o botão desabilitado não dispara evento, ainda assim a chamada direta ao modelo deve rejeitar operação proibida.

```text
ao acionar Reservar:
    ler texto atual
    validar presença, formato e conversão
    se inválido:
        mostrar motivo e atualizar apresentação
        retornar
    resultado recebe modelo.reservar(n)
    se aceito:
        limpar campo
        mostrar sucesso
    senão:
        preservar campo e mostrar rejeição
    atualizar apresentação

atualizar apresentação:
    mostrar modelo.q
    mostrar 8-modelo.q
    mostrar modelo.fase
    habilitar Reservar se ABERTA e q<8
    habilitar Retirar e Encerrar se ABERTA e q>0
    manter demais ações disponíveis
```

Pseudocódigo, não sintaxe executável. A distinção de falhas de domínio e guarda pode ser devolvida pelo modelo por categoria; um booleano é suficiente para aceitação, mas não identifica sozinho o motivo específico. Não repetir as alterações de q no tratador. Encerrar verifica disponibilidade antes do diálogo e revalida no modelo após confirmação; Reiniciar requer SIM, independentemente da fase.

## 6. Testar comportamento ao longo do tempo

Um teste isolado pode passar sem que a sequência funcione. Defina estado inicial, ação, entradas, retorno esperado, estado posterior e apresentação esperada. Um oráculo é uma referência independente para decidir se o resultado está correto. Não usar a saída do próprio método testado como expectativa.

| Passo | Ação | q | Fase | Aceito? | Reservar habilitado? |
|---:|---|---:|---|---|---|
| 0 | Inicializar | 0 | ABERTA | — | Sim |
| 1 | Reservar 3 | 3 | ABERTA | Sim | Sim |
| 2 | Reservar 6 | 3 | ABERTA | Não | Sim |
| 3 | Limpar campo | 3 | ABERTA | Sim | Sim |
| 4 | Retirar 1 | 2 | ABERTA | Sim | Sim |
| 5 | Encerrar CANCELAR | 2 | ABERTA | Não | Sim |
| 6 | Encerrar SIM | 2 | ENCERRADA | Sim | Não |
| 7 | Retirar 1 (chamada ao modelo) | 2 | ENCERRADA | Não | Não |
| 8 | Reiniciar NÃO | 2 | ENCERRADA | Não | Não |
| 9 | Reiniciar SIM | 0 | ABERTA | Sim | Sim |
| 10 | Reiniciar SIM | 0 | ABERTA | Sim | Sim |
| 11 | Reservar 2 | 2 | ABERTA | Sim | Sim |

Passo 7 testa defesa do modelo diretamente, não clique em botão desabilitado. Em teste real da interface, verificar que o botão está desabilitado, e testar o método do modelo separadamente. Uma segunda instância deve permanecer ABERTA,0 durante toda a sequência. Reiniciar duas vezes preserva o estado inicial e é aceito em ambas; a mensagem pode diferir da inicialização. Não generalizar idempotência para Reservar.

Cobertura proposta: enumerar todos os 17 estados admissíveis; Reservar e Retirar com n de -1 a 9; Encerrar e Reiniciar com SIM, NÃO, CANCELAR e FECHAR; Consultar e Limpar campo. São 32 casos por estado, 544 casos individuais. Para cada caso comparar aceitação/estado e projeção de apresentação esperada. Essa cobertura finita não cobre todos os inteiros, textos ou sequências possíveis; incluir extremos de int e gramática em F. Para teste escrito, basta tabela representativa e justificativa das classes de entrada, sem preencher 544 linhas manualmente.

Diagnóstico: se total ou q está errado, rastreie o campo de instância e as guardas; se estado está correto mas rótulo não, investigue renderização; se tratador não é chamado, investigue registro e habilitação; se ação é duplicada, verifique ouvintes e chamadas auxiliares. Comece por reproduzir uma sequência mínima e comparar esperado/observado antes de alterar o código.

## 7. Atividades de aplicação

### E1. Acumulador
Na Lista de Compras, adicionar subtotais 10 e 12, limpar produto e consultar total.
Pista: limpeza de entradas não altera acumulador.
Solução: total 22.

### E2. Reinicialização incompleta
Após total 22, Limpar Lista apaga apenas o texto. Nova compra de 3. Qual erro?
Pista: valor antigo permaneceu.
Solução: total 25 em vez de 3; reinicializar acumulador juntamente com a lista.

### E3. Finalização
Calcular Total já acumulado e desabilitar apenas esse botão garante resumo correto após nova adição?
Pista: considerar Adicionar habilitado.
Solução: não; bloquear adições após finalizar ou atualizar resumo é decisão de contrato.

### E4. Auxiliar compartilhado
Onde colocar as três chamadas setText de Limpar Produto para reutilizar em Adicionar?
Pista: extrair operação comum.
Solução: método limparCamposProduto, chamado pelo tratador de limpeza e após adição aceita.

### E5. Rejeição
Adicionar falha na conversão. Deve chamar limparCamposProduto?
Pista: preservar entrada para correção.
Solução: não, conforme política proposta.

### E6. Combo
setSelectedIndex(0) sempre é seguro e não dispara evento?
Pista: quantidade de itens e seleção programática.
Solução: não; verificar existência do item e considerar eventos decorrentes da seleção.

### E7. Responsabilidades
Quem verifica a capacidade E01: botão, tratador ou modelo?
Pista: regra deve valer para chamadas diretas.
Solução: modelo; interface pode antecipar indisponibilidade, sem substituir guarda.

### E8. Projeção
Em ABERTA,8, quais ações ficam disponíveis?
Pista: não há vagas, mas há reservas.
Solução: Retirar, Encerrar, Reiniciar, Consultar e Limpar campo; Reservar desabilitado.

### E9. Rótulo
q=3, rótulo de vagas mostra 8. Qual hipótese testar primeiro?
Pista: vagas é derivada.
Solução: verificar se atualizar utiliza 8-q e é chamado depois da ação; não alterar q sem evidência.

### E10. Contraexemplo
Uma aplicação permite retirar em ENCERRADA,3 se chamada diretamente. Botão está corretamente desabilitado. O contrato foi atendido?
Pista: modelo independente.
Solução: não; Retirar deve rejeitar na fase encerrada.

### E11. Cancelamento
ABERTA,3, campo "2"; Encerrar CANCELAR. Quais valores devem permanecer?
Pista: só mensagem pode registrar cancelamento.
Solução: q=3, ABERTA e campo "2"; habilitação derivada da fase aberta.

### E12. Sequência mínima
Proponha teste que detecte acumulador reiniciado a cada clique.
Pista: uma adição não basta.
Solução: reservar 2 e depois 3; esperado q=5, defeito produz 3.

### E13. Isolamento
A e B são sessões independentes. A reserva 4 e encerra; B reserva 1.
Pista: instâncias separadas.
Solução: A ENCERRADA,4; B ABERTA,1. Campos static compartilhados podem violar isolamento.

### E14. Idempotência
Reiniciar SIM duas vezes e Reservar 1 duas vezes são equivalentes quanto à idempotência?
Pista: comparar repetir a operação.
Solução: não; reinício repetido retorna ao mesmo estado, enquanto reservas aceitas acumulam.

### E15. Cobertura
Quantos casos resultam de 17 estados e 32 ações parametrizadas por estado?
Pista: produto.
Solução: 544; duas comparações agrupadas por caso dão 1088, sem contar sequências.

### E16. Diagnóstico
O botão funciona uma vez e deixa de funcionar após Limpar Lista. Que sequência e observações ajudam?
Pista: verificar habilitação e estado.
Solução: adicionar, finalizar, limpar, adicionar novamente; comparar acumulador, habilitação e chamada do tratador. Não presumir que o problema seja layout.

## 8. Síntese e continuidade

Separar modelo, tratador e apresentação permite testar regras sem janela e investigar eventos sem duplicar o estado. Limpar um campo, reiniciar e encerrar possuem contratos próprios. Testes verificam não somente ações isoladas, mas também a ordem, cancelamentos, fronteiras e independência das instâncias. F reunirá essas responsabilidades em um projeto completo E01, com entrega escrita suficiente e implementação Java opcional.

## Registro editorial

Reconsultados capítulos pertinentes de [303](../../modules/aula303.json), [305](../../modules/aula305.json), [307](../../modules/aula307.json), [308](../../modules/aula308.json), [309](../../modules/aula309.json), [311](../../modules/aula311.json). Apostilas originais não reabertas; práticas acadêmicas preservadas. Pseudocódigo, fragmento auxiliar e cenário E01 são aprofundamentos autorais. Conferência realizada em JavaScript: 544 casos individuais sobre 17 estados admissíveis, duas comparações agrupadas por caso (estado/aceitação e projeção), mais 33 comparações em 11 passos da sequência (estado/aceitação, projeção, isolamento); total 1121. Quatro respostas distintas foram representadas por símbolos, não retornos reais de JOptionPane. Não houve execução Java, Portugol, Swing ou testes de apresentação textual nesta unidade; a projeção verificada representa rótulos e habilitação, não componentes reais. Manifestos, runtime e banco transversal preservados. CI pendente.
