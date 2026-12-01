# Do caractere ao arquivo — D. Strings e unidades UTF-16 em Java

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** aula307 (tipos, texto, comparação e exceções), unidades A–C.
**Áreas:** Java, representação digital e Lógica de Programação. Java SE 8 como alvo acadêmico; execução de console opcional.

## Problema condutor

Um formulário recebe um emoji e informa comprimento 2, embora a pessoa perceba um símbolo. Duas etiquetas com á parecem iguais, mas equals retorna false. Como explicar esses resultados e exportar o texto sem confundir unidades de código com bytes?

## Objetivos

- Distinguir char, String, unidade UTF-16, ponto de código e valor escalar.
- Interpretar length, codePointCount, charAt e codePointAt.
- Extrair prefixos por pontos de código sem dividir pares válidos.
- Comparar sequências exatas e formas NFC segundo contrato explícito.
- Codificar e decodificar UTF-8 com charset explícito e reconhecer entradas inválidas.
- Interpretar um programa completo e resultados de testes sem exigir execução.

## 1. Recuperação acadêmica e contrato de Java

A aula307 distingue oito tipos primitivos, String como classe, referências nulas, concatenação e comparação com equals. Recupera getText de campos Swing, trim, validação e tratamento de exceções. Os exemplos desta unidade são aprofundamentos de console; não substituem as práticas acadêmicas em JFrame.

Java char representa uma unidade de código UTF-16 de 16 bits, com valores de 0 a 65535. Uma String é imutável e oferece indexação por unidades de código UTF-16, independentemente da estratégia interna de armazenamento da implementação. Não concluir que cada String consome exatamente dois bytes físicos por unidade, nem aplicar esta representação ao Portugol.

Em UTF-16, valores escalares de U+0000 a U+FFFF usam uma unidade, exceto a faixa de substitutos. Valores suplementares usam duas: uma alta D800–DBFF seguida de uma baixa DC00–DFFF. Java permite strings com substitutos isolados; tais sequências não são UTF-16 bem formado.

| Operação | O que informa |
|---|---|
| s.length() | Número de unidades UTF-16 |
| s.codePointCount(0, s.length()) | Pontos de código segundo as regras de Java; substituto isolado conta como um |
| s.charAt(i) | Unidade UTF-16 no índice i |
| s.codePointAt(i) | Valor combinado se houver par válido começando em i; caso contrário, valor da unidade |
| s.getBytes(StandardCharsets.UTF_8).length | Bytes resultantes da codificação UTF-8, com política de substituição desta API se entrada malformada |

Não confundir essas contagens com agrupamentos de grafemas de C. Em strings válidas, codePointCount conta valores escalares; não é validador de UTF-16. null não é texto vazio: antes de chamar métodos sobre uma referência recebida de um diálogo, aplicar as verificações da aula307.

## 2. A matemática do par substituto

Para U+1F600 (😀), subtrair hexadecimal 10000: 1F600 − 10000 = F600 (62976 decimal). Separar esse resultado em dois grupos de dez bits, isto é, quociente e resto da divisão por 1024: 61 e 512. Somar o quociente a D800 e o resto a DC00.

- Unidade alta: D800 + 003D = D83D.
- Unidade baixa: DC00 + 0200 = DE00.
- Inverso: 10000 + (D83D − D800)×1024 + (DE00 − DC00) = 1F600.

Os números das fórmulas que contêm letras são hexadecimais; 1024, 61 e 512 são decimais. A recuperação aplica pesos posicionais, como em 107/108. A fórmula vale para pares válidos correspondentes a valores suplementares, não para quaisquer duas unidades.

A string Java escrita com os escapes \uD83D\uDE00 contém duas unidades, não os caracteres literais barra, u e dígitos. Escapes Unicode são interpretados na tradução do fonte Java; não são bytes UTF-8. Os exemplos usam escapes para tornar a codificação do fonte menos ambígua. Em UTF-8, o valor escalar U+1F600 é F0 9F 98 80, conforme B; D83D DE00 são valores de unidades UTF-16, não uma sequência de bytes com ordem definida.

## 3. Índices e extração

Considere String t = "A" + emoji + "B", em que emoji contém o par anterior.

| Índice UTF-16 | Unidade | Papel |
|---:|---|---|
| 0 | 0041 | A |
| 1 | D83D | Substituto alto |
| 2 | DE00 | Substituto baixo |
| 3 | 0042 | B |

