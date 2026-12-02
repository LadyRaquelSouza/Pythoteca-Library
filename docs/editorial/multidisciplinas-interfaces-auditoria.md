# Auditoria editorial — Interfaces que comunicam

01/12/2026 (data local do projeto). PR 80 incorporado após catálogo 46794102520 e Java 46794102518 aprovados. Seis unidades na main em f88f13f6316216d20542311e84f80f589de5328b. Parecer editorial; integração técnica pendente.

## Inventário e coerência

| Unidade | Capítulos | Atividades | Etapa |
|---|---:|---:|---:|
| A | 8 | 18 | 4 |
| B | 8 | 18 | 5 |
| C | 8 | 18 | 6 |
| D | 8 | 18 | 6 |
| E | 8 | 18 | 7 |
| F | 8 | 18 | 7 |

48 capítulos, 108 atividades, quatro entregas integradoras. Conferidos IDs sequenciais, contagens de pistas e soluções, referências e inventário de blocos Java nos seis arquivos. Não equivale a revisão semântica integral de cada resposta. A introduz hierarquia; B escolhe controles; C diferencia foco, seleção e ativação; D integra feedback e autorização; E ensina contraste; F reúne as competências. B antecipa escolhas exclusivas/independentes explicadas na aula 304. D depende de B, não exige C. Escrita suficiente; Swing opcional. Apostilas originais não reabertas.

I01 mantém material Cabo/Adaptador/Etiqueta, quantidade textual de um dígito ASCII 1–9, finalidade Estudo/Demonstração exclusiva, preferência independente. E entradas, C candidato atual, R registro da sessão; edição efetiva invalida C mesmo retornando ao valor anterior. Conferir não confirma; confirmação positiva exige candidato ainda atual e R ausente, consome C e mantém R; negar/cancelar/fechar preserva estado. Limpar autorizado restaura estado inicial, inclusive seleção -1, nenhuma finalidade e preferência false. Sem persistência ou envio. Ajuste em D/F: retirar resumo antigo ao invalidar C ou, em alternativa explicitamente identificada em D, marcar desatualizado e não confirmável; pseudocódigo e projeto adotam retirada. Isso fecha lacuna de comunicação sem mudar domínio. Nenhuma alteração dos fontes Java.

## Referência externa e cálculos

Recuperada diretamente na auditoria a [recomendação WCAG 2.2 de 12/12/2024](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) e as explicações [1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) e [1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). A evidência de consulta direta fica datada desta auditoria; não comprova consulta anterior. Confirmados limites de referência e comparação sem arredondamento; versão normativa fixada em E. WCAG trata conteúdo web, não certifica Swing por extensão. Recalculados em JavaScript oito pares sobre branco e sobre preto: branco/preto 21; branco/vermelho 3,99847677; branco/azul 8,59247136; branco/verde puro 1,37219028; branco/#990000 8,91923922; branco/#006600 7,24001002; branco/#767676 4,54222496; branco/#777777 4,47808945. Valores publicados consistentes. A prova do produto das razões preto/fundo e branco/fundo igual a 21 vale no recorte opaco uniforme; não certifica leitura real. Foco, nomes, estrutura, alternativas textuais e adaptação requerem avaliação distinta.

## Evidência Java

[CI 46794102518](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46794102518), commit 429911cf58f9b01023c15c1077bde304daa0b8ee, job 143163750304, OpenJDK 21.0.13.1, alvo 8 conforme validador. 72 documentos, 25 fontes completas, 20 fragmentos excluídos, 22/22 entradas aprovadas. ContrasteI01 exit 0, oráculo de saída aprovado, SHA-256 1302b6fd8f8aff93448cc29fc9607e3dfac0617cc82872495bcf904d65d43996. 18 verificações de referência agrupadas, 256 verificações de tons e uma verificação final de contagem (275 chamadas de conferir, não 275 casos independentes). Três fragmentos B/C/D não compilados isoladamente. Matrizes de A/B/C/D/E/F previstas, não execução de interface. Sem JVM 8 real, Swing, NetBeans, leitor de tela, teste com usuários ou runtime interno. Revisão Java/Swing continua obrigatória.

## Parecer

Trilha auditada editorialmente, sujeita a CI e incorporação desta consolidação. Manifestos, runtime, banco transversal e carteira preservados. Acumulado: 12 trilhas, 72 unidades, 574 capítulos, 763 atividades avulsas e 12 projetos. Próxima prioridade: Do projeto à entrega reproduzível; depois Biblioteca de empréstimos. Expansões futuras mantidas.
