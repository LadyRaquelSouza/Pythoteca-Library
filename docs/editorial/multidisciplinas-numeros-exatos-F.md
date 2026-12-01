# Quando os números não são exatos — F. Projeto integrador: orçamento e lista de compras verificáveis

**Estado:** unidade editorial, complemento autoral, fora do manifesto distribuído.
**Bases:** aula311 e unidades A–E. Áreas: Arquitetura, Lógica, Java e Modelagem de Dados. Entrega escrita suficiente; console opcional. Sem banco, Swing obrigatório ou execução no leitor.

## Problema condutor

Uma lista de compras deve manter preços, quantidades, descontos e total coerentes. Uma tentativa inválida não pode alterar os itens aceitos. Como demonstrar que a solução cumpre seu contrato, inclusive nos limites?

## Objetivos

- Relacionar largura inteira, aproximação binária e representação decimal.
- Transformar M01 em dados, operações e critérios de aceitação.
- Rastrear arredondamentos por linha e verificar o agregado.
- Implementar opcionalmente uma solução Java 8 sem double intermediário.
- Testar entradas, limites, reinicialização e preservação do estado.

## 1. Recuperação acadêmica e fronteiras

311 usa uma interface JFrame, campos de produto, quantidade e preço, JTextArea e botões para adicionar, limpar e apresentar total. A quantidade é int e o preço/subtotal são double no exercício acadêmico. O acumulador precisa sobreviver aos eventos; limpar a lista deve zerá-lo, enquanto limpar campos não deve apagar compras. Formatar duas casas não altera o valor interno. A Library identifica a reinicialização como correção complementar e BigDecimal como aprofundamento.

Este projeto não substitui a atividade da professora: usa o contrato fictício M01, descontos opcionais e lista estruturada em memória. Adotamos consulta de total sem bloquear adições, com resumo sempre regenerado a partir do estado atual. Não há botão de finalização, persistência nem orçamento financeiro pessoal. O limite agregado M01 funciona como teto de orçamento fictício.

A e B explicam faixas e operações intermediárias; C explica por que double não conserva todos os decimais; D ensina BigDecimal e arredondamento; E separa formato, domínio e invariantes. A escolha decimal não elimina a necessidade de validar quantidades e limites.

## 2. Entrega 1: contrato e dicionário

Reescreva M01 em suas palavras. Preço de 0,00 a 9999,99, entrada ASCII com 1–4 dígitos, ponto e exatamente dois dígitos. Quantidade textual ASCII de 1–4 dígitos, valor 1–1000. Zeros iniciais permitidos. Sem sinal, espaços, vírgula, separador de milhar ou notação científica nesses campos. Ausência/cancelamento distinto de formato inválido e domínio inválido. Taxa escolhida explicitamente entre 0% e 10%. Subtotal exato, líquido arredondado por linha para duas casas HALF_UP; soma dos líquidos limitada a 9999999,99. Rejeição conserva estado.

Extensão de identificação para esta atividade: nome do produto obrigatório, não vazio após trim; nomes repetidos são permitidos e não provocam agrupamento automático. Para o código, rejeitar quebras de linha CR/LF no nome original para manter uma linha de apresentação por item. trim usa a regra Java 8; não é sanitização universal. Nome não faz parte do contrato numérico original.

| Dado | Tipo Java | Regra |
|---|---|---|
| nome | String | extensão acima |
| preço | BigDecimal | duas casas, faixa M01 |
| quantidade | int | 1–1000 |
| desconto | boolean | false=0%, true=10%; escolha explícita |
| subtotal | BigDecimal | derivado exato |
| líquido | BigDecimal | derivado, escala 2 |
| total | BigDecimal | soma de líquidos, escala 2, até teto |
| itens | lista de linhas | ordem de aceitação |

Pista: domínio é significado e conjunto permitido, não apenas o tipo. Solução de referência: tabela acima. Critério: identificar unidade BRL e ausência; nenhuma entrada passa por double.

