# Da decisão ao evento — D. Validar antes de modificar

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas204,306,307 e unidades B,C. Etapa 5. Estudo escrito suficiente; Java opcional.

## Objetivos

- Separar presença, formato, conversão, domínio, guarda e confirmação.
- Interpretar retornos de JOptionPane e tratar cancelamentos.
- Preservar o estado de negócio quando uma tentativa falha.
- Rastrear o campo, a mensagem e o modelo separadamente.
- Testar fronteiras e rejeições antes de integrar a interface.

## 1. Recuperação: condições, diálogos e conversão

204 ensina condições compostas e limites; 306 apresenta caixas de diálogo e respostas; 307 ensina conversão de texto e tratamento de NumberFormatException. B define estados e guardas de E01; C distingue tratamento de evento e apresentação. O protocolo de validação e os exemplos desta unidade são aprofundamento autoral.

Uma entrada de JTextField é String, mesmo quando contém algarismos. Uma quantidade inteira convertida não é necessariamente válida para uma reserva. A confirmação não corrige dados inválidos nem autoriza violar a capacidade. Separar essas decisões permite explicar por que uma operação foi rejeitada.

## 2. Camadas de validação

O contrato E01 admite quantidades textuais com um ou mais dígitos ASCII 0–9, zeros iniciais permitidos, sem espaços, sinal ou separador. É escolha do cenário, não regra universal de entrada numérica.

| Camada | Exemplo rejeitado | Motivo |
|---|---|---|
| Presença | null ou "" | Ausência |
| Formato | " ", "-1", "+1", "2.0", "２" | Fora da gramática |
| Conversão | "2147483648" | Excede int |
| Domínio | "0", "9" | Fora de 1–8 |
| Guarda | "6" quando q=3 | Apenas cinco vagas |
| Guarda | "1" em ENCERRADA | Fase proibida |

"03" é válido e representa 3. Não usar trim automaticamente: 307 ensina essa operação, mas o contrato E01 rejeita espaços. Um programa com outro contrato poderia aceitá-los. Integer.parseInt aceita certas formas que não pertencem à gramática E01; por isso a verificação de formato antecede a conversão. A expressão regular [0-9]+ significa um ou mais dígitos ASCII. Não é necessário conhecer expressões regulares além deste padrão para a unidade.

## 3. Curto-circuito, exceções e retorno antecipado

Em Portugol, condições compostas usam e/ou; em Java, && e || permitem curto-circuito. Em texto == null || texto.isEmpty(), a chamada isEmpty só ocorre quando texto não é null. Não inverter a ordem. null não é uma string vazia. A ausência de entrada em diálogo pode representar cancelamento; o adaptador de interface deve distingui-lo de campo vazio quando conhece a origem.

```java
if (texto == null || texto.isEmpty()) {
    return "Ausente";
}
if (!texto.matches("[0-9]+")) {
    return "Formato";
}
int n;
try {
    n = Integer.parseInt(texto);
} catch (NumberFormatException e) {
    return "Conversao";
}
```

Fragmento de método que retorna String. return encerra a chamada atual; não fecha o programa. O método completo está no capítulo 5. try delimita somente a conversão, catch trata a falha esperada. Não capturar Exception indiscriminadamente para esconder falhas de programação. A conversão é cálculo temporário: ainda não modifica q.

## 4. Confirmações e cancelamentos

showInputDialog na versão simples fornece String ou null quando cancelado/fechado. showConfirmDialog retorna int; o significado depende do conjunto de botões. Em YES_NO_CANCEL_OPTION:

| Resposta | Constante |
|---|---|
| Sim | YES_OPTION |
| Não | NO_OPTION |
| Cancelar | CANCEL_OPTION |
| Fechar | CLOSED_OPTION |

Somente YES_OPTION autoriza a ação. YES_NO_OPTION não oferece botão Cancelar; ainda admite fechamento. OK_OPTION e YES_OPTION compartilham valor numérico, mas pertencem a contextos de escolha distintos. Não confundir DEFAULT_OPTION com retorno de confirmação. Em diálogo personalizado, os índices podem seguir outro contrato.

Exemplo de integração, fragmento de método void em componente Swing, com modelo e atualizar definidos pela futura aplicação:

```java
if (!modelo.podeEncerrar()) {
    mensagem.setText("Encerramento indisponivel");
    atualizar();
    return;
}
int resposta = JOptionPane.showConfirmDialog(
    this, "Encerrar sessao?", "Confirmacao",
    JOptionPane.YES_NO_CANCEL_OPTION,
    JOptionPane.QUESTION_MESSAGE);
boolean aceito = modelo.encerrar(resposta);
mensagem.setText(aceito ? "Sessao encerrada" : "Nao encerrada");
atualizar();
```

