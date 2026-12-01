# Do caractere ao arquivo — F. Projeto integrador: intercâmbio de texto verificável

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** unidades A–E; nenhuma aula-base adicional.
**Áreas:** Arquitetura, Lógica de Programação, Java, Sistemas Operacionais e Tecnologia da Informação. Projeto opcional; solução escrita equivalente à execução.

## Problema condutor

Uma oficina fictícia precisa intercambiar etiquetas textuais entre dois sistemas. O receptor exige um contrato de bytes e linhas; a equipe quer identificar etiquetas canonicamente equivalentes sem perder as sequências originais ou a identidade dos registros. Há também arquivos de diagnóstico com problemas distintos. Preparar uma entrega verificável, sem editar dados reais.

## 1. Contrato de intercâmbio

A tarefa tem duas fases: validar cada etiqueta como campo independente e montar um lote de seis registros. Todas as entradas são fictícias, já fornecidas como sequência de pontos ou bytes; não coletar dados pessoais.

| Regra | Contrato didático |
|---|---|
| R1 | Campo recebido como sequência completa de bytes UTF-8; decodificação estrita, sem substituição silenciosa. |
| R2 | Campo não vazio, não começa com U+FEFF, não contém CR nem LF; máximo de oito bytes UTF-8, inclusive. |
| R3 | Preservar sequência original; não aplicar trim, remoção de acentos, mudança de caixa ou normalização ao conteúdo exportado. |
| R4 | Para comparar etiquetas, criar chave NFC derivada; igualdade exata e equivalência canônica são relatadas separadamente. Não fundir registros. |
| R5 | IDs fixos R01 a R06, fornecidos pelo cenário; únicos, comparados exatamente. Cada linha do lote contém ID, ponto e vírgula ASCII e etiqueta original. |
| R6 | Lote UTF-8 sem BOM, LF entre linhas, sem terminador final. Ordem R01 a R06; nenhum registro inválido entra no lote. |
| R7 | Preservar fontes e originais; verificar ida e volta estrita, tamanho e sequência esperada antes de propor gravação em novo destino autorizado. |

O limite de oito bytes se aplica somente à etiqueta, não ao ID, ao separador ou à linha. O delimitador é apenas o primeiro ponto e vírgula após o ID fixo; a etiqueta ocupa todo o restante da linha. Não é especificação de CSV genérico. R2 é política de treino: não afirma que outros controles ou espaços sejam proibidos, nem que a validação constitua proteção de segurança universal. Não exigir outras regras não declaradas. Caso um lote obrigatório contenha entrada inválida, rejeitar sua preparação até esclarecer/corrigir a fonte; não omitir silenciosamente o registro. Nesta tarefa, os seis registros de referência são válidos; X1–X7 são testes independentes, nunca membros do lote.

## 2. Entrega 1 — inventário e representações

Antes de consultar a solução, construir tabela de pontos de código, unidades UTF-16 e bytes para as etiquetas.

| ID | Etiqueta | Sequência fornecida |
|---|---|---|
| R01 | Cafe | U+0043 U+0061 U+0066 U+0065 |
| R02 | Café precomposto | U+0043 U+0061 U+0066 U+00E9 |
| R03 | Cafe seguido de acento agudo combinante | U+0043 U+0061 U+0066 U+0065 U+0301 |
| R04 | € 7 | U+20AC U+0020 U+0037 |
| R05 | A😀 | U+0041 U+1F600 |
| R06 | A seguido de alfa grego maiúsculo | U+0041 U+0391 |

Descrições como precomposto e seguido de não fazem parte da etiqueta. A sequência explícita é autoridade para o exercício, mesmo que o editor apresente as duas escritas de Café da mesma maneira. Em R06 o segundo símbolo não é A latino. Explicar por que R02 e R03 são canonicamente equivalentes, por que R01, sem acento, não é canonicamente equivalente a R02 e R03, com acento, e por que os símbolos visualmente semelhantes de R06 não são intercambiáveis.

Entregar seis linhas de inventário e uma matriz resumida: número de valores exatos, número de chaves NFC e identidade dos registros agrupados. Explicar por que a contagem de unidades UTF-16 não determina o número de bytes.

## 3. Entrega 2 — previsão e montagem do lote

Construir a representação de cada etiqueta em hexadecimal, conferir a largura UTF-8 e calcular a quantidade de bytes por linha. O prefixo R01; tem bytes 52 30 31 3B; os demais mudam apenas o último algarismo do ID. Cada prefixo ocupa quatro bytes. Entre seis linhas existem cinco separadores 0A, sem 0A adicional no fim. Não incluir espaços da anotação hexadecimal no conteúdo.