## 3. Entrega 2: rastreamento e oráculo

Preveja as operações abaixo a partir de lista vazia, antes de consultar a solução.

| Produto | Preço textual | Quantidade textual | Desconto |
|---|---|---|---|
| Caderno | 3.75 | 2 | 10% |
| Etiqueta A | 0.05 | 1 | 10% |
| Etiqueta B | 0.05 | 1 | 10% |
| Amostra | 0000.00 | 0001 | 0% |
| Inválido | 1.005 | 1 | 0% |
| Caneta | 2.40 | 3 | 0% |

Pista: arredonde o líquido de cada linha antes de somar. Solução:

| Operação | Subtotal | Líquido exato | Líquido aceito | Total após tentativa | Itens |
|---|---:|---:|---:|---:|---:|
| Caderno | 7,50 | 6,750 | 6,75 | 6,75 | 1 |
| Etiqueta A | 0,05 | 0,045 | 0,05 | 6,80 | 2 |
| Etiqueta B | 0,05 | 0,045 | 0,05 | 6,85 | 3 |
| Amostra | 0,00 | 0,00 | 0,00 | 6,85 | 4 |
| Inválido | não calcular | — | — | 6,85 | 4 |
| Caneta | 7,20 | 7,20 | 7,20 | 14,05 | 5 |

Oráculo independente: converter preço válido para centavos inteiros; multiplicar por quantidade; para 10% calcular (90*S+50)/100 com divisão inteira, para zero usar S. Usar long: máximo S=999999000 centavos, maior intermediário da fórmula 89999910050, ambos cabem em long. Total candidato de um total anterior válido e uma nova linha válida não ultrapassa 1999998999 centavos; o teto real é 999999999. A fórmula vale apenas para M01 não negativo. Comparar resultados por valor, não por formatação. Critério: prever também itens e total após rejeição, não apenas valor final.

## 4. Entrega 3: algoritmo e organização do estado

Algoritmo: verificar presença e nome; validar sintaxe; converter; validar faixa; calcular subtotal e líquido; calcular candidato total; rejeitar se exceder teto; construir linha; adicionar e atualizar total. Em qualquer rejeição prevista, não modificar estado. Limpar lista reinicia itens e total. Consultar total ou relatório não modifica estado. Limpeza de campos em interface futura não se confunde com limpeza da compra.

Uma lista Java ArrayList armazena referências em ordem; add acrescenta, size conta, clear remove todos os elementos e for-each percorre. Campos privados limitam alterações externas. Uma linha usa campos final (atribuídos na construção) e valores imutáveis. Não é necessário dominar coleções avançadas: pode representar itens em uma tabela escrita. A solução abaixo é de thread única; não promete atomicidade diante de falhas de recursos ou concorrência.

## 5. Solução opcional Java 8

Salve como CompraVerificavel.java. Não requer NetBeans, Swing ou bibliotecas externas. O método adicionar recebe uma escolha booleana já feita pelo chamador; uma interface real precisa tratar escolha ausente antes da chamada. IllegalArgumentException indica rejeições previstas; o chamador pode mostrar mensagem. O relatório usa NumberFormat brasileiro para BigDecimal, sem conversão explícita a double.

