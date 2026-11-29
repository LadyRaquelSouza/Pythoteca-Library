# Do bit à imagem — D. Da cor ao componente

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aula109 (RGB), aula304 (componentes e propriedades), aula305 (eventos e EDT), aula307 (conversão e validação), aula310 (Color e estado visual); unidades B e C. A unidade E é recomendada, mas não obrigatória.
**Áreas:** Arquitetura, Lógica e Java. Exemplos compatíveis com a API Java 8; execução opcional.

## Problema condutor

Como transformar três números digitados em uma cor visível, sem perder os valores originais, sem deixar a interface incoerente e sem confundir transparência da cor com a pintura do componente?

## Objetivos

- Relacionar a tripla, o inteiro RGB24 e um objeto Color.
- Interpretar ARGB32, incluindo o sinal de um int Java.
- Distinguir alfa da cor e propriedade opaque do Swing.
- Validar texto, conversão e domínio antes de atualizar componentes.
- Rastrear eventos e verificar consistência entre cor, texto e representação.

## 1. Da representação ao objeto

A aula310 apresenta java.awt.Color, constantes e propriedades Swing. Recuperamos a tripla (18,160,205) da unidade A e o inteiro 1220813 (0x12A0CD) da unidade B.

```java
import java.awt.Color;

// Dentro de um método:
Color cor = new Color(18, 160, 205);
int r = cor.getRed();
int g = cor.getGreen();
int b = cor.getBlue();
int p = r * 65536 + g * 256 + b;
```

Color representa uma cor; criar o objeto não pinta a tela. Os argumentos são int, embora cada canal esteja limitado a 0–255. Não usar byte com a expectativa de aceitar diretamente 255: em Java, byte é um tipo com sinal. Color é imutável: mudar a cor de um componente significa atribuir outro objeto Color à propriedade, não modificar a cor original.

O construtor Color(int rgb) interpreta os 24 bits inferiores como RGB e cria uma cor opaca. Assim new Color(0x12A0CD) e new Color(18,160,205) descrevem os mesmos canais e alfa 255.

## 2. Um quarto campo: alfa

O canal alfa representa opacidade no modelo adotado. Com oito bits, 0 indica transparência completa e 255 opacidade completa; 128 corresponde aproximadamente à metade da opacidade. Não é uma quarta primária de luz.

```java
Color translucida = new Color(18, 160, 205, 128);
int alfa = translucida.getAlpha(); // 128
```

Em um modelo simplificado de composição sobre fundo opaco, usando diretamente os códigos dos canais, a contribuição da fonte é a = A/255. Para cada canal, resultado = a × fonte + (1−a) × fundo. Arredondamos ao inteiro mais próximo para este exercício. Para a cor de referência com alfa 128 sobre branco (255,255,255), obtemos aproximadamente (136,207,230); sobre preto, (9,80,103). O modelo ilustra composição, não promete reproduzir exatamente uma implementação ou composição em luz linear. O RGB da fonte permanece (18,160,205); a aparência composta depende do fundo.

## 3. RGB24 e ARGB32

A unidade B reservou três campos de oito bits. O contrato ARGB32 de Color.getRGB() reserva quatro na ordem lógica A,R,G,B, do mais significativo ao menos significativo. Apesar do nome getRGB, esse método inclui alfa.

| Campo | Peso no inteiro sem sinal equivalente |
|---|---:|
| A | 16777216 |
| R | 65536 |
| G | 256 |
| B | 1 |

Para a referência opaca, os campos são FF 12 A0 CD, isto é, 0xFF12A0CD. A interpretação sem sinal vale 4279410893. Java int possui sinal de 32 bits: o mesmo padrão representa -15556403. O sinal negativo não indica cor inválida. Se o bit mais significativo está ligado, a interpretação com sinal é o valor sem sinal menos 4294967296 (2³²). Essa relação é um complemento introdutório; a representação de negativos será aprofundada na trilha Quando os números não são exatos.

```java
int argb = cor.getRGB();
long semSinal = Integer.toUnsignedLong(argb);
Color recuperada = new Color(argb, true);
```

O segundo argumento true informa que o inteiro inclui alfa. Com false, o construtor ignora o campo superior e usa alfa 255. Não confundir ordem lógica ARGB com ordem física dos bytes, nem com a notação CSS de oito dígitos #RRGGBBAA.

Exemplo: alfa 128 resulta em 0x8012A0CD, cujo equivalente sem sinal é 2148704461 e cujo int com sinal vale -2146262835. O RGB24 continua 1220813.

Não é preciso usar operadores bit a bit nesta unidade. Para fins de cálculo, podemos obter o inteiro sem sinal com A×16777216 + P usando aritmética long no Java; o multiplicador precisa ser long para evitar overflow intermediário: a * 16777216L + p.

