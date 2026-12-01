# Quando os números não são exatos — plano curricular

Registro: 01/12/2026. Estado: produção editorial em andamento; unidades A–F escritas e auditadas; CI da consolidação pendente. Sétima Multidisciplina da carteira principal. CI da auditoria da sexta trilha aprovada (46640467955). Complemento autoral, fora do manifesto distribuído.

## Fundamentação e fronteiras

Reconsultados objetivos, títulos e trechos pertinentes de 107,108,202,203,204,307,311,603,608. A aula108 delimita explicitamente inteiros não negativos e largura sem sinal; complemento de dois não pertence ao conteúdo já ensinado. 202 distingue inteiro/real e menciona precisão limitada. 203 recupera operações, precedência e divisão inteira; 204 recupera condições, fronteiras e reajuste salarial. 307 distingue primitivos, conversões, parseInt, parseDouble, validação e decimais; 311 usa int e double na lista de compras acadêmica, com BigDecimal como aprofundamento. 603 distingue tipo, domínio e formato, incluindo NUMERIC(4,2) para notas de 0 a 10; 608 distingue restrições, ausência e estados inválidos. Preservar a solução acadêmica e identificar extensões autorais. Não reabertas apostilas originais. Recuperar capítulos completos pertinentes antes de cada unidade.

Complemento de dois, aritmética modular, IEEE 754, arredondamento decimal e mecanismos específicos Java/SQL são complementos. Conferir especificações oficiais relevantes na produção, especialmente JLS SE 8, Java SE 8 API e documentação PostgreSQL para exemplos de NUMERIC. Não atribuir largura ou comportamento de overflow ao Portugol sem verificação específica. Java 8/NetBeans 8.2 como referência; console opcional, não substituir Swing nem os exercícios curriculares. Não exigir instalação, execução, Python, SGBD ou manipulação de dados reais. Se testar Java, registrar versão efetiva, comandos, saídas e diferença entre alvo --release 8 e JVM 8. A matemática pode ser estudada por escrito.

## Progressão e dependências

| Unidade | Aulas-base diretas | Dependências internas | Etapa |
|---|---|---|---:|
| A. Inteiros com sinal e largura fixa | 107, 108, 202 | Nenhuma | 4 |
| B. Operações, limites e overflow | 203, 204, 307 | A | 5 |
| C. Frações binárias e ponto flutuante | 107, 108, 202, 203, 307 | A | 5 |
| D. Decimais, arredondamento e dinheiro | 203, 204, 307 | B, C | 5 |
| E. Domínio numérico e integridade dos dados | 603, 608, 307 | D | 5 |
| F. Projeto integrador: orçamento e lista de compras verificáveis | 311 | A, B, C, D, E | 7 |

B e C independentes após A; D integra ambas; E aplica o contrato a dados; F usa a lista de compras. Não tornar outras Multidisciplinas pré-requisitos. Elegibilidade pedagógica, não bloqueio de runtime. Ordem recomendada A–F.

## Contratos de referência

Modelo de oito bits: sem sinal 0–255; complemento de dois -128–127. 11111111 representa 255 sem sinal ou -1 com sinal. Soma matemática 127+1=128; em modelo modular de oito bits com sinal, resultado -128. Distinguir modelo didático, overflow real de int Java e promoção de byte para int. Java int de 32 bits: -2147483648 a 2147483647; Math.addExact/Math.multiplyExact detectam overflow inteiro e lançam ArithmeticException. Não confundir perda por estreitamento com overflow de uma operação.

Modelo de ponto flutuante: 0,5 e 0,125 são frações binárias finitas; 0,1 não é. Usar ponto em literais de código Java; vírgula na apresentação brasileira. 0.1+0.2 em double produz 0.30000000000000004 na apresentação decimal usual. Distinguir erro de representação, arredondamento de operação, cancelamento, overflow, underflow e resultado não finito; não afirmar que todo cálculo double é inexato. NaN e Infinity não são valores monetários admissíveis. Divisão inteira por zero difere de divisão double por zero. Não recomendar epsilon universal, nem comparação aproximada para identificadores ou dinheiro.

