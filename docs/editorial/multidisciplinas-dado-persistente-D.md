# Do arquivo ao dado persistente — D. Consistência durante a gravação

**Estado:** complemento editorial; não distribuído no manifesto.
**Bases:** aulas303,307,608; unidade C. Etapa 5. Entrega escrita suficiente, Java opcional.

## Objetivos

- Diferenciar validação, consistência, atomicidade e durabilidade.
- Analisar falhas antes, durante e depois da substituição de um arquivo.
- Preparar snapshot completo em arquivo temporário no mesmo diretório.
- Tratar falhas explicitamente, sem apagar a versão anterior como estratégia de recuperação.
- Testar efeitos sobre estado e arquivos, não apenas mensagens.

## 1. Recuperação e contrato de atualização

A aula 303 aborda encapsulamento e referências; 307 distingue validação e exceções; 608 trata integridade de domínio, entidade, referências e transações. A aplicação dessas ideias a snapshots de arquivo é aprofundamento autoral. Uma transação de SGBD oferece mecanismos específicos; nosso protocolo de um arquivo não equivale a uma transação de banco.

Na unidade C, SnapshotP01 codifica um conjunto válido em bytes canônicos e recupera uma lista candidata completa. Agora queremos substituir a versão gravada P, sem publicar conteúdo parcialmente escrito. Considere uma aplicação com M=quantidade 5 e P=quantidade 3. Salvar é tentar tornar P correspondente a M; não é apagar P antes de confirmar que há novo conteúdo preparado.

A edição em memória pode existir sem gravação bem-sucedida. Definir política de confirmação: informar sucesso somente quando a operação de substituição retornar normalmente. Em caso de falha, manter M para permitir diagnóstico; não afirmar automaticamente que P está intacto em toda falha possível.

## 2. Por que sobrescrever diretamente é arriscado

Abrir o destino com truncamento pode reduzir seu comprimento a zero antes de escrever o primeiro byte. Se a escrita parar na metade, a versão antiga pode já ter sido perdida. Um novo arquivo com cabeçalho e registros parcialmente escritos pode inclusive coincidir com um snapshot formalmente válido, mas representar estado incompleto. Validação de formato não detecta toda perda de informação.

| Estratégia | Risco ou propriedade |
|---|---|
| Truncar destino e escrever diretamente | Pode destruir versão anterior antes de concluir |
| Apagar destino e depois renomear temporário | Intervalo sem destino e perda possível se renomeação falhar |
| Preparar temporário e solicitar substituição atômica | Reduz exposição a conteúdo intermediário, condicionada ao provedor |
| Manter backup independente e verificado | Permite estratégia adicional de recuperação; não substitui consistência de escrita |

Não confundir copiar sobre destino com substituição atômica. Não usar exclusão prévia como fallback para renomeação recusada.

## 3. Preparar antes de publicar

Sequência do P01:

1. Validar todos os itens e codificar bytes canônicos antes de criar arquivo.
2. Criar temporário único no diretório do destino.
3. Escrever o snapshot completo no temporário e fechar a escrita.
4. Solicitar substituição atômica do destino.
5. Confirmar sucesso após retorno normal.
6. Em falha tratável, tentar remover apenas temporário pertencente à operação; preservar diagnóstico.

Mesmo diretório evita um cruzamento óbvio de sistemas de arquivos, mas não garante suporte a operação atômica. Um nome fixo como inventario.tmp pode conflitar com arquivos anteriores; Files.createTempFile cria arquivo com nome único. Não usar diretório compartilhado, destino arbitrário, links simbólicos ou concorrência neste laboratório. Essas são hipóteses, não defesa contra modificações externas de caminhos.

A validação do candidato deve preceder qualquer mudança no destino. Encapsular escrita em método próprio ajuda a garantir que interface ou chamador não façam alterações fora do protocolo.

## 4. Atomicidade e durabilidade são distintas