Entregar a representação completa por linha, tamanho total e explicação de como verificar o lote sem alterar as etiquetas. Prever separadamente a diferença de tamanho se todos os separadores fossem CRLF; se fosse incluída assinatura inicial; se apenas R03 fosse substituído por sua NFC. As três variantes são independentes, não autorizadas pelo contrato R3/R6.

## 4. Entrega 3 — processamento e casos de rejeição

Prever antes de consultar o programa:

| Caso independente | Entrada completa |
|---|---|
| X1 | C3 |
| X2 | EF BB BF 41 |
| X3 | 41 0D 0A 42 |
| X4 | Sequência vazia |
| X5 | Texto 123456789 (ASCII) |
| X6 | Dois 😀 consecutivos |
| X7 | String Java contendo somente unidade D83D |

Classificar X1–X6 como UTF-8 inválido, válido mas rejeitado pelo contrato, ou aceito. X7 é entrada da etapa de codificação, não um byte UTF-8: deve ser rejeitada pelo encoder estrito. Explicar por que getBytes sozinho não é teste de validade de uma String malformada.

Programa opcional completo Intercambio.java. Os métodos codificar e ler usam REPORT para rejeitar erros, sem substituir conteúdo. ByteBuffer retornado pelo encoder fornece remaining bytes; get copia exatamente essa região. aceitar valida apenas o campo, não o lote, pois o lote usa LF como separador. Os conjuntos HashSet contam valores distintos pela igualdade das strings; não armazenam ou substituem os seis registros originais. O lote é construído em StringBuilder, na ordem fornecida. IDs são gerados pela posição fixa e não constituem validação de IDs arbitrários. Arrays, laços e conjuntos são apoio autoral; interpretar resultados por escrito é suficiente. Nenhuma gravação de arquivo, entrada externa ou mudança de configuração. Não é um importador de produção nem parser de lote.

```java
import java.nio.ByteBuffer;
import java.nio.CharBuffer;
import java.nio.charset.*;
import java.text.Normalizer;
import java.util.*;

public class Intercambio {
    static byte[] codificar(String s) throws CharacterCodingException {
        ByteBuffer b = StandardCharsets.UTF_8.newEncoder()
            .onMalformedInput(CodingErrorAction.REPORT)
            .onUnmappableCharacter(CodingErrorAction.REPORT)
            .encode(CharBuffer.wrap(s));
        byte[] r = new byte[b.remaining()];
        b.get(r);
        return r;
    }
    static String ler(byte[] b) throws CharacterCodingException {
        return StandardCharsets.UTF_8.newDecoder()
            .onMalformedInput(CodingErrorAction.REPORT)
            .onUnmappableCharacter(CodingErrorAction.REPORT)
            .decode(ByteBuffer.wrap(b)).toString();
    }
    static boolean aceitar(byte[] b) throws CharacterCodingException {
        String s = ler(b);
        return !s.isEmpty() && !s.startsWith("\uFEFF")
            && s.indexOf('\r') < 0 && s.indexOf('\n') < 0
            && b.length <= 8;
    }
    public static void main(String[] args) throws CharacterCodingException {
        String[] textos = {"Cafe", "Caf\u00E9", "Cafe\u0301",
            "\u20AC 7", "A\uD83D\uDE00", "A\u0391"};
        Set<String> exatas = new HashSet<String>();
        Set<String> canonicas = new HashSet<String>();
        StringBuilder lote = new StringBuilder();
        for (int i = 0; i < textos.length; i++) {
            String s = textos[i];
            byte[] b = codificar(s);
            if (!aceitar(b) || !ler(b).equals(s)) throw new AssertionError(i);
            exatas.add(s);
            canonicas.add(Normalizer.normalize(s, Normalizer.Form.NFC));
            if (i > 0) lote.append('\n');
            lote.append(String.format(Locale.ROOT, "R%02d;", i + 1)).append(s);
            System.out.printf(Locale.ROOT, "R%02d %d %d %d%n", i+1,
                s.length(), s.codePointCount(0,s.length()), b.length);
        }
        byte[] saida = codificar(lote.toString());
        System.out.println("CHAVES " + exatas.size() + " " + canonicas.size());
        System.out.println("LOTE " + saida.length + " " + ler(saida).equals(lote.toString()));
        byte[][] casos = {{(byte)0xC3}, {(byte)0xEF,(byte)0xBB,(byte)0xBF,65},
            {65,13,10,66}, {}, codificar("123456789"), codificar("\uD83D\uDE00\uD83D\uDE00")};
        for (int i=0; i<casos.length; i++) {
            try {
                System.out.println("X"+(i+1)+" "+(aceitar(casos[i])?"ACEITO":"CONTRATO"));
            } catch (CharacterCodingException e) {
                System.out.println("X"+(i+1)+" UTF8_INVALIDO");
            }
        }
        try {
            codificar("\uD83D");
            throw new AssertionError("substituto aceito");
        } catch (CharacterCodingException e) {
            System.out.println("X7 UTF16_INVALIDO");
        }
    }
}
```

