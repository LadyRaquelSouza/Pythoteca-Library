# Do arquivo ao dado persistente — C. Gravação e recuperação

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas303,307,402,601,602; A e B. Etapa 5. Entrega escrita suficiente; Java opcional.

## Objetivos

- Transformar registros em bytes segundo um contrato.
- Diferenciar leitura, decodificação, análise de campos e validação.
- Recuperar um estado candidato completo sem publicar resultados parciais.
- Distinguir arquivo ausente, ilegível, inválido e estado vazio válido.
- Entender leitura limitada e fechamento de recursos.

## 1. Da representação em memória ao snapshot

A aula 303 distingue objetos, referências, duração e encapsulamento; 307 ensina conversões, validação e exceções; 402 trata arquivos; 601 e 602 distinguem contexto, metadados, aplicação, esquema e estado. O formato P01 e os mecanismos de leitura/escrita a seguir são aprofundamentos autorais. Não é necessário conhecer outra Multidisciplina.

Um snapshot é uma representação de um estado em um momento. No P01, cada item possui ID 1–9999, descrição de 1–40 caracteres ASCII (letras, algarismos e espaços simples internos) e quantidade 0–999. IDs únicos, até 20 itens; ordem de apresentação em memória não precisa coincidir com a ordem de gravação. O formato de arquivo é uma escolha de implementação, não o próprio objeto nem um banco de dados.

Uma referência de objeto não é um identificador persistente. Ao recuperar dados, podem ser criados objetos diferentes dos originais, representando os mesmos valores. Não gravar endereços de memória nem depender da identidade de referências entre execuções. A serialização aqui é textual e explícita, não serialização nativa de objetos Java.

## 2. Contrato de bytes e representação canônica

Formato P01 v1: UTF-8 estrito, sem BOM, LF obrigatório inclusive no fim; primeira linha P01; cada linha seguinte id;descricao;quantidade. Números em decimal ASCII sem sinal ou zeros iniciais, exceto quantidade zero; IDs em ordem crescente. Sem linhas vazias. Limite de 2048 bytes antes de decodificar; até 20 registros. Exemplo:

```text
P01
1;Cabo USB;3
2;Adaptador;0
```

Cada linha termina em LF (byte 0A hexadecimal). O exemplo contém 31 bytes: cabeçalho 4, primeira linha 13, segunda 14. O estado vazio válido contém quatro bytes (50 30 31 0A em hexadecimal). Não confundir arquivo de zero bytes com inventário sem itens. O limite de bytes é uma defesa de leitura; com as restrições atuais, 20 registros de até 50 bytes mais cabeçalho cabem nele. Não é necessário preencher todo o limite.

Uma representação canônica escolhe uma forma única para o mesmo conjunto válido de itens. Ordenar IDs, fixar a codificação e os separadores permite comparar bytes de snapshots equivalentes. A restrição ASCII da descrição é decisão didática, não limitação do UTF-8. Espaços, acentos e CRLF não devem ser corrigidos silenciosamente; outra versão poderia adotar regras diferentes.

## 3. Validar em camadas

Primeiro limitar bytes; depois decodificar UTF-8 estritamente, analisar estrutura e verificar domínios, unicidade e ordem. Em Java, new String(bytes, UTF_8) pode substituir sequências inválidas; para o contrato, usar CharsetDecoder com CodingErrorAction.REPORT. ByteBuffer.wrap fornece os bytes ao decodificador. Decodificação bem-sucedida não garante formato P01.

split com segundo argumento -1 preserva campos vazios finais: importante para distinguir campo ausente, linha final e separador excedente. Uma expressão regular descreve sequências permitidas; [0-9] restringe dígitos ASCII, {0,3} indica zero a três repetições e + uma ou mais. matches verifica a cadeia inteira. A alternativa 0|[1-9][0-9]{0,2} aceita quantidade canônica. Integer.parseInt converte texto; validar gramática antes da conversão evita aceitar formas proibidas pelo contrato. equals compara conteúdo de String.

Validar todos os registros antes de publicar: começar lista candidata vazia, conferir cada item, rejeitar qualquer violação; só retornar candidato completo após o fim. Não utilizar trim para corrigir descrições ou números: espaços proibidos devem ser rejeitados. Uma lista local que falhou não deve substituir o estado anterior.

## 4. Arquivo, fluxo e limite de leitura

Path representa caminho; Files fornece operações de arquivos. InputStream.read retorna byte como int de 0 a 255 ou -1 para fim; 0 é um byte válido, não fim. ByteArrayOutputStream acumula bytes em memória; toByteArray devolve uma cópia. A leitura de até limite+1 permite detectar excesso sem carregar um arquivo arbitrariamente grande. O exemplo usa leitura byte a byte para clareza e tamanho pequeno, não para desempenho de arquivos grandes.

