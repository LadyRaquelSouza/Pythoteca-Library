# Da decisão ao evento — A. Da sequência à reação

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas201–205. Etapa 3 do percurso. Nenhuma Multidisciplina anterior exigida; não exige Java, Swing ou laços em Portugol.

## Objetivos

- Reconhecer entrada, processamento, saída e dependências de ordem.
- Distinguir uma escolha de menu de um evento e seu tratamento.
- Rastrear ações sucessivas, identificando valores que permanecem ou são substituídos.
- Separar condição, ação e mensagem.
- Prever resultados e rejeições no cenário E01, inicialmente com sessão aberta.

## 1. Recuperação: passos e dependências

201 apresenta algoritmo como sequência de passos; 202 introduz variáveis, leitura e escrita; 203 reúne entrada, processamento e saída na soma. 204 acrescenta seleção e 205 menus de opções discretas. A passagem ao modelo orientado a eventos é aprofundamento autoral. Não pressupõe que os programas sequenciais precisem ser executados uma única vez ou que não possam esperar entradas.

Exemplo de 203, em pseudocódigo (não sintaxe executável):

```text
início
    receber primeiro inteiro
    receber segundo inteiro
    total recebe primeiro + segundo
    apresentar total
fim
```

Com 5 e 8, o total é 13. Ao iniciar nova execução com 2 e 3, o total é 5. Não é 18: a soma usa os dois valores daquela execução. Alterar primeiro depois de calcular total não recalcula automaticamente a variável, como explica 203. A ordem importa: receber antes de calcular, calcular antes de apresentar. Neste exemplo os dados são pequenos e representáveis.

## 2. Decisão não é ação

204 diferencia condição verdadeira/falsa e seleção dos passos. Uma condição como idade >= 18 produz um valor lógico; a ação é apresentar a mensagem ou modificar um valor. Uma mensagem não comprova que ocorreu a ação que descreve.

Retomada acadêmica: nota válida de 0 a 10. A seleção encadeada classifica nota >=7 como aprovação; caso contrário, nota >=5 como recuperação; demais como reprovação. Para 8, a primeira condição é verdadeira e somente a aprovação ocorre. Para 6, a primeira falha e a segunda é verdadeira. Para 3, ambas falham. A validação de limites é complemento autoral, anterior à classificação, sem mudar a regra acadêmica.

Se a aplicação disser "Reserva realizada" sem alterar a quantidade de reservas, a mensagem pode estar correta na escrita e errada no significado. Ao testar, confira tanto os valores resultantes quanto a apresentação.

## 3. Menu e escolha da ação

205 apresenta escolha/caso para valores discretos. O menu escolar mostra opções de boletim, horário e matrícula; as mensagens não realizam consultas reais. Um menu pode selecionar a ação e, dentro dela, condições podem decidir se é possível executá-la.

Exemplo autoral, fragmento de Portugol após leitura de opcao inteira:

```portugol
escolha (opcao)
{
    caso 1:
        escreva("Consultar selecionado")
        pare
    caso 2:
        escreva("Reservar selecionado")
        pare
    caso contrario:
        escreva("Opção inválida")
}
```

A seleção identifica uma alternativa; não implementa ainda a reserva. pare encerra a seleção neste contexto, não significa necessariamente encerrar o programa inteiro. O caso contrario atende opções inteiras não reconhecidas; não valida tipos de entrada. Não precisamos introduzir repetição em Portugol nesta unidade.

## 4. Evento e tratador

Evento é uma ocorrência que uma aplicação pode receber e à qual pode reagir. Um evento de ação pode resultar de um botão acionado por mouse, teclado ou código. O tratador é o conjunto de instruções executado em resposta ao evento. A interface inicializa seus componentes e pode permanecer disponível entre eventos.

```text
inicializar interface e informações
aguardar evento
    identificar ação associada
    receber valores necessários
    avaliar condições
    executar ação permitida
    atualizar apresentação
retornar à espera de novos eventos
```