Files.move com ATOMIC_MOVE solicita operação atômica ao provedor. Se não suportada, pode lançar AtomicMoveNotSupportedException. Com ATOMIC_MOVE, as demais opções são ignoradas segundo o contrato da API; quando o alvo existe, substituição ou falha depende da implementação. Acrescentar REPLACE_EXISTING expressa intenção, mas não torna a substituição garantida. Não executar fallback não atômico. Em caso de falha inesperada, propagar e investigar, sem assumir automaticamente resultado.

Atomicidade da operação de movimento não garante que todos os bytes sobreviverão a perda abrupta de energia. Escritas podem passar por buffers do aplicativo, cache do SO e cache do dispositivo. Fechar recursos e obter retorno normal não equivale a confirmação de persistência física contra todo tipo de falha.

FileChannel.force pode solicitar que alterações sejam forçadas ao dispositivo, com limites do tipo de canal, armazenamento e plataforma. Sincronizar conteúdo e metadados de diretório é questão adicional; não existe neste exemplo garantia portátil de durabilidade contra desligamento abrupto. Não provocar queda de energia para estudar.

## 5. Exemplo Java 8: preparação e substituição

O programa GravacaoP01 usa SnapshotP01 da unidade C; ambos devem ser compilados juntos, sem modificar o código anterior. Uma interface funcional com método único permite receber uma ação de teste; a expressão lambda () -> {} representa ação vazia, e outra lambda lança IOException antes do move. Isso é injeção controlada de falha, não teste de defeito físico. A interface de teste não deve ser exposta a código não confiável.

Files.write fecha o recurso utilizado antes de retornar. O temporário já existe após createTempFile; TRUNCATE_EXISTING é aplicado apenas a ele. O catch com alternativas trata IOException e RuntimeException, tenta limpeza e relança a falha original; addSuppressed preserva uma eventual falha de limpeza como informação adicional. Não prometer limpeza em interrupção abrupta, Error ou encerramento forçado.

Files.list retorna um Stream de entradas que precisa ser fechado; try-with-resources faz isso e count conta entradas. O recurso é usado apenas para conferir o diretório temporário do teste, não exige conhecimento prévio de programação com streams. readAllBytes é usado somente em arquivos pequenos criados pelo teste; leitura de dados externos deve manter o limite da unidade C.

```java
import java.io.IOException;
import java.nio.file.*;
import java.util.*;

public class GravacaoP01 {
    interface AntesMove {
        void executar() throws IOException;
    }
    static void salvar(Path destino, List<SnapshotP01.Item> itens,
                       AntesMove antes) throws IOException {
        byte[] bytes = SnapshotP01.codificar(itens);
        Path alvo = destino.toAbsolutePath();
        Path temp = Files.createTempFile(alvo.getParent(), "p01-", ".tmp");
        try {
            Files.write(temp, bytes, StandardOpenOption.WRITE,
                        StandardOpenOption.TRUNCATE_EXISTING);
            antes.executar();
            Files.move(temp, alvo, StandardCopyOption.ATOMIC_MOVE,
                       StandardCopyOption.REPLACE_EXISTING);
        } catch (IOException | RuntimeException e) {
            try {
                Files.deleteIfExists(temp);
            } catch (IOException | RuntimeException limpeza) {
                e.addSuppressed(limpeza);
            }
            throw e;
        }
    }
    static int testes;
    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError("Falha " + (testes+1));
        testes++;
    }
    static long entradas(Path pasta) throws IOException {
        try (java.util.stream.Stream<Path> s = Files.list(pasta)) {
            return s.count();
        }
    }
    public static void main(String[] args) throws IOException {
        Path pasta = Files.createTempDirectory("p01-d-");
        Path alvo = pasta.resolve("inventario.txt");
        List<SnapshotP01.Item> antigo = Arrays.asList(
            new SnapshotP01.Item(1,"Cabo USB",3));
        List<SnapshotP01.Item> novo = Arrays.asList(
            new SnapshotP01.Item(1,"Cabo USB",5));
        byte[] original = SnapshotP01.codificar(antigo);
        try {
            Files.write(alvo, original, StandardOpenOption.CREATE_NEW,
                        StandardOpenOption.WRITE);
            try {
                salvar(alvo, novo, () -> { throw new IOException("simulada"); });
                throw new AssertionError("Falha ignorada");
            } catch (IOException e) {
                conferir("simulada".equals(e.getMessage()));
            }
            conferir(Arrays.equals(original, Files.readAllBytes(alvo)));
            conferir(entradas(pasta) == 1);
            try {
                salvar(alvo, Arrays.asList(antigo.get(0), antigo.get(0)), () -> {});
                throw new AssertionError("Duplicata aceita");
            } catch (IllegalArgumentException e) {
                conferir(true);
            }
            conferir(Arrays.equals(original, Files.readAllBytes(alvo)));
            conferir(entradas(pasta) == 1);
            try {
                salvar(alvo, novo, () -> {});
                conferir(Arrays.equals(SnapshotP01.codificar(novo),
                                       Files.readAllBytes(alvo)));
                conferir(SnapshotP01.ler(alvo).get(0).quantidade == 5);
                conferir(entradas(pasta) == 1);
                System.out.println("Substituicao atomica observada");
            } catch (AtomicMoveNotSupportedException | FileAlreadyExistsException e) {
                conferir(Arrays.equals(original, Files.readAllBytes(alvo)));
                conferir(entradas(pasta) == 1);
                System.out.println("Substituicao atomica indisponivel");
            }
            System.out.println(testes + " verificacoes aprovadas");
        } finally {
            Files.deleteIfExists(alvo);
            Files.delete(pasta);
        }
    }
}
```