```java
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.text.NumberFormat;
import java.util.ArrayList;
import java.util.Locale;

public class CompraVerificavel {
    private static final BigDecimal ZERO = new BigDecimal("0.00");
    private static final BigDecimal LIMITE = new BigDecimal("9999999.99");
    private static final BigDecimal PRECO_MAX = new BigDecimal("9999.99");
    private static final BigDecimal FATOR = new BigDecimal("0.90");

    private static final class Linha {
        final String nome;
        final BigDecimal preco, subtotal, liquido;
        final int quantidade;
        final boolean desconto;

        Linha(String nome, BigDecimal preco, int quantidade,
              boolean desconto, BigDecimal subtotal, BigDecimal liquido) {
            this.nome = nome;
            this.preco = preco;
            this.quantidade = quantidade;
            this.desconto = desconto;
            this.subtotal = subtotal;
            this.liquido = liquido;
        }
    }

    private final ArrayList<Linha> itens = new ArrayList<Linha>();
    private BigDecimal total = ZERO;

    public void adicionar(String nome, String preco, String quantidade,
                          boolean desconto) {
        if (nome == null || preco == null || quantidade == null)
            throw new IllegalArgumentException("Entrada ausente");
        if (nome.trim().isEmpty() || nome.indexOf('\n') >= 0
                || nome.indexOf('\r') >= 0)
            throw new IllegalArgumentException("Nome invalido");
        if (!preco.matches("[0-9]{1,4}[.][0-9]{2}")
                || !quantidade.matches("[0-9]{1,4}"))
            throw new IllegalArgumentException("Formato invalido");

        BigDecimal p = new BigDecimal(preco);
        int q = Integer.parseInt(quantidade);
        if (p.signum() < 0 || p.compareTo(PRECO_MAX) > 0
                || q < 1 || q > 1000)
            throw new IllegalArgumentException("Dominio invalido");

        BigDecimal subtotal = p.multiply(BigDecimal.valueOf(q));
        BigDecimal liquido = subtotal
                .multiply(desconto ? FATOR : BigDecimal.ONE)
                .setScale(2, RoundingMode.HALF_UP);
        BigDecimal candidato = total.add(liquido);
        if (candidato.compareTo(LIMITE) > 0)
            throw new IllegalArgumentException("Limite total");

        Linha linha = new Linha(nome.trim(), p, q, desconto, subtotal, liquido);
        itens.add(linha);
        total = candidato;
    }

    public BigDecimal total() { return total; }
    public int quantidadeLinhas() { return itens.size(); }

    public void limpar() {
        itens.clear();
        total = ZERO;
    }

    public String relatorio() {
        NumberFormat moeda = NumberFormat.getCurrencyInstance(
                new Locale("pt", "BR"));
        moeda.setMinimumFractionDigits(2);
        moeda.setMaximumFractionDigits(2);
        StringBuilder texto = new StringBuilder();
        for (Linha linha : itens) {
            texto.append(linha.quantidade).append(" x ")
                 .append(linha.nome).append(" | ")
                 .append(moeda.format(linha.preco)).append(" | ")
                 .append(linha.desconto ? "10%" : "0%").append(" | ")
                 .append(moeda.format(linha.liquido)).append('\n');
        }
        return texto.append("Total: ").append(moeda.format(total)).toString();
    }

    public static void main(String[] args) {
        CompraVerificavel c = new CompraVerificavel();
        c.adicionar("Caderno", "3.75", "2", true);
        c.adicionar("Etiqueta A", "0.05", "1", true);
        c.adicionar("Etiqueta B", "0.05", "1", true);
        c.adicionar("Amostra", "0000.00", "0001", false);
        try {
            c.adicionar("Invalido", "1.005", "1", false);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        c.adicionar("Caneta", "2.40", "3", false);
        System.out.println(c.relatorio());
        c.limpar();
        c.adicionar("Nova compra", "1.25", "2", false);
        System.out.println(c.relatorio());
    }
}
```

Comandos opcionais: javac CompraVerificavel.java e java CompraVerificavel. Em JDK moderno, javac --release 8 CompraVerificavel.java verifica compatibilidade de compilação com Java 8; não é o mesmo que rodar na JVM 8. Saída esperada: mensagem Formato invalido, cinco linhas da primeira compra, total brasileiro 14,05; após limpar, uma linha e total 2,50. Espaços e símbolos monetários podem variar conforme dados de localização do JDK. Não comparar relatório byte a byte entre versões; verificar valores e número de linhas.

