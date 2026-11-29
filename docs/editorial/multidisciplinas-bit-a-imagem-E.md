# Do bit à imagem — E. Pixels, tela e documento

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aula109 (pixels e profundidade), aula403 (escala e resolução), aula503 (imagens, formas, recorte e disposição), aula501 (formatos, zoom e impressão), unidade A. Aula502 e aula504 consultadas como referências complementares de layout e acessibilidade, sem exigir conclusão integral delas.
**Áreas:** Arquitetura, Sistemas Operacionais e Tecnologia da Informação. Não exige Java, Word, Windows, editor de imagens ou execução de código.

## Problema condutor

Uma imagem de 1200 × 800 pixels é inserida em um relatório. A pessoa reduz sua largura na página, aumenta o zoom do documento e muda a escala do sistema. A imagem parece diferente a cada operação. Quais informações realmente mudaram? Como reduzir seu custo de armazenamento sem confundir aparência com dados? E como prever a nitidez de uma versão impressa?

## Objetivos

- Distinguir matriz de pixels, profundidade, dimensão de exibição, resolução de tela, escala e zoom.
- Calcular dados brutos de cor com hipóteses explícitas e unidades coerentes.
- Diferenciar redimensionamento de exibição, reamostragem, recorte e compressão.
- Calcular densidade efetiva de pixels em uma dimensão impressa e preservar proporção.
- Escolher intervenções de acordo com o objetivo e conferir os resultados sem destruir originais.

## 1. Da tripla à matriz

Na unidade A, a cor RGB (18,160,205) representava três campos de oito bits. Uma imagem rasterizada reúne muitas amostras de cor em uma grade de largura W e altura H. Cada pixel tem uma posição na grade; em nosso modelo simples, cada posição recebe três bytes de cor.

Uma imagem de 1200 × 800 possui 960.000 pixels. Se todos os pixels tiverem a mesma cor de referência, a matriz continua com 960.000 posições. A repetição da cor pode permitir uma codificação comprimida eficiente, mas não reduz por si só a quantidade de posições da matriz.

Uma forma vetorial, por outro lado, pode descrever uma região preenchida com essa cor por geometria e propriedades, sem guardar uma tripla para cada posição de uma grade fixa. Ao exibir ou rasterizar a forma, é necessário produzir amostras adequadas ao destino. Nem todo objeto gráfico de um documento é puramente vetorial; não deduza a estrutura interna apenas pela aparência.

## 2. Contabilidade dos dados

A aula109 apresenta RGB24 como três bytes por pixel. Vamos sistematizar o cálculo:

Dados brutos = W × H × bytes por pixel.

Hipóteses: imagem rasterizada, campos de oito bits, sem compressão, sem preenchimento de linhas, sem cabeçalhos, paletas ou metadados. Para RGBA8, consideramos quatro campos de oito bits, sendo A um canal de opacidade. Não assumir que toda imagem de 32 bits tenha alfa.

| Matriz | Pixels | RGB24 | RGBA32 |
|---|---:|---:|---:|
| 1200 × 800 | 960.000 | 2.880.000 B | 3.840.000 B |
| 600 × 400 | 240.000 | 720.000 B | 960.000 B |
| 300 × 200 | 60.000 | 180.000 B | 240.000 B |

Usaremos MB decimal (1 MB = 1.000.000 B) e, quando indicado, MiB binário (1 MiB = 1.048.576 B). O primeiro RGB24 corresponde a 2,88 MB ou aproximadamente 2,75 MiB. Converter as unidades não muda o número de bytes.

Reduzir para metade da largura e da altura por reamostragem deixa um quarto dos pixels, não metade, quando ambas as dimensões admitem essa divisão inteira; em dimensões ímpares, considerar o arredondamento escolhido. Mantendo o mesmo modelo de cor, os dados brutos caem 75%. Essa relação é geométrica: W/2 × H/2 = WH/4.