Esse desenho descreve comportamento conceitual, não código, nem ordem universal de todos os eventos de uma interface. Não significa que o aluno precise escrever um laço de espera. Uma biblioteca gráfica pode despachar eventos aos tratadores. A sequência interna do tratador permanece importante. Programas de terminal também podem reagir a eventos; interface gráfica é o cenário escolhido, não requisito para o paradigma.

Exemplo de calculadora: digitar 5 e 8 modifica os campos; acionar Somar lê os valores e apresenta 13; editar o segundo para 3 não atualiza automaticamente o resultado se não houver uma ação de recálculo associada. Acionar Somar novamente produz 8. O resultado anterior precisa ser identificado como anterior ou invalidado ao editar, conforme o contrato escolhido; não tratar uma saída antiga como cálculo novo.

## 5. O que permanece entre interações

Compare duas aplicações fictícias: uma calculadora que substitui o resultado a cada soma e um contador que acrescenta uma unidade a cada ação. Ambas podem receber eventos repetidos; a segunda usa o valor anterior para produzir o próximo. Se contador começa em 0, três incrementos produzem 1,2,3. Se reinicializar contador a zero dentro de cada ação, todas as saídas serão 1.

Estado é a informação que descreve a situação relevante em dado momento. Nesta unidade, basta acompanhar valores escritos em uma tabela. Não exigimos objetos, campos Java ou estruturas formais de máquinas de estados; B ensinará esses conceitos. A entrada digitada pode mudar sem que o valor de negócio mude. Uma consulta pode apresentar valores sem alterá-los.

## 6. Primeiro contato com E01

Cenário autoral: uma sessão de estudos fictícia dispõe de oito lugares. Começa aberta com q=0 lugares reservados. Vagas disponíveis = 8-q. Enquanto aberta, Reservar n exige n inteiro positivo e n<=8-q; Retirar n exige n inteiro positivo e n<=q. Consultar e Limpar campo não alteram q. Encerrar e Reiniciar serão estudados em B, com confirmação; por ora consideramos apenas a fase aberta. Não utilizar dados pessoais, reservas reais ou persistência.

Pseudocódigo da reação Reservar, assumindo quantidade inteira recebida:

```text
quando ocorrer Reservar(n):
    se n >= 1 e n <= 8-q:
        q recebe q+n
        limpar campo de quantidade
        informar sucesso
    senão:
        preservar q e campo
        informar rejeição
    apresentar q e 8-q
```

Não inicialize q dentro da reação. A inicialização pertence à criação da sessão. Limpar campo significa apagar a entrada exibida, não apagar reservas. O modelo não lê texto diretamente neste exemplo; validação textual virá em D.

| Ação | q antes | q depois | Vagas depois | Efeito |
|---|---:|---:|---:|---|
| Reservar 3 | 0 | 3 | 5 | Sucesso |
| Consultar | 3 | 3 | 5 | Apenas exibição |
| Reservar 6 | 3 | 3 | 5 | Rejeição |
| Retirar 2 | 3 | 1 | 7 | Sucesso |
| Limpar campo | 1 | 1 | 7 | Entrada apagada |
| Retirar 1 | 1 | 0 | 8 | Sucesso |

Observe que a ordem altera a disponibilidade: reservar 6 quando q=3 falha, mas reservar 6 após retirar 2 teria sido permitido. Uma ação inválida não modifica q. A comparação n<=8-q precisa ocorrer antes de somar. A tabela é um rastreamento, não uma simulação de componentes gráficos.

## 7. Atividades de aplicação

### A1. Ordem
Organize receber dados, apresentar soma e calcular soma.
Pista: identificar dependências.
Solução: receber, calcular, apresentar.

### A2. Atribuição
primeiro=5, segundo=8, total=primeiro+segundo; depois segundo recebe 3. Qual total antes de recalcular?
Pista: atribuição não é vínculo permanente.
Solução: 13.

