# Interfaces que comunicam — E. Cor, contraste e comunicação acessível

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas310,403,503,504; A,C,D. Etapa 7. Entrega escrita suficiente; Java opcional.

## Objetivos

- Distinguir intensidade sRGB, luminância relativa e razão de contraste.
- Aplicar critérios de referência WCAG sem confundir cálculo com certificação.
- Planejar pares de cores, estados e alternativas textuais no I01.
- Especificar evidências e limites de avaliação.

## 1. Cor comunica, mas não comunica sozinha

Recuperar aula 310: foreground, background, texto, opacidade e transições; 403: escala e resolução; 503: estilos e temas; 504: estrutura e acessibilidade. A matemática do contraste e os critérios WCAG são aprofundamentos autorais. Um estado de erro vermelho e um estado de sucesso verde não são suficientes se a pessoa não distingue essas cores. Identificar estados com texto explícito, por exemplo "Quantidade: informe um dígito de 1 a 9" e "Solicitação conferida". Ícones podem complementar, não substituir identificação. Cor, foco, ordem de leitura e nome acessível são dimensões diferentes.

A cor também não deve produzir uma falsa informação: o texto de confirmação do I01 continua "Solicitação confirmada nesta sessão; não gravada em arquivo". Não usar verde para representar um envio inexistente.

## 2. Referência e escopo dos critérios

A [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) (recomendação W3C de 12/12/2024) é referência para conteúdo web. Nesta unidade, empregamos seus critérios como referência quantitativa de projeto, não como certificação de aplicação Swing, documento ou runtime da Pythoteca. Critério 1.4.3, nível AA: razão mínima 4,5:1 para texto normal e 3:1 para texto grande (18 pt ou 14 pt em negrito, ou tamanho equivalente conforme definição WCAG). Texto de controles inativos, decoração incidental e logotipos têm exceções específicas; não usar exceções para ocultar instruções essenciais. Critério 1.4.6, AAA, eleva os limites a 7:1 e 4,5:1 respectivamente. Um resultado 4,499 não atinge 4,5, ainda que a exibição arredondada mostre 4,50.