## 6. Entrega 4: testes e critérios

Cada teste começa vazio, salvo quando indicado. Registre estado anterior, ação, categoria, total e linhas posteriores. Pista: separar casos independentes das sequências.

| Caso | Ação | Resultado esperado |
|---|---|---|
| 1 | preço 0.00, quantidade 1 | aceita, total 0,00, uma linha |
| 2 | duas linhas 0.05 × 1, desconto | aceita ambas, total 0,10 |
| 3 | uma linha 0.05 × 2, desconto | total 0,09 |
| 4 | preço 01.00, quantidade 0002 | aceita, total 2,00 |
| 5 | preço 1.001 | formato, estado intacto |
| 6 | preço NaN ou Infinity | formato, estado intacto |
| 7 | preço 1,00 ou 1e0 | formato, estado intacto |
| 8 | quantidade 0 ou 1001 | domínio, estado intacto |
| 9 | quantidade -1 ou 1.0 | formato, estado intacto |
| 10 | preço null | ausência, estado intacto |
| 11 | nome vazio | nome inválido, estado intacto |
| 12 | 9999.99 × 1000 sem desconto | aceita, total 9999990,00 |
| 13 | após 12, 9.99 × 1 | aceita, total 9999999,99 |
| 14 | após 13, 0.01 × 1 | rejeita limite, mantém duas linhas e teto |
| 15 | após 14, limpar | zero, nenhuma linha |
| 16 | após 15, 1.25 × 2 | aceita, total 2,50, uma linha |
| 17 | consultar relatório duas vezes | estado não muda |
| 18 | após compra válida, preço 10000.00 | formato, conserva itens e total |

Para entradas inválidas, compare também o relatório anterior/posterior na mesma execução, pois contagem e total isolados não detectam substituição de uma linha. Não usar dados reais. O teste 14 verifica regra global, enquanto 5–11 distinguem categorias de entrada. O teste 15 detecta reinicialização incompleta. A avaliação escrita pode usar as tabelas e justificar por que o algoritmo conserva estado, sem executar código.

## 7. Reflexão e critérios de aceitação

A entrega satisfaz o projeto se: todas as entradas aceitas respeitam M01; os cálculos conferem com centavos inteiros; nenhum double intermediário é usado; as rejeições previstas conservam itens e total; o relatório não muda estado; limpar reinicia ambos; uma segunda compra é independente. Explique por que duas linhas descontadas podem diferir de uma agrupada, por que long não resolve sozinho o arredondamento e por que NUMERIC com escala não prova validade da grafia original. Solução conceitual: política por linha, frações de centavo e coerção do tipo, respectivamente.

Se adaptar para Swing posteriormente, separar eventos de entrada, cálculo e apresentação; não reescrever a atividade curricular. Não exigir testes de concorrência, JDBC, persistência ou autenticação.

## 8. Síntese e continuidade

A representação determina o que cabe; o domínio determina o que significa; o arredondamento define como chegar à granularidade desejada; o teste demonstra o comportamento diante de casos escolhidos. O projeto integra as quatro áreas sem tornar outras Multidisciplinas obrigatórias. A próxima etapa editorial é auditar A–F, conferir referências, exemplos e consistência do contrato, e atualizar o índice geral somente após a revisão.

## Registro editorial

Reconsultada aula311 integralmente (capítulos e enunciados), planejamento e dependências A–E registradas. Apostila original não reaberta. Referências técnicas: [BigDecimal Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/math/BigDecimal.html), [NumberFormat](https://docs.oracle.com/javase/8/docs/api/java/text/NumberFormat.html), [ArrayList](https://docs.oracle.com/javase/8/docs/api/java/util/ArrayList.html). CI da unidade aprovada (46647960372). Validação complementar de Java registrada na auditoria da trilha. Não declarar execução de Swing, Portugol ou banco. Manifestos, runtime e banco transversal preservados.
