# Da decisão ao evento — B. Estado e transições

**Estado:** complemento editorial fora do manifesto distribuído.
**Bases:** aulas202,204,303 e unidade A. Etapa 4 do percurso. Estudo escrito suficiente, Java opcional, sem Swing.

## Objetivos

- Distinguir estado de negócio, apresentação e valores temporários.
- Representar estados, guardas, transições e invariantes.
- Rastrear ações permitidas, rejeitadas e canceladas.
- Relacionar duração e escopo a campos de instância e variáveis locais.
- Verificar isolamento entre instâncias e regras de E01.

## 1. Recuperação: valores que permanecem

202 ensina variáveis e rastreamento; 204 ensina condições e limites; 303 introduz objetos, referências, construtores, escopo, campos e encapsulamento. A mostrou que o mesmo evento pode produzir resultados diferentes segundo as interações anteriores. Formalizar máquinas de estados e invariantes é aprofundamento autoral.

Estado é a informação relevante para descrever a situação atual do modelo. Para uma sessão de estudos, saber a quantidade reservada não basta: é preciso saber se a sessão admite mudanças. O modelo E01 utiliza q (quantidade inteira) e fase (ABERTA ou ENCERRADA). O texto digitado, mensagem e foco são aspectos da apresentação; não confundiremos esses valores com reservas efetivamente realizadas.

## 2. Escopo, duração e instância

Escopo define onde um nome pode ser utilizado; duração diz respeito à existência do valor/variável durante a execução. Uma variável local inicializada a cada chamada não conserva por si mesma o valor da chamada anterior. Um campo de instância pertence ao objeto e conserva seu valor entre chamadas enquanto esse objeto existe, salvo alterações. Isso não significa persistência em arquivo. Um campo static pertence à classe e é compartilhado pelas instâncias daquela classe, não é uma solução para guardar dados independentes de duas sessões.

Fragmento Java de leitura (após 303; não programa completo):

```java
class Contador {
    private int valor = 0;
    void incrementar() {
        valor = valor + 1;
    }
    int consultar() {
        return valor;
    }
}
```

Em três chamadas incrementar sobre o mesmo objeto, consultar retorna 3. Se valor fosse uma variável local inicializada a zero em incrementar, cada chamada começaria novamente de zero. O parâmetro de uma futura reserva n pode ser local à chamada; q deve permanecer no objeto da sessão. private ajuda a impedir alterações externas diretas; a validação dos métodos continua necessária.

Duas instâncias criadas com new Contador() têm campos separados. Duas referências ao mesmo objeto não criam uma segunda instância. Exemplo de leitura: Contador a = new Contador(); Contador b = a; b.incrementar(); a.consultar() retorna 1. Se b fosse new Contador(), a permaneceria em zero. Não confundir variável que contém referência com o objeto referido.

## 3. Estados e invariantes de E01

Capacidade fixa oito; estado inicial (ABERTA,0). As vagas são derivadas: 8-q. Não guardar uma segunda quantidade que possa ficar incoerente com q. O conjunto de estados admissíveis tem nove estados ABERTA com q=0 a 8 e oito ENCERRADA com q=1 a 8. São 17 estados do modelo, não a quantidade de todas as configurações da interface.

Invariante é propriedade que precisa valer antes e depois de cada ação válida ou rejeitada: 0<=q<=8 e, se fase=ENCERRADA, q>0. O estado (ENCERRADA,0) é proibido; (ABERTA,8) é válido, apenas não há vagas. Uma guarda é condição para executar determinada ação. Invariante não é guarda: q=8 respeita o invariante, mas impede Reservar.

## 4. Tabela de transições

| Ação | Guarda | Estado depois quando autorizada |
|---|---|---|
| Reservar n | ABERTA e 1<=n<=8-q | ABERTA,q+n |
| Retirar n | ABERTA e 1<=n<=q | ABERTA,q-n |
| Encerrar | ABERTA, q>0, confirmação SIM | ENCERRADA,q |
| Reiniciar | confirmação SIM | ABERTA,0 |
| Consultar | qualquer estado admissível | estado anterior |
| Limpar campo | qualquer estado admissível | estado anterior |

