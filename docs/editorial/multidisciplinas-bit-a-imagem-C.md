# Do bit à imagem — C. Da regra ao valor aceito

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aula202 (tipos e variáveis), aula204 (operadores relacionais, lógicos e limites), aula109 (RGB), unidade A. A unidade B é recomendada para a atividade de empacotamento, cuja fórmula também é reapresentada aqui. Não exige Java, editor de imagens ou execução de código.
**Áreas:** Arquitetura e Lógica de Programação.

## Problema condutor

Um seletor de cores permite informar três números. O programa já exibe uma cor válida, RGB (18,160,205). A pessoa tenta trocar a cor para (18,256,205). Como reconhecer o problema antes de alterar a informação exibida? E como garantir que uma tentativa inválida não destrua a última cor aceita?

## Objetivos

- Distinguir tipo de dado, domínio de um campo e validade de uma tripla.
- Construir condições de aceitação e rejeição equivalentes.
- Identificar erros de operadores e testar fronteiras de cada canal.
- Separar entrada candidata de estado aceito.
- Formular e verificar um invariante simples.
- Distinguir validação, correção automática e conversão de representação.

## 1. Tipo não é domínio

Na aula202, inteiro é uma categoria de valores sem parte fracionária. Na representação RGB8, cada canal tem um domínio mais estreito: inteiros de 0 a 255, inclusive. O valor 256 pode ser um inteiro perfeitamente válido para a linguagem e, ao mesmo tempo, inválido como canal.

Considere três etapas diferentes: receber dados, interpretar o tipo e verificar a regra da aplicação. O texto "18" pode ser interpretado como inteiro 18; o texto "azul" não fornece um inteiro decimal. O número 18,5 não pertence ao domínio inteiro do canal. Não truncar nem arredondar automaticamente a entrada para fazê-la parecer válida. Nesta unidade, os fragmentos de Portugol recebem valores já interpretados como inteiros. Tratamento de texto, conversões que falham e cancelamento em interfaces será retomado na unidade D, com a aula307.

## 2. Uma condição para cada campo

A aula204 apresenta >=, <=, e, ou e nao. Para aceitar R, os dois limites devem ser satisfeitos:

```portugol
logico rValido = (r >= 0 e r <= 255)
```

Os extremos 0 e 255 fazem parte do domínio. Não usar > e < para ambos. Não escrever 0 <= r <= 255: em Portugol, são duas comparações separadas.

A regra para a tripla exige que todos os campos sejam válidos:

```portugol
logico rValido = (r >= 0 e r <= 255)
logico gValido = (g >= 0 e g <= 255)
logico bValido = (b >= 0 e b <= 255)
logico valida = rValido e gValido e bValido
```

O tipo logico expressa o resultado da decisão, não uma mensagem textual. Separar os três resultados ajuda a localizar qual campo falhou.

## 3. Aceitação e rejeição

Um canal é inválido quando está abaixo de zero ou acima de 255. Uma tripla é inválida se pelo menos um de seus canais for inválido.

```portugol
logico invalida = (r < 0 ou r > 255) ou
                  (g < 0 ou g > 255) ou
                  (b < 0 ou b > 255)
```

Essa expressão equivale a nao valida. É uma aplicação das leis de De Morgan: negar uma conjunção de condições produz uma disjunção das negações. Não precisamos memorizar o nome da lei para entender a regra: basta uma falha para impedir a aceitação.

Erro frequente: r >= 0 ou r <= 255. Todo inteiro satisfaz pelo menos uma dessas duas comparações. Por exemplo, -1 satisfaz a segunda, e 256 satisfaz a primeira. O operador ou não cria o intervalo desejado.

Outro erro: exigir que os três canais estejam inválidos simultaneamente para rejeitar. Uma entrada como (18,256,205) contém somente uma falha e já deve ser rejeitada.

## 4. Testar limites, não apenas exemplos convenientes

Para cada canal, teste -1, 0, 1, 254, 255 e 256 mantendo os outros dois em valores válidos. Os resultados esperados são, respectivamente: rejeitar, aceitar, aceitar, aceitar, aceitar, rejeitar. Isso produz 18 casos de fronteira, seis por canal. Acrescente casos com todos os canais no mínimo, todos no máximo, múltiplas falhas e uma tripla comum.