## 5. Entrega 4 — diagnóstico e relatório

Casos de suporte independentes, sem intervenção real:

| Caso | Evidência fornecida |
|---|---|
| Y1 | Origem declarada UTF-8; bytes 43 61 66 C3 A9; leitor ISO-8859-1 apresenta CafÃ© |
| Y2 | Origem declarada ISO-8859-1; bytes 43 61 66 E9; destino exige UTF-8 |
| Y3 | Origem declarada UTF-8; bytes F0 9F 98 (entrada completa) |
| Y4 | Bytes E2 82 AC, leitura U+20AC; caixa em uma fonte, euro em visualização alternativa |
| Y5 | Bytes 41 42, origem sem declaração; leitores UTF-8 e ISO-8859-1 mostram AB |
| Y6 | Documento de origem DOCX; solicitante apenas renomeou para TXT |

Para cada caso indicar evidência, hipótese sustentada, informação ausente, decisão proporcional e reteste possível. Y1 exige corrigir interpretação antes de qualquer conversão; Y2 tem contrato de origem conhecido; Y3 requer rejeição, sem inventar o byte faltante; Y4 separa conteúdo de fonte; Y5 não permite identificar a origem apenas pela leitura; Y6 exige distinguir formato e extensão. Não misturar a política de oito bytes das etiquetas com arquivos de suporte que possuem outro contrato.

Relatório final: contrato R1–R7; inventário; lote previsto; testes X1–X7; fichas Y1–Y6; limitações e autoavaliação. Se executar opcionalmente o programa, registrar versão e saída; se não, identificar resultados como previstos. Não sobrescrever arquivos, nem presumir que uma transformação tenha recuperado dados perdidos.

## 6. Solução de referência e teste

### Inventário

| ID | Unidades UTF-16 | Pontos de código | Bytes UTF-8 | Hexadecimal da etiqueta |
|---|---:|---:|---:|---|
| R01 | 4 | 4 | 4 | 43 61 66 65 |
| R02 | 4 | 4 | 5 | 43 61 66 C3 A9 |
| R03 | 5 | 5 | 6 | 43 61 66 65 CC 81 |
| R04 | 3 | 3 | 5 | E2 82 AC 20 37 |
| R05 | 3 | 2 | 5 | 41 F0 9F 98 80 |
| R06 | 2 | 2 | 3 | 41 CE 91 |

R02/R03: igualdade exata false; chaves NFC iguais, ambas Café precomposto. R01 é distinto pelo acento ausente; R06 tem A latino e alfa grego, não equivalentes canonicamente. Seis valores exatos, cinco chaves NFC, seis registros preservados. A letra acentuada é precomposta em R02 e representada por base mais marca combinante em R03; nenhuma é necessariamente errada.

### Lote de referência

Cada linha da anotação abaixo termina em 0A quando esse byte é mostrado; as quebras visuais da anotação não representam bytes adicionais.

```text
52 30 31 3B 43 61 66 65 0A
52 30 32 3B 43 61 66 C3 A9 0A
52 30 33 3B 43 61 66 65 CC 81 0A
52 30 34 3B E2 82 AC 20 37 0A
52 30 35 3B 41 F0 9F 98 80 0A
52 30 36 3B 41 CE 91
```

Etiquetas: 4+5+6+5+5+3=28 bytes. Prefixos: 6×4=24. Separadores: 5. Total=57. CRLF independente: 62 bytes; BOM independente: 60; normalizar somente R03 independente: 56. São variantes não conformes. A igualdade após leitura estrita confirma a ida e volta da sequência construída, não a origem de qualquer arquivo recebido nem a aparência de fontes.

### Testes de referência

| Caso | Resultado | Justificativa |
|---|---|---|
| X1 | UTF8_INVALIDO | C3 truncado |
| X2 | CONTRATO | UTF-8 válido; U+FEFF inicial proibido |
| X3 | CONTRATO | UTF-8 válido; CR e LF proibidos no campo |
| X4 | CONTRATO | UTF-8 vazio válido; campo vazio proibido |
| X5 | CONTRATO | Nove bytes, excede limite |
| X6 | ACEITO | Oito bytes, exatamente o limite |
| X7 | UTF16_INVALIDO | Substituto alto isolado, rejeitado ao codificar |