Critério 1.4.11, AA, usa 3:1 para informação visual necessária à identificação de componentes e estados e partes necessárias de objetos gráficos em relação às cores adjacentes, com exceções definidas na norma. Não significa que toda borda decorativa precisa de 3:1. Critério 1.4.1 exige alternativa visual ao uso exclusivo da cor; 2.4.7 exige indicação visível de foco para operação por teclado. Não confundir foco visível com os requisitos adicionais de 2.4.13 (AAA). A avaliação de I01 deve preservar foco e informação textual independentemente do cálculo. Consulte [contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [contraste não textual](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) e [foco visível](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible).

## 3. Da intensidade sRGB à luminância relativa

Neste recorte, as cores são sRGB opacas, com canais inteiros de 0 a 255. RGB não é escala perceptual linear. Dividir cada canal por 255,0 gera s entre zero e um. Converter separadamente cada s em canal linear c:

- se s <= 0,04045, c = s/12,92;
- caso contrário, c = ((s + 0,055)/1,055)^2,4.

A luminância relativa é L = 0,2126 R + 0,7152 G + 0,0722 B, usando os canais lineares, não os valores RGB originais. L é adimensional entre 0 e 1. O verde puro tem L=0,7152; vermelho puro L=0,2126; azul puro L=0,0722. A média simples dos três canais daria o mesmo valor aos três, portanto não é a medida adotada. Preto tem L=0; branco L=1. A fórmula segue a definição WCAG 2.2, com limiar 0,04045 (não o antigo 0,03928). Em Java usar 255.0 para evitar divisão inteira e Math.pow para potência; ^ é XOR, não potência.

Exemplo: para cinza RGB(128,128,128), s=128/255≈0,50196; c≈0,21586; como os pesos somam 1, L≈0,21586. Calcular com precisão interna e arredondar somente na apresentação.

## 4. Razão de contraste e exemplos resolvidos

Razão = (L maior + 0,05)/(L menor + 0,05). A ordem das duas cores não altera a razão; trocar texto e fundo pode, contudo, alterar a experiência e o contexto visual. Razão mínima 1:1 (mesma luminância), máxima 21:1 (preto/branco). O acréscimo 0,05 evita divisão por zero e integra a definição.

| Texto | Fundo | Razão aproximada | Referência AA texto normal |
|---|---|---:|---|
| Preto | Branco | 21,00 | atinge |
| Branco | Azul puro | 8,59 | atinge |
| Preto | Azul puro | 2,44 | não atinge |
| Branco | Vermelho puro | 4,00 | não atinge |
| Preto | Vermelho puro | 5,25 | atinge |
| Branco | Verde puro | 1,37 | não atinge |
| Preto | Verde puro | 15,30 | atinge |
| Branco | #767676 | 4,54 | atinge |
| Branco | #777777 | 4,48 | não atinge |

Para branco sobre vermelho: (1+0,05)/(0,2126+0,05)≈3,9985. Embora a tabela mostre 4,00, usar o valor não arredondado na decisão. Para escolher preto ou branco sobre uma cor opaca uniforme, comparar ambas as razões e escolher uma que atinja 4,5:1. A maior das duas é pelo menos raiz de 21≈4,5826, pois o produto das duas razões é 21; isso vale para qualquer L no intervalo definido, não para fundo variável ou transparência sem avaliação das cores efetivas. Não impor preto/branco como única paleta possível.

## 5. Estado visual e transições

A atividade Previa_Cor da aula 310 demonstra que alterar somente o fundo pode deixar a cor de texto anterior. Após preto com título branco, selecionar amarelo sem atualizar foreground pode gerar branco sobre amarelo. Resolver definindo o par completo a cada evento. No projeto Cor_Favorita, o nome da cor e sua amostra precisam permanecer coerentes, sem tornar a cor do texto necessariamente igual à amostra.

Em Swing, JLabel normalmente não é opaco: getBackground não prova que essa cor seja o fundo efetivamente pintado. setOpaque(true) pode fazer o componente pintar seu fundo conforme implementação; transparência, gradientes, imagens, efeitos de tema, antialiasing e estados de controles exigem avaliação contextual. A função desta unidade não calcula composição alfa, não inspeciona pixels e não mede monitor. Não passar valores ARGB diretamente como canais RGB.

Para I01, usar texto legível sobre fundo conhecido, mensagens de erro com identificação do campo, estado textual de conferência e confirmação, foco perceptível e indicação de disponibilidade que não dependa apenas de cor. Uma opção visual adicional jamais remove o resumo textual. Testar estados inicial, erro, conferido, editado, confirmado e reiniciado; testar transições em ambas as direções. Não confundir uma paleta proposta com cores efetivamente renderizadas.

## 6. Exemplo completo Java 8 e laboratório

O programa abaixo é Java puro, sem GUI, arquivos ou dependências externas. canal valida e lineariza, luminancia combina os canais, contraste valida luminâncias e calcula a razão; atendeTextoNormal aplica o limite sem arredondamento. perto usa tolerância somente nos testes numéricos, não na classificação. A suíte prevê 18 verificações agrupadas de referência e 256 tons de cinza, com uma verificação final de contagem. O teste de tons não é enumeração de todas as cores; a propriedade geral foi demonstrada no capítulo 4. Salvar como ContrasteI01.java para execução externa opcional. CI compilará o bloco original com alvo Java 8, sem executar Swing.

```java
public final class ContrasteI01 {
    static double canal(int valor) {
        if (valor < 0 || valor > 255) {
            throw new IllegalArgumentException("Canal fora de 0 a 255");
        }
        double s = valor / 255.0;
        return s <= 0.04045 ? s / 12.92
                : Math.pow((s + 0.055) / 1.055, 2.4);
    }

    static double luminancia(int r, int g, int b) {
        return 0.2126 * canal(r) + 0.7152 * canal(g)
                + 0.0722 * canal(b);
    }

    static double contraste(double a, double b) {
        if (!(a >= 0 && a <= 1 && b >= 0 && b <= 1)) {
            throw new IllegalArgumentException("Luminancia fora de 0 a 1");
        }
        return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    }

    static boolean atendeTextoNormal(double a, double b) {
        return contraste(a, b) >= 4.5;
    }

    static void conferir(boolean ok) {
        if (!ok) throw new AssertionError("Verificacao falhou");
    }

    static void perto(double real, double esperado) {
        conferir(Math.abs(real - esperado) < 1e-8);
    }

    public static void main(String[] args) {
        double preto = luminancia(0, 0, 0);
        double branco = luminancia(255, 255, 255);
        double vermelho = luminancia(255, 0, 0);
        double verde = luminancia(0, 255, 0);
        double azul = luminancia(0, 0, 255);
        perto(preto, 0);
        perto(branco, 1);
        perto(vermelho, 0.2126);
        perto(verde, 0.7152);
        perto(azul, 0.0722);
        perto(canal(10), 0.003035269835488375);
        perto(canal(11), 0.003346535763899161);
        perto(contraste(preto, branco), 21);
        perto(contraste(branco, preto), 21);
        perto(contraste(azul, azul), 1);
        conferir(atendeTextoNormal(luminancia(118,118,118), branco));
        conferir(!atendeTextoNormal(luminancia(119,119,119), branco));
        conferir(!atendeTextoNormal(vermelho, branco));
        conferir(atendeTextoNormal(vermelho, preto));
        conferir(atendeTextoNormal(azul, branco));
        conferir(!atendeTextoNormal(azul, preto));
        int rejeitados = 0;
        for (int v : new int[]{-1, 256}) {
            try { canal(v); }
            catch (IllegalArgumentException e) { rejeitados++; }
        }
        conferir(rejeitados == 2);
        rejeitados = 0;
        for (double v : new double[]{-0.1, 1.1, Double.NaN,
                Double.POSITIVE_INFINITY}) {
            try { contraste(v, branco); }
            catch (IllegalArgumentException e) { rejeitados++; }
        }
        conferir(rejeitados == 4);
        int tons = 0;
        for (int v = 0; v <= 255; v++) {
            double l = luminancia(v, v, v);
            conferir(atendeTextoNormal(l, preto)
                    || atendeTextoNormal(l, branco));
            tons++;
        }
        conferir(tons == 256);
        System.out.println("18 verificacoes de referencia aprovadas");
        System.out.println("256 tons de cinza verificados");
    }
}
```

Laboratório escrito: escolher pares de texto/fundo para estado inicial, erro, conferido e confirmado do I01; calcular luminâncias e razões; identificar critérios aplicáveis e descrever indicador de foco, alternativa textual à cor e ordem de leitura. Incluir pelo menos um par reprovado e uma correção. Para borda de foco personalizada, avaliar contraste com cores adjacentes pertinentes e verificar visibilidade; não deduzir aprovação de foco pela razão do texto.

| Caso previsto | Critério |
|---|---|
| E-T01 | Preto/branco 21:1; mesma luminância 1:1 |
| E-T02 | #767676 e #777777 sobre branco classificados sem arredondamento |
| E-T03 | Vermelho, verde e azul com luminâncias distintas |
| E-T04 | Canais fora da faixa rejeitados |
| E-T05 | Trocar ordem de cores mantém razão |
| E-T06 | Estados de erro e sucesso distinguíveis sem cor |
| E-T07 | Transições de tema atualizam ambos os pares necessários |
| E-T08 | Foco perceptível e contraste não textual pertinente |
| E-T09 | Resumo textual suficiente com preferência visual desmarcada |
| E-T10 | Ampliação e janela estreita conservam informação |
| E-T11 | Fundo efetivo identificado; transparência não avaliada como RGB opaco |
| E-T12 | Nome acessível, estrutura e navegação verificados separadamente |

Entrega escrita suficiente. Registrar resultados esperados e, somente se executados, resultados observados com ambiente. O CI testa cálculo, não os cenários de GUI. Uma razão aprovada não demonstra conformidade geral nem dispensa testes com tecnologias assistivas.

## 7. Atividades de aplicação

### E1. Redundância
Erro marcado apenas em vermelho é suficiente?
Pista: Alternativa textual.
Solução: Não; identificar campo e correção em texto.

### E2. Escopo
Razão 4,5:1 certifica toda interface Swing?
Pista: Critério isolado.
Solução: Não.

### E3. Normal
Qual referência AA de texto normal?
Pista: 1.4.3.
Solução: 4,5:1.

### E4. Grande
Qual referência AA de texto grande?
Pista: Definição WCAG.
Solução: 3:1, respeitando definição de tamanho.

### E5. Limite
4,499 arredondado a 4,50 atinge o mínimo?
Pista: Comparar valor interno.
Solução: Não.

### E6. Canal
Por que usar 255.0 em Java?
Pista: Divisão.
Solução: Para evitar divisão inteira.

### E7. Potência
Em Java ^ calcula potência?
Pista: Operador.
Solução: Não; XOR; usar Math.pow.

### E8. Luminância
Qual canal puro tem maior L entre vermelho, verde e azul?
Pista: Pesos.
Solução: Verde, 0,7152.

### E9. Extremos
Razão preto/branco?
Pista: Fórmula.
Solução: 21:1.

### E10. Igualdade
Duas cores de mesma L têm qual razão?
Pista: Numerador e denominador.
Solução: 1:1.

### E11. Azul
Preto sobre azul puro atende texto normal?
Pista: Tabela.
Solução: Não, cerca de 2,44:1.

### E12. Vermelho
Branco sobre vermelho puro atinge 4,5?
Pista: Cálculo.
Solução: Não, aproximadamente 3,9985.

### E13. Ordem
Trocar fundo e texto altera a razão?
Pista: Maior e menor L.
Solução: Não; a experiência pode mudar.

### E14. Opacidade
getBackground de JLabel prova cor pintada?
Pista: Componente não opaco.
Solução: Não.

### E15. Transição
Preto com texto branco, depois amarelo: basta trocar fundo?
Pista: Par de cores.
Solução: Não; atualizar o par coerentemente.

### E16. Foco
Uma boa razão de texto garante foco perceptível?
Pista: Critérios distintos.
Solução: Não.

### E17. Preferência
Desmarcar resumo visual permite ocultar dados essenciais?
Pista: Contrato I01.
Solução: Não; manter resumo textual.

### E18. Evidência
Teste de 256 cinzas prova funcionamento Swing?
Pista: Escopo.
Solução: Não; testa cálculo e classificação no recorte.

## 8. Síntese e continuidade

Luminância relativa e contraste fornecem critérios mensuráveis de legibilidade, não descrição completa da percepção. Calcular a partir de canais sRGB linearizados, comparar sem arredondamento e avaliar as cores realmente usadas. A comunicação deve continuar compreensível sem cor; preservar estrutura, foco e acesso aos controles. Em F, reunir hierarquia, componentes, navegação, feedback e auditoria de contraste no projeto I01. A revisão Java/Swing futura permanece necessária.

## Registro editorial

Reconsultados capítulos pertinentes de [310](../../modules/aula310.json), [403](../../modules/aula403.json), [503](../../modules/aula503.json) e [504](../../modules/aula504.json). Apostilas originais não reabertas. Referências externas W3C WCAG 2.2 recuperadas diretamente e conferidas na auditoria transversal; critérios 1.4.1, 1.4.3, 1.4.6, 1.4.11, 2.4.7 e 2.4.13 conforme recomendação e documentos explicativos vinculados. Fórmula, programa e laboratório são aprofundamentos autorais. 18 verificações agrupadas e 256 tons previstos no programa, mais verificação de contagem; 12 cenários de avaliação previstos, não executados. Nenhum teste de GUI, leitor de tela, escala real, JVM 8 real, NetBeans ou runtime interno. Contrato I01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