| Entrada RGB | Aceitar? | Motivo |
|---|---|---|
| (18,160,205) | Sim | Três campos válidos |
| (0,0,0) | Sim | Limite inferior incluído |
| (255,255,255) | Sim | Limite superior incluído |
| (-1,160,205) | Não | Vermelho abaixo do mínimo |
| (18,256,205) | Não | Verde acima do máximo |
| (18,160,256) | Não | Azul acima do máximo |
| (-1,256,205) | Não | Duas falhas |

Testar uma única entrada inválida não verifica se todos os canais foram realmente considerados. Um teste discriminante é aquele que diferencia duas implementações: (18,160,256) distingue a regra completa de uma regra que esqueceu o azul.

## 5. Validar antes de transformar

O empacotamento RGB usa P = R×65536 + G×256 + B (aula109 e unidade B). Calcular o inteiro primeiro e testar somente se ele está entre zero e 16.777.215 não garante a validade da tripla. A entrada inválida (0,0,256) produz P=256, que também representa a tripla válida (0,1,0).

O domínio precisa ser verificado antes de empacotar, construir uma cor ou alterar o estado aceito. Rejeitar é a política escolhida nesta trilha. Limitar automaticamente 256 a 255 (saturação) ou reduzir um inteiro não negativo pelo resto da divisão por 256 (retorno ao início do intervalo; para negativos seria necessário definir a normalização) são políticas diferentes, com resultados diferentes. Só devem ser utilizadas se o requisito explicitamente pedir esse comportamento. Não apresentar uma correção silenciosa como se a entrada original fosse válida.

## 6. Candidato e estado aceito

Imagine duas áreas de informação: a tripla candidata, que a pessoa acabou de informar, e a última tripla aceita. As duas não precisam coincidir. O programa deve atualizar os três canais aceitos somente após validar o conjunto inteiro. Se a tentativa falhar, não modificar nenhum dos canais aceitos.

Fragmento ilustrativo em Portugol Studio. As entradas r, g, b já são inteiras; a leitura ou conversão não está representada. As variáveis aceitas são inicializadas uma vez, não reinicializadas a cada tentativa.

```portugol
inteiro rAceito = 18, gAceito = 160, bAceito = 205
inteiro pAceito = 1220813

// Para cada tentativa, depois de obter r, g e b:
logico valida = (r >= 0 e r <= 255) e
                (g >= 0 e g <= 255) e
                (b >= 0 e b <= 255)

se (valida)
{
    rAceito = r
    gAceito = g
    bAceito = b
    pAceito = r * 65536 + g * 256 + b
    escreva("Cor aceita")
}
senao
{
    escreva("RGB invalido: cor anterior preservada")
}
```

O trecho representa uma tentativa, não um programa completo nem uma implementação concorrente. Para simular tentativas sucessivas, repetir somente a parte posterior à inicialização, fornecendo novas entradas. Não é necessário usar laços ainda.

| Tentativa | Resultado | RGB aceito depois | P aceito |
|---|---|---|---:|
| Estado inicial | Inicialização | (18,160,205) | 1220813 |
| (18,256,205) | Rejeitada | (18,160,205) | 1220813 |
| (2,3,4) | Aceita | (2,3,4) | 131844 |
| (-1,3,4) | Rejeitada | (2,3,4) | 131844 |
| (0,0,0) | Aceita | (0,0,0) | 0 |

O conceito novo aqui é o invariante: uma propriedade que deve permanecer verdadeira nos estados observados após a inicialização e cada tentativa concluída. Neste exemplo, os três canais aceitos permanecem válidos e pAceito sempre corresponde ao empacotamento deles.

A inicialização satisfaz essa propriedade. Uma tentativa válida substitui todos os dados por um conjunto coerente; uma inválida não os altera. Portanto, o invariante permanece verdadeiro após cada tentativa neste modelo sequencial. Isso não é garantia de atomicidade em um sistema real concorrente, assunto posterior.

## 7. Atividades de aplicação

Atividades autorais opcionais; resolução manual suficiente.

### C1. Limites inclusivos

Uma regra usa r>0 e r<255, repetida para os demais canais. Dê duas triplas válidas rejeitadas indevidamente e corrija a regra.

Pista: os extremos também pertencem ao domínio.