length é 4; codePointCount(0,4) é 3. charAt(1) fornece D83D, codePointAt(1) fornece 1F600, codePointAt(2) fornece DE00 (começar no substituto baixo não retrocede para formar par). substring usa início inclusivo e fim exclusivo em unidades UTF-16. substring(0,2) contém A e um substituto alto isolado; substring(0,3) contém A e o emoji completo.

Para obter os dois primeiros pontos de código de uma string válida t, usar int fim = t.offsetByCodePoints(0, 2); depois t.substring(0, fim). Neste caso fim é 3. Verificar previamente referência não nula, quantidade disponível e validade quando o contrato exigir; offsetByCodePoints não valida substitutos isolados. Não chamar esse procedimento de corte de caracteres visuais: pode separar uma marca combinante da base ou interromper um agrupamento de emoji. Limite em bytes também exige outra regra.

A extração emoji.substring(0,1) demonstra uma string malformada de comprimento 1, que codePointCount conta como 1. Não exibi-la como texto nem enviá-la a um arquivo. Character.isHighSurrogate confirma a unidade isolada neste exemplo; para validação geral, percorrer unidades conferindo que cada alta é seguida por baixa e que nenhuma baixa aparece desacompanhada, ou usar um CharsetEncoder estrito.

## 4. Comparação e normalização

String.equals compara a sequência de unidades; == entre referências String compara identidade de referência, conforme 307. Em strings bem formadas, igualdade exata de unidades implica igualdade da sequência de pontos de código. A imutabilidade significa que operações como substring ou normalização não editam o objeto de origem.

Para p = "\u00E1" e q = "a\u0301", p.equals(q) é false. Normalizer.normalize(p, Normalizer.Form.NFC).equals(Normalizer.normalize(q, Normalizer.Form.NFC)) é true. NFC não apaga acento, não ignora caixa e não converte bytes. Usar a chave normalizada somente quando o contrato autorizar, como em C; preservar original e identidade do registro. Não normalizar senha ou identificador por padrão.

equalsIgnoreCase tem outra finalidade, não substitui normalização ou comparação linguística. trim em Java 8 remove unidades de valor até U+0020 nas extremidades; não é normalização Unicode nem detector de todo espaço possível. Não chamar métodos sobre null; não confundir vazio, conteúdo, formato e domínio.

## 5. Charset explícito e erros

A API StandardCharsets.UTF_8 evita depender da codificação padrão do ambiente. Para texto bem formado, s.getBytes(StandardCharsets.UTF_8) produz bytes UTF-8; new String(dados, StandardCharsets.UTF_8) recupera o texto de bytes válidos. Em ambos os sentidos, a API de conveniência pode substituir sequências malformadas: não a usar como validação estrita. Para rejeitar bytes inválidos, configurar CharsetDecoder com CodingErrorAction.REPORT para entrada malformada e caractere não mapeável. Para rejeitar strings malformadas na escrita, usar CharsetEncoder com REPORT em ambas as condições e CharBuffer.wrap(s); encode lança CharacterCodingException quando a política encontra erro. O programa abaixo codifica somente strings conhecidamente válidas, e demonstra rejeição na leitura.

byte[] guarda unidades de oito bits. byte em Java tem sinal, de -128 a 127; o padrão C3 tem interpretação sem sinal 195, mas como byte vale -61. A expressão b & 0xFF seleciona os oito bits inferiores após promoção para int e resulta em 0–255. Usamos isso para imprimir dois dígitos hexadecimais, sem reensinar toda aritmética de sinal. O cast (byte) 0xC3 preserva os oito bits inferiores para construir um exemplo inválido.

ByteBuffer.wrap fornece os bytes ao decodificador; decode(ByteBuffer) é a operação de conveniência para entrada completa. Não confundir com processamento incremental. Catch específico registra rejeição; não esconder falhas, nem prosseguir como se o texto fosse válido. Não existe promessa de quantidade universal de caracteres de substituição.

## 6. Programa completo de conferência