## 4. Cor e pintura não são a mesma propriedade

Na aula310, setBackground altera o fundo, setForeground altera a cor do conteúdo e setText altera a informação textual. Um JLabel normalmente não é opaco. setOpaque(true) declara que o componente pinta toda sua área; não altera o alfa de um Color. setOpaque(false) também não transforma automaticamente todo o conteúdo em transparente.

Para a prévia opaca, use um rótulo com fundo de alfa 255 e setOpaque(true). Não prometer que atribuir um fundo semitransparente a um componente opaco produz composição correta em Swing: a pintura depende do componente, UI delegate e hierarquia. Para ensinar alfa, basta o modelo de composição do capítulo 2; uma prévia gráfica real de transparência pode utilizar pintura explícita e será aprofundamento posterior.

A cor do texto deve ser decidida em relação ao fundo efetivamente exibido. Nesta unidade, o exemplo limita-se a um fundo de prévia opaco, com texto informativo em rótulo separado de fundo branco e texto preto. Isso evita uma regra improvisada de contraste. Não depender exclusivamente da cor para comunicar o resultado.

## 5. Da entrada candidata à cor aceita

A aula307 distingue ausência, formato e domínio. A unidade C separou candidatos e estado aceito. Em Java, getText fornece String. Antes de criar Color, verificar ausência, tentar converter e validar a faixa.

O fragmento abaixo é um método de uma classe JFrame já criada no NetBeans, não um programa independente. Pressupõe import java.awt.Color; e campos txtR, txtG, txtB (JTextField), lblAmostra, lblCodigo, lblMensagem (JLabel). O método pode ser chamado pelo evento Aplicar. A inicialização abaixo ocorre uma vez após initComponents, não a cada clique. lblCodigo e lblMensagem são rótulos separados, com aparência legível no formulário.

```java
// Campo da classe:
private Color corAceita = new Color(18, 160, 205);

// Chamar atualizarPrevia(corAceita) uma vez após initComponents().

private boolean canalValido(int n) {
    return n >= 0 && n <= 255;
}

private void aplicarCor() {
    String sr = txtR.getText();
    String sg = txtG.getText();
    String sb = txtB.getText();

    if (sr == null || sg == null || sb == null ||
        sr.trim().isEmpty() || sg.trim().isEmpty() ||
        sb.trim().isEmpty()) {
        lblMensagem.setText("Preencha os tres canais");
        return;
    }

    int r, g, b;
    try {
        r = Integer.parseInt(sr.trim());
        g = Integer.parseInt(sg.trim());
        b = Integer.parseInt(sb.trim());
    } catch (NumberFormatException e) {
        lblMensagem.setText("Informe numeros inteiros");
        return;
    }

    if (!canalValido(r) || !canalValido(g) || !canalValido(b)) {
        lblMensagem.setText("Canais devem estar entre 0 e 255");
        return;
    }

    Color candidata = new Color(r, g, b);
    atualizarPrevia(candidata);
    lblMensagem.setText("Cor aceita");
}

private void atualizarPrevia(Color cor) {
    corAceita = cor;
    lblAmostra.setOpaque(true);
    lblAmostra.setBackground(cor);
    int p = cor.getRed() * 65536
          + cor.getGreen() * 256 + cor.getBlue();
    lblCodigo.setText(String.format(java.util.Locale.ROOT, "RGB (%d,%d,%d) | #%06X",
        cor.getRed(), cor.getGreen(), cor.getBlue(), p));
}
```

String.format usa Locale.ROOT para uma representação estável independente da configuração regional; %d para inteiros decimais e %06X para hexadecimal em maiúsculas com largura mínima seis, completada por zeros. Como p está no intervalo RGB24, o resultado tem exatamente seis dígitos. O método auxiliar concentra as alterações para que a amostra e o código se refiram à mesma cor. O objeto aceito é a fonte do estado; não precisamos guardar simultaneamente três inteiros e um código mutável.

O evento Swing é tratado na EDT, conforme aula305. Os cálculos são curtos. A propriedade de coerência é esperada após cada tratamento concluído no modelo normal de execução; não é uma transação atômica com rollback de exceções arbitrárias. Caso o evento venha de um diálogo cancelável, null pode significar cancelamento e deve ser tratado antes de chamar trim. JTextField normalmente retorna String não nula.

## 6. Rastrear uma sequência, não apenas um clique