### A3. Condição e ação
Em se (idade >= 18) escreva("Liberado"), identifique condição e ação.
Pista: valor lógico versus instrução.
Solução: idade >= 18 é condição; escreva é ação.

### A4. Classificação
No exemplo acadêmico de 204, classifique 7,5,4 com notas válidas.
Pista: comparar limites na ordem.
Solução: aprovação, recuperação, reprovação.

### A5. Menu
Uma opção 2 imprime "Reserva selecionada". Isso prova que uma reserva foi feita?
Pista: mensagem versus mudança.
Solução: não; a ação precisa ser implementada e verificada.

### A6. Origem do evento
Um botão acionado pelo teclado pode disparar ação?
Pista: evento não é sinônimo de clique.
Solução: sim, conforme o componente e sua configuração.

### A7. Reação
Uma calculadora soma 2+4, depois os campos passam a 3 e 8 e Somar é acionado. Qual resultado?
Pista: a cada ação ler valores atuais.
Solução: primeiro 6, depois 11.

### A8. Resultado antigo
Depois de calcular 2+4, altere um campo sem nova ação de cálculo. É possível afirmar que a saída representa os campos atuais?
Pista: não há recálculo automático no contrato.
Solução: não; a saída pode estar antiga e deve ser identificada ou invalidada segundo a política adotada.

### A9. Acumulador
Contador começa em zero; três ações incrementam um. Compare com reinicializar a zero em cada ação.
Pista: conservar valor anterior.
Solução: 1,2,3 versus 1,1,1.

### A10. Reserva no limite
E01 aberta, q=5, reservar 3. Qual q e vagas?
Pista: igualdade ao limite é permitida.
Solução: q=8, vagas=0.

### A11. Rejeição
E01 aberta, q=5, reservar 4.
Pista: validar antes de acumular.
Solução: rejeitar; q=5, vagas=3.

### A12. Retirada e limpeza
E01 aberta, q=4; retirar 1; limpar campo; consultar.
Pista: somente retirada modifica q.
Solução: q após cada ação=3,3,3; consulta mostra três reservas e cinco vagas.

### A13. Ordem de eventos
E01 aberta, q=7. Compare reservar 2 e depois retirar 2 com retirar 2 e depois reservar 2.
Pista: o estado anterior determina a guarda.
Solução: primeiro caso q=7 após rejeição e q=5 após retirada; segundo q=5 após retirada e q=7 após reserva.

### A14. Teste discriminante
Uma implementação reinicia q=0 dentro de Reservar. Qual sequência demonstra o erro?
Pista: duas reservas válidas em seguida.
Solução: reservar 2 e reservar 3 deveria produzir q=2,5; implementação defeituosa produz 2,3.

## 8. Síntese e continuidade

Entrada, processamento, saída e seleção continuam presentes em cada reação. Eventos determinam o início dos tratadores, enquanto o estado pode conservar informações entre ações. A mesma ação pode ter resultados diferentes conforme o estado anterior. B formalizará fases, guardas, transições e duração dos valores; C conectará os conceitos aos componentes Swing. Não foi necessário executar Portugol ou Java.

## Registro editorial

Reconsultados capítulos pertinentes de [201](../../modules/aula201.json), [202](../../modules/aula202.json), [203](../../modules/aula203.json), [204](../../modules/aula204.json), [205](../../modules/aula205.json). Apostilas originais não reabertas. E01, pseudocódigo e exercícios de aprofundamento autorais; nenhuma prática acadêmica oficial alterada. Conferência em JavaScript: 204 comparações, 198 casos de reserva/retirada em sessão aberta contra referência aritmética e seis passos do rastreamento. Não é execução de Portugol, Java ou teste de interface; não cobre fases encerradas ou confirmação. Manifestos, runtime e banco transversal preservados. CI pendente.