Arquivo TextoUnicode.java. Em IDE, criar classe Java com esse nome; se houver pacote, manter a declaração correspondente ao projeto. Nenhum JFrame, biblioteca externa, arquivo de dados ou alteração de ambiente é necessário. Para estudo escrito, ler o código e prever as saídas. Arrays agrupam amostras, for-each percorre seus elementos, métodos estáticos separam tarefas. StringBuilder acumula a anotação hexadecimal; Locale.ROOT mantém formatação independente do idioma. Não é necessário dominar essas APIs para interpretar a tabela. O método lerUtf8 propaga exceção específica; main declara essa exceção para os exemplos válidos e captura a falha esperada do último caso.

```java
import java.nio.ByteBuffer;
import java.nio.charset.CharacterCodingException;
import java.nio.charset.CodingErrorAction;
import java.nio.charset.StandardCharsets;
import java.text.Normalizer;
import java.util.Locale;

public class TextoUnicode {
    static String hex(byte[] dados) {
        StringBuilder r = new StringBuilder();
        for (byte b : dados) {
            if (r.length() > 0) r.append(' ');
            r.append(String.format(Locale.ROOT, "%02X", b & 0xFF));
        }
        return r.toString();
    }

    static String lerUtf8(byte[] dados) throws CharacterCodingException {
        return StandardCharsets.UTF_8.newDecoder()
            .onMalformedInput(CodingErrorAction.REPORT)
            .onUnmappableCharacter(CodingErrorAction.REPORT)
            .decode(ByteBuffer.wrap(dados)).toString();
    }

    public static void main(String[] args) throws CharacterCodingException {
        String[] textos = {"A", "\u00E1", "a\u0301", "\u20AC",
                           "\uD83D\uDE00", "Ol\u00E1!"};
        for (String s : textos) {
            byte[] dados = s.getBytes(StandardCharsets.UTF_8);
            System.out.printf(Locale.ROOT, "%d %d %d | %s | %b%n",
                s.length(), s.codePointCount(0, s.length()),
                dados.length, hex(dados), s.equals(lerUtf8(dados)));
        }
        String emoji = textos[4];
        System.out.printf(Locale.ROOT, "%04X %04X U+%X%n",
            (int) emoji.charAt(0), (int) emoji.charAt(1), emoji.codePointAt(0));
        String parte = emoji.substring(0, 1);
        System.out.println(parte.length() + " " + parte.codePointCount(0, parte.length()));
        System.out.println(Character.isHighSurrogate(parte.charAt(0)));
        String t = "A" + emoji + "B";
        int fim = t.offsetByCodePoints(0, 2);
        System.out.println(fim + " " + t.substring(0, fim).equals("A" + emoji));
        System.out.println(textos[1].equals(textos[2]));
        System.out.println(Normalizer.normalize(textos[1], Normalizer.Form.NFC)
            .equals(Normalizer.normalize(textos[2], Normalizer.Form.NFC)));
        byte[] invalido = {(byte) 0xC3};
        try {
            lerUtf8(invalido);
            System.out.println("ACEITO");
        } catch (CharacterCodingException e) {
            System.out.println("REJEITADO");
        }
    }
}
```

Saída efetivamente obtida no teste:

```text
1 1 1 | 41 | true
1 1 2 | C3 A1 | true
2 2 3 | 61 CC 81 | true
1 1 3 | E2 82 AC | true
2 1 4 | F0 9F 98 80 | true
4 4 5 | 4F 6C C3 A1 21 | true
D83D DE00 U+1F600
1 1
true
3 true
false
true
REJEITADO
```

Primeiras seis linhas: unidades UTF-16, pontos de código, quantidade de bytes, representação hexadecimal, igualdade após leitura estrita. Ordem das amostras: A, á, a + marca, €, 😀 e Olá!. As linhas seguintes mostram o par e valor recuperado, comprimento e contagem da parte malformada, confirmação de substituto alto, índice de fim e igualdade do prefixo, comparação exata, comparação NFC e rejeição de C3 isolado. O uso de true não confirma grafemas, fonte ou validade de qualquer texto futuro.

Teste real em OpenJDK 21.0.12.1 Debian, javac --release 8 -encoding UTF-8 TextoUnicode.java, java TextoUnicode e javap -verbose: major version 52, alvo Java 8. Compilação emitiu três avisos sobre obsolescência de source/target 8, sem erro. Não executado em JVM 8 ou NetBeans 8.2. As APIs foram conferidas na documentação Java SE 8. Não exigir executar comandos nem instalar versões.

## 7. Atividades de aplicação