Contrato monetário fictício M01: moeda BRL, preço unitário de 0,00 a 9999,99, duas casas decimais no formato de entrada de máquina, quantidade inteira 1–1000. Formato de entrada preço: algarismos ASCII, parte inteira de um a quatro dígitos, ponto e exatamente dois dígitos fracionários; zeros iniciais permitidos; sem sinal, espaços, notação científica ou separadores de milhar. Cancelamento/ausência separados de formato e domínio. Preço e quantidade validados antes de operar; quantidade em texto ASCII decimal sem sinal com um a quatro dígitos, valor 1–1000, zeros iniciais permitidos. Desconto por linha opcional definido como 0% ou 10%, sem entrada arbitrária de taxa. Subtotal exato = quantidade × preço; valor líquido = subtotal × (1 − taxa), arredondado uma vez por linha para duas casas com HALF_UP. Total = soma dos líquidos arredondados; limite total 9999999,99; rejeição preserva estado. Política autoral, não regra fiscal, contábil ou exigência da professora. Não usar double intermediário na solução decimal. BigDecimal(String), multiply, add, setScale(2, HALF_UP), compareTo para comparação numérica; explicar equals e escala. Não presumir divisão decimal sempre terminante.

Cenário de contraste: duas linhas independentes de 0,05 com desconto de 10%: líquido exato 0,045 por linha, HALF_UP 0,05 cada, total 0,10; se arredondar somente o agregado 0,090, total 0,09. Ambas políticas podem ser definidas em outros contratos, mas M01 exige por linha. Não declarar uma política universalmente correta. Valores monetários na documentação são fictícios, não aconselhamento financeiro.

## Direção de produção

### A. Inteiros com sinal e largura fixa

Recuperar 107,108,202. Passar de pesos positivos a peso negativo do bit mais significativo no complemento de dois, com n bits e faixa -2^(n−1) a 2^(n−1)−1. Mostrar tabela completa de quatro bits, codificação por adicionar 2^n a negativo representável, inversão e soma de um dentro da largura, extensão de sinal e diferença entre padrão e valor. Destacar mínimo sem oposto positivo representável na mesma largura. Não supor que todo sistema de sinal use complemento de dois. Exercícios de conversão e fronteira; verificar exaustivamente padrões de quatro e oito bits. Nenhum Java necessário.

### B. Operações, limites e overflow

Recuperar 203,204,307 e A. Separar resultado matemático, faixa e resultado representado. Modelo modular de oito bits: carry não é sinônimo de overflow com sinal; mostrar 127+1, -128−1 e 255+1 sem sinal. Java int e long, promoção aritmética, casts, divisão inteira truncada em direção a zero e caso MIN_VALUE / -1. Math.addExact e multiplyExact; testar multiplicação intermediária antes de ampliar (int×int atribuído a long versus promover operando). Validar antes de modificar acumulador; não testar overflow executando operações destrutivas. Exemplo Java 8 completo opcional; preservar exercícios Portugol como escritos, sem alegar comportamento específico não testado.

### C. Frações binárias e ponto flutuante

Recuperar 107,108,202,203,307 e A. Introduzir pesos fracionários 2^-1 etc.; converter 0,625=0,101 binário, demonstrar repetição de 0,1. Explicar precisão finita, sinal/expoente/significando em nível introdutório, binary32/64 e diferença entre faixa e precisão. Trabalhar 0.1+0.2, 2^53 e 2^53+1 em double, operações não finitas, zero com sinal, subnormais apenas se necessários para entender underflow. Conferir exemplos com Java 8 APIs e teste efetivo se disponível. Comparação aproximada com tolerância absoluta/relativa escolhida pelo problema e política para não finitos; sem fórmula universal. Não exigir memorizar campos IEEE ou implementar codificador.

### D. Decimais, arredondamento e dinheiro

Recuperar 203,204,307, B,C. Retomar reajuste percentual da aula204 como conteúdo acadêmico, distinguir multiplicador 1,10 de acréscimo 0,10. Definir escala, precisão, casas e formato. Comparar BigDecimal("0.1") com new BigDecimal(0.1), explicar valueOf sem prometer recuperar intenção perdida. HALF_UP e HALF_EVEN com exemplos positivos e negativos; diferença entre arredondar e truncar. Divisão 1/3 sem resultado decimal finito exige política explícita. Comparar centavos inteiros com BigDecimal, inclusive limites de inteiros e percentuais que produzem frações de centavo. M01 por linha, subtotal e total; verificar casos de empate, limites e rejeições. Exemplo Java 8 completo opcional, sem alteração de estado antes de validar.

### E. Domínio numérico e integridade dos dados

Recuperar 603,608,307 e D. Separar presença, sintaxe, conversão, faixa, escala, unidade, regra contextual. Revisitar nota NUMERIC(4,2) e domínio 0–10; precisão e escala, arredondamento na atribuição em PostgreSQL, possível rejeição após arredondar por excesso de dígitos inteiros; verificar documentação da versão escolhida. Não universalizar comportamento de SGBDs nem supor que NUMERIC preserve texto de entrada. NOT NULL e CHECK, regras de aplicação e banco, ausência versus zero, finitude e valores especiais conforme tecnologia. Se exemplificar SQL, declarar PostgreSQL como complemento, sem exigir execução, e cuidar de NaN conforme semântica específica. M01 dicionário de dados, preço/quantidade/desconto/total, limites de domínio e regra de agregado que CHECK por linha não resolve. Não aprofundar normalização relacional ou persistência. Testes de aceitação e estado anterior/posterior.