try-with-resources fecha recursos mesmo quando uma exceção sai do bloco; cada declaração no cabeçalho representa recurso fechável. IOException indica falha de I/O ou rejeição de formato no exemplo; NoSuchFileException distingue ausência quando o provedor a informa. AccessDeniedException pode indicar negação de acesso. Não usar exists como prova de legibilidade nem converter toda IOException em estado vazio. Outros erros podem depender do provedor.

Uma gravação de arquivo novo pode usar Files.write com CREATE_NEW e WRITE: rejeitar destino existente em vez de sobrescrever. Isso não garante gravação atômica ou ausência de arquivo parcial diante de falha. A substituição segura do snapshot principal é assunto da unidade D; aqui só se grava arquivo novo de laboratório e se simula corrupção em arquivo próprio.

## 5. Exemplo completo Java 8

ArrayList mantém coleção ordenada de referências; List é interface de lista; Arrays.asList cria lista de tamanho fixo, e new ArrayList<>(itens) cria nova estrutura. Os itens imutáveis podem ser compartilhados sem mudança de campos. sort com Comparator.comparingInt ordena pela chave inteira; i -> i.id é expressão lambda que recebe item e devolve ID. StringBuilder acumula texto, append acrescenta partes; getBytes com UTF_8 codifica explicitamente. O exemplo pressupõe lista não nula e itens não nulos criados pelo construtor; não é uma API pública geral de cadastro.

Salvar como SnapshotP01.java. O programa testa ida/volta, rejeições de formato, limites e leitura de arquivo temporário. Não recebe caminhos externos nem acessa documentos pessoais. A substituição com TRUNCATE_EXISTING no teste é intencionalmente restrita ao arquivo recém-criado pelo próprio programa, para simular um arquivo grande inválido; não é implementação de salvamento de produção.

