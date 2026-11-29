# Do bit à imagem — B. Três campos em um número

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aula107 (valor posicional), aula108 (largura fixa e divisões sucessivas), aula109 (empacotamento RGB), aula203 (operações, precedência, divisão inteira e resto em Portugol Studio); unidade A.
**Áreas:** Arquitetura e Lógica de Programação. Não exige Java, compilador, operadores bit a bit ou editor de imagens.

## Problema condutor

Um programa precisa guardar os três canais de uma cor em um único inteiro, sem perder nenhum valor. Outro programa deve conseguir recuperar exatamente os mesmos canais. Como construir essa representação e demonstrar que ela funciona para qualquer tripla válida, não apenas para um exemplo?

## Objetivos

- Distinguir soma simples de empacotamento posicional e explicar colisões.
- Deduzir os pesos de cada campo de oito bits.
- Recuperar campos por quociente inteiro e resto.
- Demonstrar a reversibilidade e identificar as hipóteses necessárias.
- Interpretar limites e diagnosticar falhas de largura, ordem ou domínio.
- Traduzir o procedimento em expressões de Portugol, sem exigir execução.

## 1. Recuperação: o que já sabemos

A aula109 já apresenta a fórmula P = R×65536 + G×256 + B e a recuperação dos canais. Nesta unidade não a tratamos como descoberta inédita: vamos justificar por que funciona, relacioná-la à divisão inteira da aula203 e desenvolver um procedimento com garantias verificáveis.

Na unidade A, vimos que a tripla RGB de referência (18,160,205) corresponde a 00010010 | 10100000 | 11001101 e #12A0CD. A convenção fixa três campos inteiros sem sinal, cada qual entre 0 e 255, em ordem R,G,B.

## 2. Por que somar não é suficiente?

Considere (1,2,3) e (3,2,1). Ambas produzem soma 6. A igualdade da soma não implica igualdade das triplas. Chamamos de colisão a situação em que entradas diferentes produzem o mesmo resultado de codificação. Se apenas o 6 for guardado, não existe uma regra capaz de decidir qual das duas triplas era a original.

Há 256³ = 16.777.216 triplas possíveis. A soma simples varia de 0 a 765, inclusive: apenas 766 resultados possíveis. Logo, mesmo sem conhecer um contraexemplo particular, sabemos que não há resultados distintos suficientes para guardar todas as triplas sem colisões.

O problema não é usar adição: é atribuir o mesmo peso a informações diferentes.

## 3. Construindo campos posicionais

Em decimal, 407 significa 4×100 + 0×10 + 7. Cada posição admite dez valores e o peso da próxima posição é dez vezes maior. Vamos aplicar a mesma ideia, agora usando campos de oito bits, cada um com 256 valores possíveis.

| Campo | Posições de bits no inteiro (direita começa em 0) | Peso |
|---|---|---:|
| B | 0–7 | 1 |
| G | 8–15 | 256 |
| R | 16–23 | 65.536 |

Um campo de oito bits funciona como um algarismo de uma base 256 conceitual. Os valores de 0 a 255 são os possíveis algarismos; não precisamos inventar 256 símbolos escritos.

P = R×256² + G×256 + B.

O peso 256 reserva oito posições para B. O peso 65536 reserva dezesseis posições para G e B. Com canais válidos, nenhum campo transborda para o vizinho.

Para a cor de referência:
- R: 18×65536 = 1.179.648.
- G: 160×256 = 40.960.
- B: 205×1 = 205.
- P = 1.220.813, ou 0x12A0CD.

Os dois dígitos hexadecimais de cada canal correspondem a oito bits; a escrita de seis dígitos mantém os campos visíveis. O prefixo 0x identifica uma escrita numérica hexadecimal; # identifica a notação de cor CSS neste exemplo, não um operador matemático.

## 4. Recuperar os campos: uma divisão de cada vez

Para inteiros não negativos e divisor positivo, podemos escrever N = divisor×quociente + resto, com resto entre 0 e divisor−1. O quociente é inteiro; não arredonde para o inteiro mais próximo. Em Portugol Studio, a divisão entre inteiros usa quociente inteiro e % fornece o resto.

Divida P por 256:

1.220.813 = 256×4.768 + 205.

O resto é B. O quociente ainda guarda R e G, pois 4.768 = 256×18 + 160. Divida novamente:

4.768 = 256×18 + 160.

O novo resto é G; o quociente final é R. Recuperamos (18,160,205).

Por que o primeiro resto não contém R nem G? Porque as parcelas R×65536 e G×256 são múltiplos de 256. Só B resta, desde que B seja menor que 256. A mesma explicação vale para G na segunda divisão.

## 5. A garantia de reversibilidade

Se dois empacotamentos válidos produzirem o mesmo P, a divisão inteira por 256 terá o mesmo resto em ambos. Portanto, os canais B serão iguais. Os quocientes também serão iguais; dividindo-os novamente, os restos G e os quocientes R serão iguais. Logo, as duas triplas são idênticas.

Isso prova que não há colisões entre triplas válidas sob esta convenção. A recuperação também funciona para todo inteiro entre 0 e 16.777.215: as duas divisões produzem restos de 0 a 255 e o quociente final não ultrapassa 255. Assim, há correspondência um a um entre as triplas e esse intervalo.

O menor P é 0 (todos os canais zero); o maior é 255×65536 + 255×256 + 255 = 16.777.215 = 2²⁴−1. Há 16.777.216 valores, contando o zero. Não confundir quantidade de combinações com maior valor.

### A hipótese que não pode desaparecer