| Candidato | Resultado | Código aceito após a tentativa |
|---|---|---|
| Estado inicial | Inicializado | #12A0CD |
| ("0","0","0") | Aceito | #000000 |
| ("255","256","0") | Rejeitado: domínio | #000000 |
| ("18","azul","205") | Rejeitado: formato | #000000 |
| ("255","255","255") | Aceito | #FFFFFF |
| (" ","0","0") | Rejeitado: ausência | #FFFFFF |
| ("3","16","5") | Aceito | #031005 |

A mensagem de erro pode mudar sem que a cor aceita mude. O invariante exige que a amostra e o código continuem coerentes com corAceita; não exige que todos os rótulos permaneçam inalterados. Testar também preto → branco → outra cor ajuda a descobrir propriedades visuais esquecidas.

## 7. Atividades de aplicação

Sete atividades autorais opcionais, resolvíveis por leitura e cálculo.

### D1. Objeto ou aparência?

Após executar new Color(18,160,205), a janela não muda. Explique e indique uma alteração para um JLabel de prévia opaca.

Pista: criar objeto não atribui propriedade.
Solução: chamar lblAmostra.setOpaque(true) e lblAmostra.setBackground(cor), com cor de alfa 255; a criação isolada não muda componente. Não confundir foreground com background.

### D2. O inteiro negativo

Um Color opaco tem RGB (255,255,255). Escreva ARGB em hexadecimal e as interpretações sem sinal e com sinal de 32 bits. O valor negativo torna a cor inválida?

Pista: quatro campos FF.
Solução: 0xFFFFFFFF, 4294967295 sem sinal, -1 com sinal; branco opaco válido. getRGB inclui alfa.

### D3. Alfa e fundo

Uma cor (200,100,0) com alfa 128 é composta sobre fundo preto e depois branco pelo modelo simplificado. Calcule os canais arredondados e explique por que os resultados diferem.

Pista: a=128/255.
Solução: preto (100,50,0); branco (227,177,127). RGB da fonte não mudou; o fundo contribui para o resultado. Aceitar valores aproximados com método explícito.

### D4. O construtor esquecido

Um programa grava getRGB de uma cor com alfa 64 e recupera com new Color(valor). A transparência é preservada?

Pista: comparar construtores.
Solução: não; Color(int rgb) usa alfa 255. Para preservar alfa ARGB, new Color(valor,true). Não mudar o contrato dos bytes.

### D5. A ordem da validação

Para uma entrada String potencialmente nula, compare entrada.trim().isEmpty() || entrada==null com entrada==null || entrada.trim().isEmpty(). Qual é segura e por quê? Ela garante formato inteiro?

Pista: curto-circuito da esquerda para a direita.
Solução: segunda segura para null; primeira pode lançar NullPointerException. Ainda é necessário interpretar formato e verificar domínio.

### D6. Coerência entre componentes

O estado aceito é #12A0CD. Uma tentativa ("3","16","5") muda o fundo para #031005, mas o rótulo permanece #12A0CD. Uma tentativa inválida vem depois. Qual invariante foi violado e qual correção estrutural sugere?

Pista: dados derivados devem ser atualizados juntos.
Solução: fundo e código deixaram de representar o mesmo objeto aceito; centralizar atualização de ambos no ramo válido, com uma fonte de estado. A tentativa inválida não deve esconder nem corrigir silenciosamente a inconsistência anterior.

### D7. Opaco não é alfa

Um colega chama setOpaque(false) e espera que getAlpha da cor de fundo retorne zero. Avalie a conclusão e indique como representar uma cor de alfa zero.

Pista: propriedade do componente e campo do objeto são distintos.
Solução: setOpaque não modifica Color; new Color(r,g,b,0) representa alfa zero. A pintura real do componente ainda depende da configuração; não prometer transparência visual automática.

## 8. Síntese e continuidade

A representação RGB24 é uma codificação de três campos. Color acrescenta a possibilidade de alfa, e getRGB retorna o padrão ARGB32, interpretado como int com sinal. Uma interface transforma objetos e propriedades em aparência, mas precisa validar entradas e preservar coerência de estado.

Na unidade F, especificaremos uma aplicação integradora com validação, conversões, prévia e relatório, sem exigir execução. O aprofundamento sobre contraste acessível ficará na trilha Interfaces que comunicam; estados e transições na trilha Da decisão ao evento.

## Registro editorial

Consultados módulos109,304,305,307,310, unidade C e plano da trilha. Recuperação: RGB, componentes, eventos, validação e Color. Complemento autoral: ARGB32, interpretação com sinal, alfa, composição simplificada, distinção opaque/alfa, atualização centralizada e rastreamento. Exemplos e exercícios novos; cálculos conferidos programaticamente. Não reabertas apostilas originais, não executado Java/Swing, não testada pintura real. Sete exercícios separados do banco transversal; sem IDs de runtime.