n é inteiro já convertido. Expressões de intervalo acima são notação matemática, não comparações encadeadas de Java ou Portugol. Para escrever código, usar comparações separadas ligadas por AND. Toda guarda falsa, quantidade inválida, NÃO, CANCELAR ou fechamento do diálogo preserva q e fase. Consultar e Limpar campo são ações aceitas sem mudança de negócio; não confundir ausência de mudança com rejeição. Reiniciar SIM no estado inicial é aceito sem alterar q/fase (idempotência nesse estado).

Apenas Encerrar e Reiniciar exigem confirmação. Encerrar verifica a guarda de fase/quantidade antes de perguntar e revalida antes de aplicar; o projeto não pressupõe concorrência ou mudança externa durante o diálogo. Reiniciar pode ocorrer em ambas as fases. Não converter automaticamente qualquer resposta diferente de NÃO em SIM.

Diagrama textual:
```text
ABERTA,q ── Encerrar [q>0 e SIM] ──► ENCERRADA,q
ABERTA,q ── Reservar/Retirar [guardas] ──► ABERTA,q'
ABERTA,q ── Reiniciar [SIM] ──► ABERTA,0
ENCERRADA,q ── Reiniciar [SIM] ──► ABERTA,0
qualquer estado ── Consultar/Limpar campo ──► mesmo estado
qualquer tentativa rejeitada ──► mesmo estado
```

As setas agrupam estados por fase, mas q faz parte do estado. Retirar até zero não encerra sessão. Não há transição automática de ENCERRADA para ABERTA além de Reiniciar SIM.

## 5. Pseudocódigo e preservação

```text
reservar(n):
    se fase != ABERTA ou n < 1 ou n > 8-q:
        devolver REJEITADO
    q recebe q+n
    devolver ACEITO

retirar(n):
    se fase != ABERTA ou n < 1 ou n > q:
        devolver REJEITADO
    q recebe q-n
    devolver ACEITO

encerrar(resposta):
    se fase != ABERTA ou q == 0 ou resposta != SIM:
        devolver REJEITADO
    fase recebe ENCERRADA
    devolver ACEITO

reiniciar(resposta):
    se resposta != SIM:
        devolver REJEITADO
    q recebe 0
    fase recebe ABERTA
    devolver ACEITO
```

É pseudocódigo de modelo, não sintaxe de Portugol ou Java. Em Reiniciar, as duas atribuições descrevem uma transição completa; não expor estado intermediário como resultado. Não afirmar atomicidade em aplicações concorrentes. Prova escrita: Reservar autorizado garante q+n<=8 e q+n>=1; Retirar autorizado garante q-n>=0 e q-n<=8; ambas mantêm ABERTA. Encerrar exige q>0 e não muda q; Reiniciar restaura estado inicial; outras ações preservam o estado. Assim, partindo de estado admissível, cada transição completa mantém o invariante, inclusive em sequência.

## 6. Rastreamento e apresentação

| Ação | Estado anterior | Resultado | Estado posterior | Vagas |
|---|---|---|---|---:|
| Reservar 3 | ABERTA,0 | Aceito | ABERTA,3 | 5 |
| Retirar 1 | ABERTA,3 | Aceito | ABERTA,2 | 6 |
| Encerrar SIM | ABERTA,2 | Aceito | ENCERRADA,2 | 6 |
| Reservar 1 | ENCERRADA,2 | Rejeitado | ENCERRADA,2 | 6 |
| Reiniciar NÃO | ENCERRADA,2 | Rejeitado | ENCERRADA,2 | 6 |
| Reiniciar SIM | ENCERRADA,2 | Aceito | ABERTA,0 | 8 |

A apresentação deve refletir o estado posterior, não presumir sucesso. Reservar habilitado se ABERTA e q<8; Retirar e Encerrar se ABERTA e q>0. Reiniciar, Limpar campo e Consultar disponíveis em ambas as fases enquanto a interface estiver utilizável. Habilitação não substitui a guarda no modelo. Campo de quantidade permanece em rejeição, é limpo após sucesso de Reservar/Retirar e Reiniciar SIM; Encerrar preserva campo. Limpar campo apaga texto sem mudar q. Mensagem e rótulos devem ser atualizados coerentemente; a implementação Swing virá em C–F. Foco solicitado não é garantia de foco obtido.