```java
import java.io.*;
import java.nio.ByteBuffer;
import java.nio.charset.*;
import java.nio.file.*;
import java.util.*;

public class SnapshotP01 {
    static final int LIMITE = 2048;
    static final class Item {
        final int id, quantidade;
        final String descricao;
        Item(int id, String descricao, int quantidade) {
            if (id < 1 || id > 9999 || quantidade < 0 || quantidade > 999
                    || descricao == null || descricao.length() > 40
                    || !descricao.matches("[A-Za-z0-9]+( [A-Za-z0-9]+)*"))
                throw new IllegalArgumentException("Item invalido");
            this.id = id;
            this.descricao = descricao;
            this.quantidade = quantidade;
        }
    }
    static byte[] codificar(List<Item> itens) {
        if (itens.size() > 20) throw new IllegalArgumentException("Limite de itens");
        List<Item> ordem = new ArrayList<>(itens);
        ordem.sort(Comparator.comparingInt(i -> i.id));
        StringBuilder texto = new StringBuilder("P01\n");
        int anterior = 0;
        for (Item i : ordem) {
            if (i.id <= anterior) throw new IllegalArgumentException("ID repetido");
            texto.append(i.id).append(';').append(i.descricao)
                 .append(';').append(i.quantidade).append('\n');
            anterior = i.id;
        }
        byte[] bytes = texto.toString().getBytes(StandardCharsets.UTF_8);
        if (bytes.length > LIMITE) throw new IllegalArgumentException("Tamanho");
        return bytes;
    }
    static List<Item> decodificar(byte[] bytes) throws IOException {
        if (bytes.length > LIMITE) throw new IOException("Tamanho");
        String texto = StandardCharsets.UTF_8.newDecoder()
            .onMalformedInput(CodingErrorAction.REPORT)
            .onUnmappableCharacter(CodingErrorAction.REPORT)
            .decode(ByteBuffer.wrap(bytes)).toString();
        String[] linhas = texto.split("\n", -1);
        if (linhas.length < 2 || !linhas[0].equals("P01")
                || !linhas[linhas.length-1].isEmpty() || linhas.length-2 > 20)
            throw new IOException("Estrutura");
        List<Item> candidato = new ArrayList<>();
        int anterior = 0;
        for (int n = 1; n < linhas.length-1; n++) {
            String[] campos = linhas[n].split(";", -1);
            if (campos.length != 3 || !campos[0].matches("[1-9][0-9]{0,3}")
                    || !campos[2].matches("0|[1-9][0-9]{0,2}"))
                throw new IOException("Campos");
            try {
                Item i = new Item(Integer.parseInt(campos[0]), campos[1],
                                  Integer.parseInt(campos[2]));
                if (i.id <= anterior) throw new IOException("Ordem ou duplicata");
                candidato.add(i);
                anterior = i.id;
            } catch (IllegalArgumentException e) {
                throw new IOException("Dominio", e);
            }
        }
        return candidato;
    }
    static List<Item> ler(Path caminho) throws IOException {
        try (InputStream in = Files.newInputStream(caminho);
             ByteArrayOutputStream out = new ByteArrayOutputStream()) {
            for (int n = 0; n <= LIMITE; n++) {
                int b = in.read();
                if (b == -1) return decodificar(out.toByteArray());
                if (n == LIMITE) throw new IOException("Tamanho");
                out.write(b);
            }
            throw new AssertionError();
        }
    }
    static int testes;
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError("Falha " + (testes+1));
        testes++;
    }
    static byte[] utf8(String s) { return s.getBytes(StandardCharsets.UTF_8); }
    static void rejeitar(byte[] bytes) {
        try {
            decodificar(bytes);
            throw new AssertionError("Snapshot invalido aceito");
        } catch (IOException esperado) { testes++; }
    }
    public static void main(String[] args) throws IOException {
        List<Item> itens = Arrays.asList(new Item(2,"Adaptador",0),
                                         new Item(1,"Cabo USB",3));
        byte[] bytes = codificar(itens);
        conferir(Arrays.equals(bytes, utf8("P01\n1;Cabo USB;3\n2;Adaptador;0\n")));
        conferir(Arrays.equals(bytes, codificar(decodificar(bytes))));
        conferir(decodificar(utf8("P01\n")).isEmpty());
        conferir(Arrays.equals(codificar(Collections.<Item>emptyList()), utf8("P01\n")));
        conferir(decodificar(utf8("P01\n9999;X;999\n")).get(0).quantidade == 999);
        String[] invalidos = {"", "P01", "P02\n", "\uFEFFP01\n", "P01\r\n",
            "P01\n\n", "P01\n1;X;0", "P01\n0;X;0\n", "P01\n01;X;0\n",
            "P01\n10000;X;0\n", "P01\n1;X;00\n", "P01\n1;X;-1\n",
            "P01\n1;X;1000\n", "P01\n1; X;0\n", "P01\n1;X ;0\n",
            "P01\n1;X  Y;0\n", "P01\n1;X;0;2\n", "P01\n1;;0\n",
            "P01\n1;X;0\n1;Y;1\n", "P01\n2;X;0\n1;Y;1\n",
            "P01\n1;X;\n", "P01\n1;X;0\r\n", "P01\n1;Caf\u00e9;0\n",
            "P01\n1;12345678901234567890123456789012345678901;0\n"};
        for (String s : invalidos) rejeitar(utf8(s));
        rejeitar(new byte[]{(byte)0xc3, (byte)0x28});
        rejeitar(new byte[2049]);
        List<Item> vinte = new ArrayList<>();
        for (int i=1; i<=20; i++) vinte.add(new Item(i,"X",i));
        conferir(decodificar(codificar(vinte)).size() == 20);
        String excesso = new String(codificar(vinte), StandardCharsets.UTF_8) + "21;X;0\n";
        rejeitar(utf8(excesso));
        Path pasta = Files.createTempDirectory("p01-c-");
        Path arquivo = pasta.resolve("inventario.txt");
        try {
            try {
                ler(arquivo);
                throw new AssertionError("Ausencia ignorada");
            } catch (NoSuchFileException esperado) { testes++; }
            Files.write(arquivo, bytes, StandardOpenOption.CREATE_NEW, StandardOpenOption.WRITE);
            conferir(Arrays.equals(bytes, codificar(ler(arquivo))));
            Files.write(arquivo, new byte[2049], StandardOpenOption.TRUNCATE_EXISTING,
                        StandardOpenOption.WRITE);
            try {
                ler(arquivo);
                throw new AssertionError("Limite ignorado");
            } catch (IOException esperado) { testes++; }
        } finally {
            Files.deleteIfExists(arquivo);
            Files.delete(pasta);
        }
        System.out.println(testes + " verificacoes aprovadas");
    }
}
```

A execução de referência prevista é javac -encoding UTF-8 SnapshotP01.java (JDK 8), ou javac --release 8 -encoding UTF-8 SnapshotP01.java (JDK moderno compatível com alvo 8), seguida de java SnapshotP01. O teste anuncia 36 verificações se todas passarem; o CI confirmará a execução. Não exige NetBeans nem ambiente interno Pythoteca.

## 6. Publicação de estado e tratamento de falhas

Considere M contendo item 1 com quantidade 3. Uma leitura recupera duas linhas válidas, mas a terceira repete o ID da primeira. Se a aplicação inserir cada linha diretamente em M, já terá alterado o estado antes de descobrir o problema. O leitor do exemplo retorna apenas a lista candidata integral. O chamador pode atribuir M à lista retornada somente após sucesso; a avaliação do lado direito precisa concluir antes da atribuição. Se ler lançar IOException, a referência anterior não é substituída.