Saída efetivamente obtida com o programa completo:

```text
R01 4 4 4
R02 4 4 5
R03 5 5 6
R04 3 3 5
R05 3 2 5
R06 2 2 3
CHAVES 6 5
LOTE 57 true
X1 UTF8_INVALIDO
X2 CONTRATO
X3 CONTRATO
X4 CONTRATO
X5 CONTRATO
X6 ACEITO
X7 UTF16_INVALIDO
```

Ambiente de teste: OpenJDK 21.0.12.1 Debian; javac --release 8 -encoding UTF-8 Intercambio.java; java Intercambio; javap -verbose confirmou major version 52. Três avisos de obsolescência de source/target 8, sem erro. Execução em JVM 21, não JVM 8 ou NetBeans. Arquivo fonte temporário do teste; nenhum arquivo de entrada/saída de dados foi manipulado pelo programa. O programa não valida toda a gramática de lotes externos; verifica campos fornecidos e constrói o lote fixo, com ida e volta.

### Diagnóstico de referência

| Caso | Decisão e reteste proposto |
|---|---|
| Y1 | Interpretar bytes originais como UTF-8, obter Café; não gravar CafÃ©. Conferir sequência e origem; o leitor errado não alterou necessariamente os bytes. |
| Y2 | Decodificar ISO-8859-1 para Café e codificar UTF-8: 43 61 66 C3 A9. Conferir cinco bytes, leitura estrita e original preservado e resultado gravado em destino separado. |
| Y3 | Rejeitar truncamento; solicitar fonte íntegra se disponível. Não reconstruir por adivinhação. |
| Y4 | Limitação de apresentação apoiada pelas evidências; não substituir símbolo, não atribuir a fonte específica sem investigação. |
| Y5 | Origem indeterminada; solicitar contrato/metadados. Não declarar conversão necessária. |
| Y6 | Renomeação não converte DOCX. Preservar arquivo, usar exportação apropriada quando autorizada, conferir conteúdo e perda de formatação; não interpretar pacote inteiro como UTF-8. |

Esses retestes de suporte são propostas ou interpretações de evidências fornecidas, não operações realizadas. Não prometer recuperação de informação perdida.

## 7. Rubrica de autoavaliação

| Competência | Evidência mínima | Retomar |
|---|---|---|
| Representação | Seis inventários com pontos, unidades e bytes coerentes | A,B,D |
| Contrato | Regras R1–R7 separadas de hipóteses e de validação estrutural | B,C,E |
| Comparação | Seis registros, seis valores exatos e cinco chaves NFC | C,D |
| Serialização | 57 bytes, cinco LF, nenhuma assinatura nem terminador final | B,E |
| Validação | Sete testes classificados, encoder/decoder estritos compreendidos | B,D |
| Diagnóstico e preservação | Seis decisões justificadas, sem inferir recuperação ou trocar fonte por adivinhação | C,E |

Marcar demonstrado, revisar ou ainda não realizado. Aceitar solução escrita correta sem executar Java. Não exigir a criação de um importador genérico, interface gráfica ou manipulação de arquivos. O projeto não acrescenta obrigação de prática em Word/Writer.

## 8. Síntese e continuidade

Intercâmbio verificável depende de contrato, sequência, codificação, identidade e tratamento de erro. Preservar original e criar representação derivada quando necessário são decisões de finalidade, não licença para alterar dados. A contagem de bytes não é a contagem de caracteres percebidos. A aparência não identifica a sequência. O projeto integra as cinco disciplinas sem reensinar isoladamente suas aulas.

Próxima etapa editorial: auditoria integral da sexta Multidisciplina. Depois, Quando os números não são exatos aprofundará sinal, limites e precisão.

## Registro editorial

Reconsultados planejamento e seções pertinentes de A–E. Projeto autoral com oito capítulos, quatro entregas, seis registros, sete testes de rejeição/limite, seis casos de suporte e seis critérios de autoavaliação. Referências técnicas e acadêmicas recuperadas das unidades anteriores, sem reabrir apostilas originais. Programa Java compilado e executado no ambiente descrito; conferência independente em JavaScript das sequências, contagens, contrato simplificado, comparação e lote. Não testados JVM 8, NetBeans, Word, Writer, fontes ou arquivos reais de dados. Sem alteração de manifesto, banco transversal ou runtime.