## 7. Atividades de aplicação

### B1. Estado
Quais variáveis definem o estado de negócio E01?
Pista: quantidade e possibilidade de mudança.
Solução: q e fase; vagas é derivada.

### B2. Domínio
Quantos estados admissíveis existem?
Pista: nove abertos, encerrados não admitem zero.
Solução: 17.

### B3. Invariante
ABERTA,8 é inválido?
Pista: limite inclusivo.
Solução: não, apenas não permite reservar mais.

### B4. Estado proibido
Por que ENCERRADA,0 não é admissível?
Pista: guarda de Encerrar.
Solução: encerramento exige q>0; reinício volta a ABERTA.

### B5. Guarda
Escreva guarda para Retirar n.
Pista: fase e quantidade.
Solução: ABERTA e n>=1 e n<=q.

### B6. Duração
Uma reserva declara q=0 local em cada chamada. Após reservar 2 e 3, qual erro aparece?
Pista: reinicialização.
Solução: mostra 3 em vez de 5.

### B7. Instâncias
Duas sessões novas; reservar 3 na primeira. Qual q na segunda?
Pista: campos de instância.
Solução: 0; static compartilhado seria inadequado.

### B8. Referências
Duas referências apontam para a mesma sessão. Reservar 2 por uma delas modifica o estado observado pela outra?
Pista: não há cópia do objeto.
Solução: sim, ambas observam q=2 se começou vazia.

### B9. Limite
ABERTA,8; retirar 8.
Pista: igualdade permitida.
Solução: ABERTA,0, oito vagas.

### B10. Encerrar vazio
ABERTA,0; tentar Encerrar.
Pista: guarda antes da confirmação.
Solução: rejeitar sem solicitar confirmação; estado preservado.

### B11. Cancelamento
ENCERRADA,4; Reiniciar CANCELAR.
Pista: somente SIM autoriza.
Solução: ENCERRADA,4; campo preservado.

### B12. Idempotência
ABERTA,0; Reiniciar SIM duas vezes.
Pista: estado inicial é válido.
Solução: ambas aceitas, estado ABERTA,0; não confundir com rejeição.

### B13. Habilitação
ABERTA,8 e depois ENCERRADA,8. Quais ações de modificação ficam habilitadas?
Pista: conferir fase e q.
Solução: aberta: Retirar, Encerrar e Reiniciar; encerrada: somente Reiniciar. Limpar campo e Consultar não modificam o modelo.

### B14. Sequência
ABERTA,0; Reservar 8; Retirar 3; Encerrar SIM; Retirar 1; Reiniciar SIM.
Pista: fase bloqueia retirada.
Solução: ABERTA,8; ABERTA,5; ENCERRADA,5; ENCERRADA,5 (rejeitada); ABERTA,0.

### B15. Mensagem versus estado
Ao cancelar Reiniciar, a mensagem diz "Sessão reiniciada" mas q permanece 4. Está correto?
Pista: resultado da ação e modelo são verificáveis separadamente.
Solução: não; preservação do modelo está correta, mensagem é enganosa.

## 8. Síntese e continuidade

O modelo E01 possui estado explícito, guardas e transições que preservam invariantes. Valores locais atendem a uma chamada; campos de instância mantêm o estado entre chamadas. C apresentará o vínculo entre eventos Swing e métodos de tratamento, sem transformar interface em única responsável pelas regras. A prática escrita é suficiente.

## Registro editorial

Reconsultados capítulos pertinentes de [202](../../modules/aula202.json), [204](../../modules/aula204.json), [303](../../modules/aula303.json). Apostilas originais não reabertas. Cenário e pseudocódigo autorais; fragmento Java apenas para leitura, não compilado. Conferência em JavaScript: 550 comparações de triplas (q,fase,aceitação) ou pares de estado, incluindo 374 casos de reserva/retirada, 136 casos de encerramento/reinício (quatro respostas representadas como SIM ou não-SIM), 34 consultas/limpezas e seis passos de sequência. Não verifica distinção de códigos de diálogo, texto, Swing ou execução Java; não constitui prova de implementação concorrente. Manifestos, runtime e banco transversal preservados. CI pendente.