O tamanho de um PNG, JPEG ou DOCX real não pode ser deduzido dessa fórmula. Formato, conteúdo, compressão, metadados e opções de exportação podem influenciar. O documento contém outros elementos além da imagem. O valor calculado é uma referência para a matriz, não uma previsão exata do arquivo.

## 3. Cinco operações que não são equivalentes

| Operação | O que modifica | O que não modifica necessariamente |
|---|---|---|
| Redimensionar objeto na página | Dimensão de apresentação | Matriz da imagem e arquivo incorporado |
| Zoom do documento | Ampliação da visualização na janela | Dimensões da página ou matriz |
| Escala do sistema | Tamanho aparente de elementos da interface | Quantidade física de pixels da tela e matriz original |
| Reamostrar imagem | Dimensões da matriz e valores amostrados | Dimensão física escolhida na página |
| Recortar | Região selecionada ou exibida | Dados excluídos do arquivo, se o recorte for apenas visual |

Em uma reamostragem para 600 × 400, novas amostras são calculadas a partir da imagem de origem. Reduzir pode descartar detalhes; ampliar pode criar novos pixels por interpolação, mas não garante recuperar detalhes que a origem não registrou.

Um recorte retira da região exibida as partes externas. Se efetivamente gerarmos uma nova matriz com a área recortada, a quantidade de pixels poderá diminuir. Em um documento editável, o recorte pode conservar dados ocultos. Não presumir que informações privadas tenham sido removidas apenas porque não aparecem na página. Para compartilhar uma imagem sanitizada, produzir uma cópia separada contendo somente a região permitida, conferir pixels, metadados e ausência de prévias ou dados sensíveis na cópia, e inserir somente essa versão em um documento limpo; verificar também o documento final.

Compressão é ainda outra operação: modifica a codificação dos dados. Uma codificação sem perdas permite reconstruir os dados de imagem originais que foram codificados; uma com perdas pode alterar amostras para reduzir espaço. PNG normalmente usa compressão sem perdas; JPEG fotográfico usual usa compressão com perdas. Não há proporção fixa de redução, e converter para PNG não recupera detalhes já perdidos. Transparência requer formato e configuração adequados; não presumir que todo JPEG mantenha alfa.

## 4. Tela, escala e zoom

A aula403 distingue resolução configurada da tela e escala da interface. Uma tela com resolução configurada 1920 × 1080 possui uma área de saída de 2.073.600 pixels nesse modo. Se a escala passar de 100% para 150%, elementos compatíveis podem aparecer maiores, sem acrescentar pixels físicos à tela.

No modelo ideal de escala uniforme, 100 unidades lógicas corresponderiam a 150 pixels de saída a 150%; uma área de 1920 × 1080 pixels corresponderia aproximadamente a 1280 × 720 unidades lógicas. Arredondamento, suporte do aplicativo e configuração de monitores podem alterar o comportamento real. Não usar esse modelo para inferir dimensões exatas de uma captura ou documento.

O zoom do Word muda a visualização da página, não suas margens nem tamanho do papel (aula501). Uma imagem pode parecer pequena ou grande na tela sem sofrer nenhuma alteração na matriz ou na dimensão impressa. A resolução de tela também não é a resolução da imagem: uma imagem pode possuir mais pixels que a área disponível para mostrá-la, e o visualizador adapta a apresentação.

## 5. Da matriz ao papel

A aula503 trata redimensionamento, recorte e disposição de imagens; a aula501 diferencia zoom e impressão. Como aprofundamento autoral, vamos calcular a densidade efetiva de pixels (PPI, pixels por polegada) quando uma imagem ocupa uma dimensão física.

PPI horizontal = largura em pixels / largura impressa em polegadas.

PPI vertical = altura em pixels / altura impressa em polegadas.

1 polegada = 2,54 cm. Não confundir PPI da imagem com DPI (pontos por polegada) da impressora, que descreve um aspecto do mecanismo de impressão. Também não confundir a densidade calculada com um metadado de resolução gravado no arquivo.