Solução: (0,80,100) e (80,255,100), por exemplo. Usar >=0 e <=255 em cada canal, ligados por e. Aceitar outros contraexemplos que isolem os limites.

### C2. Negação correta

Para campos inteiros r,g,b, escreva uma condição que detecte pelo menos um canal inválido, sem usar nao sobre a expressão completa. Teste (0,255,1) e (0,256,1).

Pista: basta uma das seis violações de limite.

Solução: (r<0 ou r>255) ou (g<0 ou g>255) ou (b<0 ou b>255). Primeiro falso, segundo verdadeiro. A resposta deve incluir ambos os limites dos três canais.

### C3. Um teste que revela a omissão

O programa A verifica todos os canais. O programa B verifica apenas R e G. Proponha duas entradas que diferenciem os programas, uma para cada limite do campo omitido. Mantenha R e G válidos.

Pista: o defeito precisa ser isolado.

Solução: (30,40,-1) e (30,40,256). A rejeita ambas; B aceita ambas. Outras triplas equivalentes são aceitáveis.

### C4. A armadilha do inteiro final

Um conversor recebe (1,0,256), calcula P e aceita qualquer resultado entre 0 e 16777215. Calcule P e encontre uma tripla válida que produza o mesmo inteiro. Por que a política falha?

Pista: 256 é o peso do verde.

Solução: P=65536+256=65792; a tripla (1,1,0) também produz 65792. A validação do resultado não verifica o domínio dos campos originais.

### C5. Estado após quatro tentativas

O estado inicial é (18,160,205). A sequência de candidatos é (5,6,7), (5,-1,7), (255,0,128), (255,0,256). Trace o RGB aceito e P após cada tentativa segundo a política de rejeição integral.

Pista: tentativas inválidas não substituem a última cor aceita.

Solução: após 1: (5,6,7), P=329223; após 2: os mesmos valores; após 3: (255,0,128), P=16711808; após 4: os mesmos valores. Exigir coerência dos três canais e do inteiro.

### C6. Alteração parcial indevida

Um algoritmo atribui rAceito=r imediatamente após verificar R; depois detecta que G é inválido e aborta. Estado inicial (18,160,205), candidato (50,300,10). Qual estado RGB pode resultar e qual problema existe se P não for recalculado? Como corrigir?

Pista: a regra vale para a tripla inteira.

Solução: pode resultar (50,160,205) mesmo com tentativa rejeitada, enquanto P mantém 1220813 e deixa de corresponder à tripla. Validar todos os candidatos antes de qualquer alteração do estado aceito; atualizar dados derivados somente no ramo válido.

### C7. Transferência do contrato

Um formato fictício contém um campo A de quatro bits sem sinal e um campo B de dois bits sem sinal. Escreva a condição de aceitação de ambos e sugira testes de fronteira inválidos que isolem cada campo.

Pista: n bits sem sinal admitem valores de 0 a 2^n−1.

Solução: (a>=0 e a<=15) e (b>=0 e b<=3). Exemplos inválidos: (-1,1), (16,1), (7,-1), (7,4); testar também (0,0) e (15,3) como válidos. Exigir derivação dos limites e rejeição de uma falha isolada.

## 8. Síntese e continuidade

Um domínio define valores aceitáveis; operadores relacionais e lógicos transformam essa regra em decisão. Testes de fronteira ajudam a identificar erros, enquanto o invariante expressa o que deve continuar verdadeiro após cada tentativa. Validar antes de transformar evita colisões indevidas e inconsistência entre dados originais e derivados.

A unidade E tratará de pixels, tela e documento. A unidade D aplicará a separação candidato/estado às propriedades visuais Swing. Esta unidade também prepara a futura trilha Da regra de negócio ao dado válido, sem antecipar suas restrições de banco de dados.

## Registro editorial

Consultados capítulos de 202,204,109, unidade B e plano da trilha. Recuperação: tipos, operadores, limites, representação RGB. Complemento autoral: contrato de domínio, negação equivalente, testes discriminantes, rejeição integral e invariante de estado sequencial. Não foram reabertas apostilas originais nem executado Portugol Studio. Conferência do modelo lógico e dos rastreamentos em JavaScript; não certifica sintaxe ou execução no Portugol. Sem IDs de runtime; sete exercícios separados do banco transversal.