### F. Projeto integrador: orçamento e lista de compras verificáveis

Recuperar 311 integralmente e A–E. Preservar lista Swing acadêmica com double; projeto autoral separado, console ou solução escrita. Quatro entregas: contrato e dicionário; cálculo de linhas, descontos e total com previsões; programa opcional completo em Java 8 com validação e atualização somente após aceitação; relatório de testes com dados inválidos, fronteiras, tentativa de exceder limite, limpeza e nova compra. Usar novas linhas fictícias, casos de meio centavo, zero permitido, quantidade inválida, preço de três casas rejeitado, formato pt-BR de apresentação distinto da entrada de máquina, comparação BigDecimal por valor, rejeição de NaN/Infinity e cálculo sem double intermediário. Verificar que rejeição preserva acumulador e itens; não exigir implementação de GUI, banco ou persistência. Não antecipar toda máquina de estados da trilha Da decisão ao evento. Se usar código real, compilar e testar, registrar resultados efetivos. Auditoria integral ao final.

## Critérios editoriais

Cada unidade deve conter objetivos, explicação progressiva, exemplos, pistas e soluções, síntese, referências e limites. Conferir cálculos independentemente; para valores monetários usar aritmética inteira escalada ou decimal exata como oráculo, não o mesmo algoritmo double. Testar fronteiras e contraexemplos, não apenas casos felizes. Distinguir domínio de representação e formato. Não confundir exercício acadêmico com obrigação profissional, nem introduzir regras fiscais reais. Sem IDs de runtime, alteração de manifesto ou banco transversal.

Unidade A publicada: [Inteiros com sinal e largura fixa](multidisciplinas-numeros-exatos-A.md), oito capítulos e dez atividades. CI do planejamento aprovada (46641219117). 272 padrões de quatro e oito bits conferidos individualmente; 1100 verificações de interpretação, conversão, negação, extensão, fronteiras e estrutura. Próxima produção: B, Operações, limites e overflow.

Unidade B produzida: [Operações, limites e overflow](multidisciplinas-numeros-exatos-B.md), oito capítulos e doze atividades. Verificados 65.536 pares de adição de oito bits em JavaScript. Execução Java e CI pendentes. Próxima produção: C, Frações binárias e ponto flutuante, após validação desta rodada.

CI da unidade B aprovada (46642489687). Unidade C produzida: [Frações binárias e ponto flutuante](multidisciplinas-numeros-exatos-C.md), oito capítulos e doze atividades. Conferidas 2046 frações diádicas (contando repetições entre denominadores) e 14 verificações Java; compilação --release 8, execução OpenJDK 21.0.12.1, não JVM 8. CI pendente. Próxima produção: D, Decimais, arredondamento e dinheiro.

CI da unidade C aprovada (46644166466). Unidade D produzida: [Decimais, arredondamento e dinheiro](multidisciplinas-numeros-exatos-D.md), oito capítulos e treze atividades. Conferidos 200.200 casos de arredondamento em BigInt por fórmula e quociente/resto, em subconjunto do domínio M01. Execução Java e CI pendentes. Próxima produção: E, Domínio numérico e integridade dos dados.

CI da unidade D aprovada (46645050805). Unidade E produzida: [Domínio numérico e integridade dos dados](multidisciplinas-numeros-exatos-E.md), oito capítulos e doze atividades. PostgreSQL 18 explicitamente adotado como referência complementar. Conferidos 200.011 valores em milésimos no modelo matemático de arredondamento e intervalo; SQL não executado. CI pendente. Próxima produção: F, Projeto integrador: orçamento e lista de compras verificáveis.

CI da unidade E aprovada (46646521193). Unidade F produzida: [Projeto integrador de compras verificáveis](multidisciplinas-numeros-exatos-F.md), oito capítulos, quatro entregas e 18 casos de teste propostos. Execução Java e CI pendentes. Próxima etapa: auditoria integral A–F, incluindo verificação executável dos exemplos quando disponível; não declarar conclusão editorial antes dessa revisão.

CI da unidade F aprovada (46647960372). [Auditoria editorial](multidisciplinas-numeros-exatos-auditoria.md) concluída: 48 capítulos, 59 atividades e um projeto; quatro exemplos Java executados e 591 verificações complementares, 168 casos de oráculo inteiro. CI da consolidação pendente. Próxima prioridade: Da lógica aos bits e circuitos.