A matriz de 1200 × 800 tem proporção 3:2. Se ocupar 6 × 4 polegadas (15,24 × 10,16 cm), a densidade é 200 PPI nos dois eixos. Se o mesmo objeto for exibido com 3 × 2 polegadas, a densidade efetiva é 400 PPI, mantendo a matriz. Se a matriz for reamostrada para 600 × 400 e ocupar 3 × 2 polegadas, retorna a 200 PPI. Não há um limiar universal de qualidade; finalidade, distância de leitura, conteúdo, impressão e origem importam.

Se a imagem de 1200 × 800 for forçada a preencher 6 × 6 polegadas sem recorte, seus eixos sofrem fatores diferentes: ela fica distorcida. Para preservar proporção, usar 6 × 4 ou ajustar a região por recorte deliberado. Não confundir preencher um quadrado com preservar integralmente a imagem.

## 6. Estudo de caso: uma figura em três versões

Um relatório precisa de uma figura retangular com uma amostra da cor de referência e uma legenda textual RGB (18,160,205). A legenda comunica o valor mesmo a quem não distingue bem a cor.

Versão original: 1200 × 800 RGB24. Versão de apresentação: mesma matriz exibida com 3 × 2 polegadas. Versão de distribuição: nova matriz de 600 × 400, exibida com 3 × 2 polegadas.

| Versão | Dados brutos | PPI efetivo | Observação |
|---|---:|---:|---|
| Original a 6 × 4 pol. | 2.880.000 B | 200 | Matriz completa |
| Apresentação a 3 × 2 pol. | 2.880.000 B | 400 | Só dimensão na página mudou, sob hipótese de não reamostrar |
| Distribuição a 3 × 2 pol. | 720.000 B | 200 | Nova matriz, possível perda de detalhes |

Se o objetivo for apenas ajustar o layout, redimensionar o objeto pode bastar. Se for reduzir o arquivo de distribuição, considerar reamostragem ou compressão apropriada, salvar separadamente e medir o arquivo resultante; conferir legibilidade e transparência. Se for omitir informação sensível, gerar e verificar uma cópia recortada independente. Se a dificuldade for ler a tela, ajustar zoom ou escala sem alterar a imagem original.

Prática opcional: em um editor disponível, crie ou use uma imagem fictícia, faça uma cópia reamostrada e compare dimensões e tamanho real em bytes. Não instalar software nem alterar arquivo importante. No Word, se disponível, conferir dimensão da figura e prévia de impressão; não presumir que o aplicativo preserve sempre a matriz, pois opções de compressão/exportação variam. Esta unidade não apresenta um procedimento específico de menu para Word ou Writer.

## 7. Atividades de aplicação

Oito atividades autorais, opcionais e resolvíveis sem executar programas.

### E1. Dados brutos e unidades

Calcule pixels e bytes de uma imagem de 1600 × 900 em RGB24 e RGBA32. Expresse em MB decimais.

Pista: primeiro multiplique largura e altura.

Solução: 1.440.000 pixels; RGB 4.320.000 B = 4,32 MB; RGBA 5.760.000 B = 5,76 MB. Explicitar ausência de compressão e preenchimento.

### E2. Metade em cada eixo

Uma matriz RGB24 de 800 × 600 é reamostrada para 400 × 300. Calcule os dados brutos antes/depois e a redução percentual.

Pista: a área depende dos dois eixos.

Solução: 1.440.000 B e 360.000 B; redução de 1.080.000 B, ou 75%.

### E3. Três mudanças visuais

A imagem de 1200 × 800 permanece incorporada sem reamostragem. O usuário reduz sua largura e altura pela metade na página, aumenta zoom do Word de 100% para 200% e escala do sistema de 100% para 125%. Quais operações mudam o tamanho físico previsto da figura na página? Quais mudam a matriz?

Pista: distinguir documento, visualização e dados.

Solução: somente redimensionar o objeto muda sua dimensão prevista na página; nenhuma das três muda a matriz sob a hipótese declarada. Zoom e escala mudam visualização/interface. Não concluir tamanho final do arquivo.

### E4. A mesma figura em dois tamanhos