Compilar SnapshotP01.java e GravacaoP01.java juntos com JDK 8, ou javac --release 8 -encoding UTF-8 SnapshotP01.java GravacaoP01.java com JDK moderno. Executar java GravacaoP01. Em provedor que permita substituição atômica de arquivo existente, saída prevista: Substituicao atomica observada e 9 verificacoes aprovadas. No recorte em que a operação indique indisponibilidade pelas duas exceções específicas tratadas, saída prevista: Substituicao atomica indisponivel e 8 verificacoes aprovadas, desde que versão anterior e ausência de temporários sejam confirmadas. Outros erros não são mascarados. O CI de referência exige a primeira saída no ambiente Linux usado para validação; eventual diferença de provedor precisa ser investigada, não convertida em sucesso de substituição. Não se trata de teste em todos os sistemas.

## 6. Matriz de falhas e critérios

| Ponto | Observação | Conduta |
|---|---|---|
| Validação falha antes do temporário | P não foi tocado pela rotina | Corrigir candidato |
| Escrita do temporário falha | Destino ainda não foi movimentado | Propagar e tentar limpar temporário |
| Falha simulada após fechar escrita, antes do move | P permanece no modelo controlado | Conferir bytes e limpeza |
| Provedor recusa atomicidade | Não há fallback destrutivo | Informar indisponibilidade e conferir estado |
| Erro inesperado no move | Resultado deve ser investigado | Não declarar sucesso nem sobrescrever às cegas |
| Move retorna normalmente | Substituição concluída segundo a API | Confirmar operação; não prometer durabilidade absoluta |
| Interrupção abrupta | Pode haver temporário remanescente ou outras consequências | Avaliar estado e recuperação posteriormente |

O teste compara bytes anteriores após falha simulada e rejeição de duplicata, conta entradas e, no caminho de sucesso, relê dados pela rotina validada. Comparar apenas mensagem não prova preservação. A simulação não abrange falha parcial durante escrita, falha de energia, corrupção de hardware, concorrência, erro de sincronização de diretório ou todas as exceções reais.

## 7. Atividades de aplicação

### D1. Truncamento
Por que abrir destino com truncamento antes de validar é perigoso?
Pista: versão anterior.
Solução: a versão anterior pode ser destruída antes de concluir escrita.

### D2. Ordem
Validar, criar temporário, escrever, fechar, mover. Por que validar primeiro?
Pista: rejeição sem efeitos desnecessários.
Solução: candidato inválido deve ser rejeitado antes de tocar arquivos.