Se aceitarmos B=256, (0,0,256) produz P=256, exatamente o mesmo inteiro de (0,1,0). A primeira tripla é inválida. O transporte para o campo vizinho demonstra por que verificar apenas o inteiro final não substitui validar os canais.

Empacotar não é comprimir: três campos de oito bits ainda contêm 24 bits de informação. O tipo ou formato escolhido para armazenar P pode ocupar mais espaço. A fórmula define a ordem lógica dos campos; não determina a ordem física dos bytes na memória ou no arquivo.

## 6. Do raciocínio ao algoritmo

Fragmento ilustrativo em Portugol Studio, pressupõe r, g e b já declarados como inteiros, preenchidos e validados. Não é um programa completo.

```portugol
inteiro p, q, rRec, gRec, bRec
p = r * 65536 + g * 256 + b

bRec = p % 256
q = p / 256
gRec = q % 256
rRec = q / 256
```

Os valores intermediários e o máximo de RGB24 cabem no intervalo de um inteiro com sinal de 32 bits. Não substituir as variáveis de quociente por reais: aqui precisamos da divisão inteira. Não usar 256^2 como se ^ fosse necessariamente exponenciação na linguagem; a expressão usa a constante 65536.

O teste de ida e volta consiste em empacotar, recuperar e comparar os três campos originais com os recuperados. Testes concretos ajudam a detectar erros de implementação; a demonstração matemática justifica a propriedade para todo o domínio válido. A próxima unidade ensinará as condições de validação, antes de transformar esse fragmento em fluxo completo.

## 7. Atividades de aplicação

Atividades opcionais, autorais, resolvíveis manualmente. Consulte a pista e a resposta após tentar.

### B1. Uma codificação, dois resultados

As triplas (1,2,3) e (3,2,1) têm soma igual. Calcule P para cada uma e explique por que a soma ponderada distingue as entradas.

Pista: os pesos de R e B não são iguais.

Solução: 1×65536+2×256+3=66051 (010203 hexadecimal); 3×65536+2×256+1=197121 (030201 hexadecimal). A soma simples colide; a ponderada reserva campos distintos.

### B2. Recuperação sem olhar o hexadecimal

Receba P=786701. Recupere os canais por duas divisões inteiras, registrando quocientes e restos. Confira pelo empacotamento e escreva o hexadecimal de seis dígitos.

Pista: comece pelo resto de P dividido por 256.

Solução: 786701=256×3073+13; 3073=256×12+1. RGB (12,1,13); 12×65536+256+13=786701; #0C010D. Aceitar método equivalente que demonstre os campos e a conferência.

### B3. A passagem de um campo ao outro

Compare (0,0,255) e (0,1,0). Calcule os inteiros e explique o que acontece ao acrescentar 1 ao primeiro inteiro. Isso equivale a aumentar o azul preservando os demais canais?

Pista: o campo azul já está no máximo.

Solução: P=255 e P=256. A soma de 1 muda o azul de 255 para 0 e o verde de 0 para 1 na representação recuperada. Não é um incremento válido e isolado do canal azul.

### B4. Uma fórmula que parece correta

Um estudante usa P=R×255²+G×255+B. Construa um contraexemplo com duas triplas válidas que produzam o mesmo resultado. Explique o erro.

Pista: o peso do verde é igual ao maior valor permitido no azul.

Solução: (0,1,0) e (0,0,255) produzem 255. Cada campo tem 256 possibilidades; o peso seguinte precisa ser 256, não 255.

### B5. Um teste de ida e volta

Um algoritmo calcula corretamente P, mas recupera bRec=p%256, q=p/256, gRec=q%256, rRec=p/256. Use RGB (2,3,4) para rastrear o resultado e localizar o erro.

Pista: o vermelho precisa ser extraído do quociente que já descartou o azul.

Solução: P=131844; q=515; bRec=4, gRec=3, rRec incorreto=515. Correção rRec=q/256, que produz 2. Comparar todos os campos, não somente P ou os dois últimos.

### B6. Transferência para outro problema

Um protocolo fictício armazena três campos de quatro bits, A, B, C, cada qual entre 0 e 15. Deduza os pesos, a fórmula de empacotamento e o maior inteiro possível. Explique como recuperar os três campos.

Pista: quatro bits admitem 16 valores.

Solução: P=A×256+B×16+C; máximo 4095 (2¹²−1). C=P%16; q=quociente inteiro de P/16; B=q%16; A=quociente inteiro de q/16. A resposta deve justificar os pesos pela quantidade de padrões, não memorizar 256 de RGB.

## 8. Síntese

Cada campo possui um domínio, uma largura e uma posição. Os pesos reservam espaços que não se sobrepõem quando os valores são válidos. A divisão inteira e o resto permitem recuperar os campos e demonstrar a reversibilidade.

Na unidade C, estudaremos como impedir valores fora do domínio antes de qualquer atualização do estado ou empacotamento. Essa conexão entre representação e validação também será recuperada nas trilhas Da regra de negócio ao dado válido e Quando os números não são exatos.

## Registro editorial

Consultados os capítulos relevantes das aulas107,108,109,203 e a unidade A. A fórmula e a recuperação básica já constam da aula109; o complemento desta unidade é a dedução por base 256, demonstração de unicidade, análise de colisões e transbordamento de campos, algoritmo de ida e volta e transferência para campos de outra largura. Exemplos e exercícios autorais. Não foram reabertas apostilas originais nem executado Portugol Studio. Conferência numérica e teste exaustivo do modelo inteiro em JavaScript registrados na publicação; não equivalem a teste de execução em Portugol. Sem IDs de runtime ou inclusão no banco transversal.