Uma imagem de 1500 × 1000 ocupa 5 × 10/3 polegadas, mantendo proporção. Calcule PPI nos dois eixos. Se a largura impressa passar a 10 polegadas com proporção preservada, qual PPI?

Pista: dividir pixels por polegadas, não multiplicar.

Solução: 300 PPI em ambos; depois 150 PPI em ambos (altura 20/3 pol.). Não confundir PPI com DPI de impressora.

### E5. Recorte e privacidade

Uma captura fictícia contém 1000 × 600 pixels, com uma região autorizada de 400 × 300. A pessoa recorta visualmente a figura no documento e pretende compartilhar o arquivo editável. É suficiente? Calcule dados brutos RGB24 da região se uma nova matriz for criada.

Pista: ocultar não é remover.

Solução: não é possível garantir remoção por recorte visual; criar cópia independente apenas da região autorizada e conferir antes de inserir/compartilhar. Nova matriz: 120.000 pixels, 360.000 B de cor sob as hipóteses usuais.

### E6. Escala não cria pixels

Uma tela permanece configurada em 1920 × 1080 ao passar para escala de 150%. Calcule o número de pixels do modo configurado e a área lógica aproximada no modelo uniforme. A mudança aumenta resolução física?

Pista: dividir cada dimensão por 1,5 para o modelo lógico.

Solução: 2.073.600 pixels; aproximadamente 1280 × 720 unidades lógicas. Não aumenta pixels físicos; comportamento de aplicações pode variar.

### E7. Escolher a intervenção

Um relatório tem uma fotografia muito grande em bytes, um ícone que precisa conservar transparência e um diagrama que fica serrilhado ao ampliar. Sugira uma intervenção distinta para cada caso, com uma verificação.

Pista: objetivos diferentes pedem tratamentos diferentes.

Solução de referência: foto, reamostrar ou ajustar compressão em uma cópia e conferir tamanho/qualidade; ícone, preservar alfa em formato compatível (por exemplo PNG) e conferir em fundo diferente; diagrama, preferir forma vetorial quando apropriado e conferir exportação/ampliação. Não prometer tamanho exato nem qualidade automática.

### E8. Conferir uma alegação

Duas imagens RGB24 de 600 × 400, uma uniforme e outra com muitos detalhes, foram gravadas com compressão sem perdas. Um colega afirma que necessariamente possuem o mesmo tamanho de arquivo, pois têm o mesmo número de pixels. Avalie.

Pista: matriz bruta e codificação comprimida são níveis diferentes.

Solução: ambas têm 720.000 B de dados brutos no modelo; seus arquivos podem ter tamanhos diferentes pela compressibilidade dos padrões e outros elementos. Medir os arquivos é necessário para conhecer o tamanho real.

## 8. Síntese e continuidade

Uma imagem não é seu tamanho na página, nem a resolução de uma tela, nem seu tamanho em disco. A matriz representa amostras; o documento organiza sua apresentação; o sistema exibe; o formato codifica. Separar essas camadas permite escolher uma operação pelo efeito pretendido e verificar o resultado correto.

A próxima unidade na ordem recomendada é D, Da cor ao componente: a mesma tripla será relacionada a objetos Java, opacidade e propriedades visuais. O canal alfa será aprofundado ali. O tema de acessibilidade será retomado em Interfaces que comunicam; formatos, armazenamento e segurança em outras trilhas.

## Registro editorial

Consultados capítulos de aula109,403,503,501 e referências complementares de 502,504, além do plano da trilha. Conteúdo recuperado: RGB24, pixels, escala, resolução, zoom, recorte e dimensões de objetos. Aprofundamento autoral: contabilidade de dados em camadas, reamostragem, densidade efetiva de pixels, distinções de compressão e recorte seguro, escolha e verificação de intervenções. Não reabertas apostilas originais. Exemplos e exercícios novos, cálculos conferidos programaticamente; não medidos arquivos reais, não executado Word ou Windows e não testadas opções específicas de exportação. Oito exercícios separados do banco transversal, sem IDs de runtime.