this representa o componente pai neste contexto de instância, não uma referência disponível em main estático. O operador ?: seleciona uma das duas mensagens conforme aceito; pode ser substituído por if/else. A guarda é testada antes de abrir e novamente no modelo após a resposta. Diálogo modal pode despachar outros eventos, não é prova de atomicidade. O projeto básico não inclui concorrência ou reentrância deliberada. Para Reiniciar, a confirmação SIM é necessária em qualquer fase; as demais respostas preservam modelo e campo.

## 5. Exemplo executável: validar e preservar

Exemplo parcial E01, sem retirada ou interface gráfica. O método reservar recebe texto e retorna categoria do resultado. Em F, separaremos adaptação textual e modelo completo. O estado só é alterado depois de passar por todas as verificações. Os códigos de confirmação são fornecidos diretamente no teste, não obtidos de diálogos reais.

Salvar como ValidacaoE01.java, em UTF-8:

```java
import javax.swing.JOptionPane;

public class ValidacaoE01 {
    private int q = 0;
    private boolean encerrada = false;

    String reservar(String texto) {
        if (texto == null || texto.isEmpty()) return "Ausente";
        if (!texto.matches("[0-9]+")) return "Formato";
        int n;
        try { n = Integer.parseInt(texto); }
        catch (NumberFormatException e) { return "Conversao"; }
        if (n < 1 || n > 8) return "Dominio";
        if (encerrada || n > 8 - q) return "Guarda";
        q += n;
        return "Aceito";
    }
    boolean podeEncerrar() {
        return !encerrada && q > 0;
    }
    boolean encerrar(int resposta) {
        if (!podeEncerrar() || resposta != JOptionPane.YES_OPTION) return false;
        encerrada = true;
        return true;
    }
    boolean reiniciar(int resposta) {
        if (resposta != JOptionPane.YES_OPTION) return false;
        q = 0;
        encerrada = false;
        return true;
    }
    private static int testes;
    private static void conferir(boolean ok) {
        if (!ok) throw new AssertionError();
        testes++;
    }
    public static void main(String[] args) {
        ValidacaoE01 s = new ValidacaoE01();
        conferir(!s.encerrar(JOptionPane.YES_OPTION) && s.q == 0 && !s.encerrada);
        conferir(s.reservar("03").equals("Aceito") && s.q == 3);
        String[] entradas = {null, "", " ", "-1", "+1", "2.0", "２", "2147483648", "0", "9", "6"};
        String[] erros = {"Ausente", "Ausente", "Formato", "Formato", "Formato", "Formato", "Formato", "Conversao", "Dominio", "Dominio", "Guarda"};
        for (int i = 0; i < entradas.length; i++) {
            conferir(s.reservar(entradas[i]).equals(erros[i]));
            conferir(s.q == 3 && !s.encerrada);
        }
        int[] recusas = {JOptionPane.NO_OPTION, JOptionPane.CANCEL_OPTION, JOptionPane.CLOSED_OPTION};
        for (int r : recusas) {
            conferir(!s.encerrar(r) && s.q == 3 && !s.encerrada);
            conferir(!s.reiniciar(r) && s.q == 3 && !s.encerrada);
        }
        conferir(s.encerrar(JOptionPane.YES_OPTION) && s.q == 3 && s.encerrada);
        conferir(s.reservar("1").equals("Guarda") && s.q == 3 && s.encerrada);
        for (int r : recusas) conferir(!s.reiniciar(r) && s.q == 3 && s.encerrada);
        conferir(s.reiniciar(JOptionPane.YES_OPTION) && s.q == 0 && !s.encerrada);
        conferir(s.reservar("8").equals("Aceito") && s.q == 8);
        conferir(s.reservar("1").equals("Guarda") && s.q == 8);
        System.out.println(testes + " verificacoes aprovadas");
    }
}
```

Em JDK 8: javac -encoding UTF-8 ValidacaoE01.java. Em JDK moderno com suporte ao alvo: javac --release 8 -encoding UTF-8 ValidacaoE01.java. Executar java -Djava.awt.headless=true ValidacaoE01. q += n equivale aqui a q=q+n. Os vetores do teste relacionam entradas às categorias esperadas; os laços executam os casos, não eventos gráficos. testes é static apenas para contar verificações do programa de teste; q e encerrada pertencem à instância. conferir lança AssertionError se a previsão falhar. A classe usa constantes Swing mas não cria componentes; não exige EDT para essas operações puramente de modelo.

## 6. Preservação da apresentação e rastreamento

Na interface completa, Reservar/Retirar aceitos limpam o campo; rejeitados preservam o texto para correção. Encerrar preserva campo; Reiniciar SIM limpa campo e restaura estado inicial. Reiniciar NÃO/CANCELAR/FECHAR preserva campo e modelo. Limpar campo é ação distinta e não zera q. Rótulos e habilitação derivam do estado posterior, inclusive após rejeição. Mensagem descreve resultado real, e pode mudar mesmo quando q e fase não mudam.