Arquivo ausente: oferecer criação explícita de novo estado, sem presumir que toda falha significa primeira execução. Arquivo vazio inválido: informar violação do formato. Arquivo válido P01 sem registros: recuperar lista vazia. Acesso negado: informar falha de acesso, não sobrescrever ou elevar privilégios automaticamente. Dados inválidos: preservar arquivo para diagnóstico e estado anterior, sem corrigir ou salvar por cima automaticamente.

O leitor não assegura que outra aplicação não altere o arquivo durante a leitura; o recorte pressupõe pasta controlada, sem concorrência ou links simbólicos. Um arquivo válido pode ainda estar desatualizado ou conter fatos incorretos. O projeto não pretende garantir autenticidade. Backup, restauração e consistência de gravação serão abordados nas próximas unidades.

## 7. Atividades de aplicação

### C1. Referência
Recuperar um item com mesmo ID e valores significa recuperar a mesma instância Java?
Pista: identidade em memória versus dados.
Solução: não; pode ser nova instância representando os mesmos valores.

### C2. Estado vazio
Quantos bytes tem P01 sem itens?
Pista: cabeçalho e LF.
Solução: quatro; 50 30 31 0A em hexadecimal.

### C3. Ordem
Itens de ID 7, 2 e 4 devem aparecer em qual ordem no snapshot?
Pista: canonicidade.
Solução: 2, 4, 7.

### C4. Número
Quantidade 007 pode ser convertida em int; é válida no P01?
Pista: domínio versus gramática.
Solução: não; a representação canônica seria 7.

### C5. Descrição
"Cabo  USB" é válida?
Pista: espaços internos simples.
Solução: não; dois espaços consecutivos violam o contrato.

### C6. Codificação
UTF-8 válido contendo descrição Café é aceito?
Pista: distinguir codificação e domínio.
Solução: não; a descrição do P01 está restrita a ASCII.

### C7. BOM
Um arquivo UTF-8 começa com BOM antes de P01. Aceitar?
Pista: cabeçalho literal.
Solução: não.

### C8. Linha final
Arquivo termina imediatamente após a quantidade do último item. Válido?
Pista: LF final.
Solução: não.

### C9. Leitura
InputStream.read devolve 0. O fluxo terminou?
Pista: valor do byte versus sentinela.
Solução: não; fim é -1.

### C10. Limite
Ler até 2049 bytes detecta arquivo maior que 2048 sem ler tudo?
Pista: byte adicional.
Solução: sim; ao observar o 2049º byte, rejeitar.

### C11. Campos
Linha 1;X; possui três campos ao preservar vazios. Válida?
Pista: quantidade obrigatória.
Solução: não; terceiro campo vazio.

### C12. Duplicata
Linhas 1;X;0 e 1;Y;1 podem coexistir?
Pista: ID único.
Solução: não.

### C13. Contagem
21 itens distintos com campos válidos são aceitos?
Pista: limite de registros.
Solução: não.

### C14. Estado anterior
M contém quantidade 5; leitura candidata termina com erro na terceira linha. Qual M?
Pista: publicar somente após retorno.
Solução: permanece quantidade 5.

### C15. Ausência
NoSuchFileException e arquivo de zero bytes são equivalentes?
Pista: ausência versus conteúdo existente.
Solução: não; distinguir criação explícita de erro de formato.

### C16. Gravação
CREATE_NEW pode substituir arquivo existente?
Pista: condição de criação.
Solução: não; a operação deve falhar se o destino já existe.

### C17. Recursos
Uma IOException ocorre dentro do try-with-resources. É necessário fechar manualmente o InputStream nesse caso?
Pista: fechamento automático.
Solução: não; o mecanismo tenta fechar os recursos declarados.

### C18. Canonicidade
Duas listas de itens iguais em valores, mas em ordem diferente, devem gerar bytes diferentes?
Pista: ordenação antes de codificar.
Solução: não, desde que ambas sejam válidas.

## 8. Síntese e continuidade

Persistência exige contrato explícito de bytes e recuperação. O leitor limita recursos, decodifica estritamente, interpreta campos, valida estado completo e devolve candidato. Gravar arquivo novo não resolve substituição de versão existente. Em D, estudaremos como preservar consistência durante a gravação com temporário e substituição atômica condicionada ao provedor.

## Registro editorial

Reconsultados capítulos pertinentes de [303](../../modules/aula303.json), [307](../../modules/aula307.json), [402](../../modules/aula402.json), [601](../../modules/aula601.json), [602](../../modules/aula602.json). Apostilas originais não reabertas. Formato e exemplo autorais; programa registrado no CI Java, execução ainda pendente. 36 verificações previstas, não resultados observados. Sem JVM 8 real, NetBeans ou runtime interno; sem teste de perda de energia ou substituição atômica. Manifestos, runtime e banco transversal preservados.