Dez atividades opcionais com pistas e soluções; todos os textos são amostras fictícias.

### D1. Medidas distintas
Para á precomposto, a + U+0301 e 😀, indique length, codePointCount e bytes UTF-8.
Pista: consultar as unidades e a tabela de B.
Solução: (1,1,2), (2,2,3), (2,1,4), respectivamente.

### D2. Calcular par
Obtenha as unidades de U+10000.
Pista: subtraia 10000 hexadecimal antes de dividir por 1024 decimal.
Solução: resto e quociente zero; D800 DC00. São duas unidades, não dois valores escalares.

### D3. Índices
Na string t da seção 3, qual valor charAt(2) e codePointAt(2)?
Pista: o índice já aponta para a unidade baixa.
Solução: DE00 em ambos, com tipos de retorno char e int respectivamente. Não recuperam o emoji completo a partir desse índice.

### D4. Extrair sem dividir
Obtenha os dois primeiros pontos de código de t.
Pista: offsetByCodePoints(0,2).
Solução: fim=3; substring(0,3) contém A e 😀. Não usar substring(0,2), que divide o par.

### D5. Contagem não valida
emoji.substring(0,1) tem length e codePointCount iguais a 1. É UTF-16 bem formado?
Pista: verificar o substituto alto sem baixa.
Solução: não. Java conta a unidade isolada; não é valor escalar válido. Não exportar com substituição silenciosa.

### D6. Comparar
Qual resultado de equals para p e q da seção 4? E depois de NFC em ambos?
Pista: sequência exata versus chave derivada.
Solução: false e true. Preservar originais se o contrato exigir; não substituir comparação de identificadores arbitrariamente.

### D7. Byte com sinal
Um byte possui padrão C3. Qual valor sem sinal e qual valor como byte Java? O que retorna b & 0xFF?
Pista: 195−256.
Solução: 195, -61 e 195, respectivamente; hexadecimal C3 na anotação.

### D8. Rejeição explícita
Uma entrada completa contém apenas C3. O método lerUtf8 deve retornar texto válido?
Pista: B e CodingErrorAction.REPORT.
Solução: não; CharacterCodingException. Registrar rejeição, não interpretar caractere substituto como informação original.

### D9. Limite de bytes
Um campo aceita até cinco bytes UTF-8. Compare "A"+emoji com "A"+emoji+"B".
Pista: A e B usam um byte; emoji quatro.
Solução: 5 e 6 bytes; primeira cabe, segunda não. Não usar apenas length, que retorna 3 e 4, nem truncar no meio de um valor escalar.

### D10. Validação no formulário
Um diálogo fornece null, texto vazio ou texto bem formado com acento. A finalidade é preservar original e produzir chave NFC para comparação. Proponha sequência de decisões.
Pista: recuperar 307 e contrato de C.
Solução: tratar null como cancelamento antes de métodos, verificar vazio conforme requisito, conferir validade de sequência quando requerida, preservar original, derivar NFC separadamente e codificar UTF-8 de modo explícito; usar encoder estrito quando rejeição for exigida. Não presumir que trim ou normalização resolvam todas as regras. Nenhuma execução Swing exigida.

## 8. Síntese e continuidade

Java distingue unidades UTF-16, pontos de código, bytes e referências. Contar não é validar; extrair por pontos não garante preservação de grafemas; comparar por NFC não equivale a igualdade original. Charset explícito e tratamento de erro fazem parte do contrato de intercâmbio. E aprofundará arquivos e diagnóstico textual sem depender de D. F reunirá contratos e verificações de texto.

## Registro editorial

Reconsultada integralmente 307, seções pertinentes de A–C e planejamento. Recuperação acadêmica: tipos, comparação, concatenação, validação e exceções. Complemento autoral: matemática UTF-16, índices, charset, métodos auxiliares, programa e exercícios. Referências oficiais consultadas: [String Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/lang/String.html), [Character Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/lang/Character.html), [CharsetDecoder Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/nio/charset/CharsetDecoder.html), [Normalizer Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/text/Normalizer.html). Programa completo compilado e executado no ambiente descrito na seção 6; verificações adicionais em JavaScript de contagens, pares e estrutura. Não reabertas apostilas originais; não testados JVM 8, NetBeans, Swing ou arquivos reais. Sem alteração de manifesto, banco transversal ou runtime.