| Antes (fase,q,campo) | Ação | Depois (fase,q,campo) |
|---|---|---|
| ABERTA,3,"6" | Reservar | ABERTA,3,"6" |
| ABERTA,3,"5" | Reservar | ABERTA,8,"" |
| ABERTA,8,"2" | Encerrar NÃO | ABERTA,8,"2" |
| ABERTA,8,"2" | Encerrar SIM | ENCERRADA,8,"2" |
| ENCERRADA,8,"2" | Reiniciar FECHAR | ENCERRADA,8,"2" |
| ENCERRADA,8,"2" | Reiniciar SIM | ABERTA,0,"" |

Na terceira linha, a confirmação não modifica os dados; na quarta, só muda fase. A digitação entre linhas é explícita nos valores anteriores; não se presume que o campo muda sozinho. Se uma implementação primeiro soma q e depois verifica capacidade, a rejeição pode deixar q inválido. Calcule e valide antes de modificar. Essa estratégia é suficiente no modelo sequencial, não garantia de transação em sistema concorrente.

## 7. Atividades de aplicação

### D1. Ausência
Compare null e "".
Pista: referência versus comprimento.
Solução: null indica ausência de referência; "" é string existente sem caracteres.

### D2. Curto-circuito
Por que testar null antes de isEmpty com ||?
Pista: segundo operando pode ser dispensado.
Solução: evita chamar método em referência nula.

### D3. Gramática
Classifique "03", "+3" e " 3" em E01.
Pista: somente dígitos ASCII.
Solução: "03" é formato válido; os outros dois são rejeitados.

### D4. Conversão
"2147483648" passa na gramática. Pode virar int?
Pista: limite 2147483647.
Solução: não; parseInt lança NumberFormatException.

### D5. Domínio
"0" é formato inválido?
Pista: distinguir conversão e regra.
Solução: formato e conversão válidos, domínio inválido.

### D6. Guarda
ABERTA, q=6; reservar "3".
Pista: disponibilidade 8-q.
Solução: rejeitar e manter q=6.

### D7. Fase
ENCERRADA, q=2; reservar "1".
Pista: fase faz parte da guarda.
Solução: rejeitar mesmo com vagas disponíveis.

### D8. Fechamento
Fechar diálogo de confirmação autoriza reiniciar?
Pista: CLOSED_OPTION.
Solução: não; somente YES_OPTION.

### D9. Botões
Qual conjunto oferece Sim, Não e Cancelar?
Pista: nome das constantes de opção.
Solução: YES_NO_CANCEL_OPTION.

### D10. Ordem
Por que conferir podeEncerrar antes e depois da confirmação?
Pista: disponibilidade no instante da aplicação.
Solução: evitar pergunta indevida e revalidar guarda antes de mudar fase.

### D11. Campo
Reserva de 6 falha com q=3. O campo deve ser apagado?
Pista: contrato preserva texto rejeitado.
Solução: não; preservar para correção e informar rejeição.

### D12. Limpeza
Reiniciar NÃO e Limpar campo produzem o mesmo efeito?
Pista: distinguir apresentação.
Solução: ambos preservam modelo; o primeiro preserva texto, o segundo o apaga.

### D13. Falha parcial
Código executa q=q+n e depois testa q>8. Com q=7,n=2, qual erro?
Pista: estado modificado antes da validação.
Solução: q vira 9 mesmo que mensagem diga rejeição; validar antes de acumular.

### D14. Teste discriminante
Escolha casos para distinguir falha de domínio, conversão e guarda.
Pista: q=3.
Solução: "0" domínio; "2147483648" conversão; "6" guarda.

### D15. Sequência
ABERTA,3; Encerrar CANCELAR; Encerrar SIM; Reiniciar NÃO; Reiniciar SIM.
Pista: somente confirmação afirmativa muda estado.
Solução: ABERTA,3; ENCERRADA,3; ENCERRADA,3; ABERTA,0.

## 8. Síntese e continuidade

Valide antes de modificar. Presença, formato, conversão, domínio e guarda são verificações diferentes. Confirmação não substitui nenhuma delas. Uma rejeição pode mudar mensagem, mas não o estado de negócio ou o texto que o contrato manda preservar. E trabalhará métodos auxiliares, renderização e testes de sequências, retomando o acumulador de 311.

## Registro editorial

Reconsultados capítulos pertinentes de [204](../../modules/aula204.json), [306](../../modules/aula306.json), [307](../../modules/aula307.json). Apostilas originais não reabertas. Referências técnicas: [JOptionPane Java SE 8](https://docs.oracle.com/javase/8/docs/api/javax/swing/JOptionPane.html), [Integer Java SE 8](https://docs.oracle.com/javase/8/docs/api/java/lang/Integer.html). Exemplo transcrito do arquivo local compilado com OpenJDK 21.0.12.1 Debian, javac --release 8 -encoding UTF-8; três avisos de obsolescência do alvo, javap major version 52. Execução headless: "38 verificacoes aprovadas". Sem comparação byte a byte da transcrição, sem JVM 8, NetBeans ou abertura de diálogos e janela. Teste parcial do modelo e adaptação textual, não de toda a interface. Manifestos, runtime e banco transversal preservados. CI pendente.