### D3. Temporário
Por que criar temporário no mesmo diretório do destino?
Pista: sistema de arquivos.
Solução: reduz risco de cruzar volumes, não garante suporte a atomicidade.

### D4. Nome
Usar nome fixo de temporário é sempre seguro?
Pista: colisão.
Solução: não; criar nome único em diretório controlado.

### D5. Fechamento
Por que concluir e fechar escrita antes do move?
Pista: preparar representação completa.
Solução: evita publicar arquivo ainda sendo escrito pela própria rotina.

### D6. Fallback
ATOMIC_MOVE não suportado. Apagar destino e tentar de novo é adequado?
Pista: intervalo sem versão.
Solução: não; falhar explicitamente sem fallback destrutivo.

### D7. Opções
ATOMIC_MOVE junto com REPLACE_EXISTING garante substituição em todo provedor?
Pista: contrato de movimento.
Solução: não; demais opções são ignoradas com ATOMIC_MOVE e alvo existente depende do provedor.

### D8. Falha simulada
P=3, M=5, exceção lançada antes do move. Qual P no modelo controlado?
Pista: destino não foi tocado.
Solução: 3.

### D9. Falha inesperada
Uma IOException durante movimento garante P antigo em qualquer sistema?
Pista: não extrapolar o modelo.
Solução: não; verificar estado e tratar erro sem confirmação indevida.

### D10. Durabilidade
Retorno normal de move prova sobrevivência a toda queda de energia?
Pista: caches e garantias.
Solução: não.

### D11. Mensagem
Quando anunciar que snapshot foi substituído?
Pista: retorno normal da operação.
Solução: após retorno normal do move; distinguir de garantia física absoluta.

### D12. Limpeza
Qual arquivo a rotina deve tentar remover após falha?
Pista: propriedade da operação.
Solução: somente o temporário criado pela própria rotina, não o destino.

### D13. Diagnóstico
A limpeza também falha. Ocultar a exceção original?
Pista: addSuppressed.
Solução: não; preservar falha original e informação adicional.

### D14. Integridade
Arquivo parcialmente escrito pode passar validação estrutural?
Pista: prefixo que termina em linha completa.
Solução: sim; regras formais não garantem conjunto de fatos completo.

### D15. Estado
Após falha ao salvar, deve-se apagar M automaticamente?
Pista: edição ainda pode ser recuperável.
Solução: não; manter estado em memória e informar falha.

### D16. Evidência
Mensagem de erro é suficiente para testar preservação?
Pista: estado antes e depois.
Solução: não; comparar bytes e entradas do diretório.

### D17. Escopo
Um teste que lança exceção antes de move comprova resistência a queda de energia?
Pista: tipo de falha.
Solução: não; apenas simulação delimitada.

### D18. Banco
Substituir atomicamente um único arquivo equivale a transação completa envolvendo vários arquivos e usuários?
Pista: responsabilidades e limites.
Solução: não; requer mecanismos adicionais de coordenação e recuperação.

## 8. Síntese e continuidade

Preparar e validar antes de publicar reduz riscos; solicitar operação atômica é diferente de garantir durabilidade. Confirmar somente o que a operação demonstra. Tratar falhas com preservação do diagnóstico, sem apagamento destrutivo ou falsa confirmação. Em E, veremos permissões, cópias independentes, backup verificado e restauração.

## Registro editorial

Reconsultados capítulos pertinentes de [303](../../modules/aula303.json), [307](../../modules/aula307.json), [608](../../modules/aula608.json). Apostilas originais não reabertas. Protocolo e exemplo autorais, baseado no contrato P01. GravacaoP01 usa fonte da unidade C diretamente no CI; execução pendente. Nove verificações previstas no caminho de substituição, oito se indisponibilidade específica for observada; não são resultados executados. Sem teste de durabilidade física, concorrência, JVM 8 real, NetBeans ou runtime interno. Manifestos, runtime e banco transversal preservados.
