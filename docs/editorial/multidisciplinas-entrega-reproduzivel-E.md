# Do projeto à entrega reproduzível — E. Verificação independente e diagnóstico da entrega

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas302,304,402,505; B,C,D. Etapa 6. Entrega escrita suficiente; prática externa opcional.

## Objetivos

- Elaborar protocolo de reconstrução e verificar cada fase.
- Diagnosticar falhas por evidências, distinguindo avisos e erros.
- Comparar oráculos funcionais e identidade de artefatos.
- Registrar limites de ambiente, observação e independência.

## 1. Verificação independente: o que a evidência realmente demonstra

A aula 302 diferencia construção, execução e diagnóstico; 304 preserva metadados de edição; 402 organiza arquivos e evidências; 505 distingue versões e compatibilidade. Aqui aplicamos essas bases a uma entrega reconstruível. Verificar independentemente significa seguir um procedimento declarado a partir do material entregue, sem depender de saídas antigas ou conhecimento tácito do autor. A independência tem graus: pasta nova no mesmo ambiente, outra instalação, outra máquina, outra pessoa. Não confundir esses graus nem chamar um diretório temporário de máquina virtual isolada.

R01 é console Java puro, fonte entrega.Classificador, alvo curricular Java 8, sem dependências externas, GUI, rede ou persistência. A versão 1.0.0 identifica o projeto, não o JDK. Não executar arquivo recebido sem origem confiável; usar material didático autorizado. Entrega escrita é suficiente. Os testes automatizados de C já verificam construção e empacotamento em pasta temporária; não há necessidade de duplicar o verificador nem alterar o runtime nesta unidade.

## 2. Protocolo de reconstrução a partir da entrega

Antes da prática opcional, identificar origem, versão, inventário e instruções. Confirmar que src/entrega/Classificador.java, README.md e docs/verificacao.md correspondem ao material proposto; o relatório pode conter previsões quando ainda não há execução. Registrar sistema, arquitetura quando pertinente, versões de java/javac, perfil, codificação e diretório de trabalho. Preparar cópia em pasta nova, sem build/dist antigos. Não limpar o projeto original por exclusão.

Sequência: (1) conferir fonte e documentação; (2) criar build/classes e dist em pasta nova; (3) escolher um perfil de C; (4) compilar e verificar status antes de prosseguir; (5) verificar classe no pacote esperado; (6) executar por classes; (7) gerar/listar JAR e conferir Main-Class; (8) executar por JAR; (9) confrontar casos e registrar evidência. Comandos de referência reproduzidos da [unidade C](multidisciplinas-entrega-reproduzivel-C.md), a partir da raiz e após preparação dos diretórios:

```sh
# JDK 8 (alternativa curricular):
javac -encoding UTF-8 -d build/classes src/entrega/Classificador.java
# OU JDK 21 (perfil adicional, pasta de saída nova):
javac --release 8 -encoding UTF-8 -d build/classes src/entrega/Classificador.java
```

Escolher apenas um perfil; não executar ambos sobre a mesma saída. Após compilação bem-sucedida:

```sh
java -cp build/classes entrega.Classificador 4
jar cfe dist/R01-1.0.0.jar entrega.Classificador -C build/classes .
jar tf dist/R01-1.0.0.jar
java -jar dist/R01-1.0.0.jar 4
```

Esses são comandos individuais, não script que interrompe automaticamente em falha. Conferir cada retorno; não empacotar se compilação falhou. Em POSIX consultar imediatamente echo "$?"; PowerShell usa $LASTEXITCODE para programas nativos. Registrar os canais separadamente quando necessário. O validador usa captura textual UTF-8, normalizando quebras de linha; não equivale a comparação de bytes de stdout de todas as plataformas. As instruções JDK 8 permanecem curriculares, mas não foram executadas no CI moderno. Não exigir instalação, mudança de PATH global ou privilégios administrativos.

## 3. Diagnóstico por etapa, não por tentativa aleatória

Localizar a primeira etapa que não satisfaz seu critério. Uma falha de comando não implica defeito da linguagem; mensagem de erro pode ser consequência de etapa anterior. Formular hipótese, conferir evidência, alterar somente a condição pertinente em cópia autorizada e repetir o caso.

| Sintoma hipotético | Hipótese a investigar | Conferência segura |
|---|---|---|
| javac não encontrado | JDK ausente ou não localizado pelo shell | consultar versão e resolução de comando |
| fonte não encontrado | raiz atual errada, nome/caminho incorreto, entrega incompleta | comparar árvore e diretório |
| opção --release desconhecida | compilador 8 ou outro perfil sem opção | confirmar javac -version e escolher perfil |
| compilação com erro de símbolo | nome, importação, API ou dependência indisponível | ler primeira mensagem e fonte correspondente |
| Could not find or load main class | raiz classpath ou nome qualificado incorreto | conferir build/classes/entrega e entrega.Classificador |
| UnsupportedClassVersionError | classe mais nova que a JVM suporta | identificar classe e versões reais |
| NoClassDefFoundError | definição de classe necessária indisponível ou outra falha de carregamento/inicialização | examinar mensagem e causa; não presumir só JAR faltante |
| no main manifest attribute | JAR sem entrada apropriada | conferir manifesto e comando de empacotamento |
| recurso não encontrado em outro projeto | caminho relativo ou classpath/recurso incorreto | inventariar entradas e forma de acesso |
| resultado antigo apesar de fonte editado | artefato desatualizado ou execução de outra cópia | reconstruir em nova pasta e conferir origem |

Mensagens são exemplos, podem variar por versão e idioma. Não baixar dependência aleatória, apagar fontes, alterar regiões protegidas .form/.java ou atualizar toda a plataforma para contornar uma hipótese não verificada. Em projeto Swing, separar falha de construção de ausência de ambiente gráfico. R01 não possui recursos externos obrigatórios; o cenário de recurso é complementar.

Exemplo resolvido: classe está em build/classes/entrega/Classificador.class, execução usa -cp build/classes/entrega entrega.Classificador. O pacote já participa do nome qualificado; a raiz correta é build/classes. A correção é ajustar classpath, não remover package entrega nem mover fontes arbitrariamente.

## 4. Avisos, falhas e contrato de processo: caso real

O primeiro CI C, [46798956449](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46798956449), terminou com 22/23 pontos de entrada aprovados. O novo verificador R01 rejeitou stderr do javac ao receber avisos sobre alvo 8 obsoleto. Não havia erro de compilação demonstrado; o verificador ainda não havia completado empacotamento e testes R01. O código Java não foi alterado.

A correção 8702c00a0e324798b9a3f8150abf09206ffbb86a passou a considerar retorno de compilação, registrar diagnósticos do javac e manter verificações de classe e JAR. Os oráculos exatos de stdout, stderr e status de execução R01 e casos anteriores permaneceram. Não se trata de ignorar todo stderr de qualquer ferramenta. O [CI corrigido 46799230223](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46799230223) registrou javac exit=0, avisos de alvo 8, criação/listagem de JAR exit=0, 42/42 execuções R01 e 23/23 entradas transversais.

Distinguir: diagnóstico do compilador, código de saída da ferramenta, resultado do programa e julgamento do validador. A regra R01 exige stdout e status 0 nos válidos; stderr com mensagem específica e status 2 nos inválidos. Status 2 é comportamento esperado para entrada inválida, não falha do teste quando coincide com o oráculo. Um compilador pode emitir aviso com status 0; esse aviso continua importante para manutenção. Não remover Java 8 curricular por conveniência do CI. O JDK moderno é perfil adicional; teste real no JDK/JVM 8 permanece pendente.

## 5. Duas construções, hashes diferentes: caso real

Os logs de duas execuções distintas registram:

| Evidência | CI C 46799230223 | CI D 46800223714 |
|---|---|---|
| Commit | 8702c00a0e324798b9a3f8150abf09206ffbb86a | 0ae6e6c88bba73be7864834b47fec63bc2a1f46b |
| JDK observado | OpenJDK 21.0.13.1 | OpenJDK 21.0.13.1 |
| Fonte SHA-256 | 51eb45fcd59df7cf1664826af622222bfcc9d691bfc014f1aaf67fb5bfbdc108 | 51eb45fcd59df7cf1664826af622222bfcc9d691bfc014f1aaf67fb5bfbdc108 |
| JAR SHA-256 | e089098c4d91b5a58e9b0b2f7527001214cf51dcf2cc9f7ceff96068b1fabbb6 | 4310470faae9b765d565b51ac799f19629ac4f15766de5cfe0bea5063902a2ea |
| R01 | 42/42 | 42/42 |

Fonte: [CI C](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46799230223) e [CI D](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46800223714), jobs 143181085890 e 143184445374. O mesmo hash de fonte e os mesmos oráculos aprovados sustentam equivalência funcional nos casos testados; os hashes distintos de JAR demonstram bytes distintos. Metadados de ZIP/JAR, timestamps ou outras entradas de empacotamento são hipóteses, não causa isolada: os artefatos das duas execuções não foram comparados entrada a entrada. O verificador compara a classe empacotada com a compilada em cada construção, não compara classes de construções distintas.

Não confundir reprodução funcional com reprodução binária byte a byte. Um JAR recebido deve ser comparado ao hash confiável associado àquele artefato concreto, não ao hash de uma reconstrução anterior. Um hash coincidente não comprova autoria ou segurança. Não atribuir divergência automaticamente a ataque, corrupção ou defeito; investigar referência, versão e processo. Para afirmar reprodução binária seriam necessários controle das entradas e ferramentas e comparação específica dos bytes, fora do objetivo de R01.

## 6. Laboratório escrito: matriz de verificação e relatório

Elaborar protocolo de reconstrução e diagnóstico. Reutilizar fonte e verificador de C, README proposto de D e matriz de ambiente de B. Não copiar fonte em novo bloco nem criar segunda implementação. Registrar por caso: identificação, ambiente, pré-condição, argumentos/comando, resultado esperado, resultado observado ou não executado, evidência e eventual correção. Os casos abaixo são critérios previstos de avaliação da entrega; a suíte R01 de C tem 21 casos de argumentos por modalidade, 42 execuções, já observadas nos CIs citados. Não somar essas evidências como se fossem testes novos desta unidade.

| ID | Caso | Critério esperado |
|---|---|---|
| E-T01 | Inventário de fontes | fonte e documentação identificados |
| E-T02 | Pasta nova | sem depender de saídas antigas |
| E-T03 | JDK/Java declarados e observados | versões e perfil coerentes |
| E-T04 | JDK 8 sem --release | procedimento curricular descrito; execução pendente |
| E-T05 | JDK moderno com alvo 8 | formato de classe 52 |
| E-T06 | Compilador com avisos e status 0 | registrar diagnóstico, verificar saída |
| E-T07 | Compilação falha | interromper empacotamento |
| E-T08 | Fonte faltante/caminho incorreto | localizar discrepância, preservar origem |
| E-T09 | Nome qualificado/classpath incorreto | corrigir raiz e nome |
| E-T10 | JAR sem Main-Class | identificar configuração ausente |
| E-T11 | Classe empacotada | mesmos bytes da compilada naquela construção |
| E-T12 | Caminho de trabalho com espaços | argumentos de ferramenta delimitados corretamente |
| E-T13 | Casos válidos 1–9 | faixa, stdout, stderr e status corretos em ambos os modos |
| E-T14 | Casos inválidos de C | stdout vazio, stderr e status 2 em ambos os modos |
| E-T15 | Artefato antigo | reconstruir e identificar arquivo realmente executado |
| E-T16 | Ambiente sem Java compatível | identificar requisito, sem instalar automaticamente |
| E-T17 | Hash de arquivo recebido divergente | investigar antes de executar |
| E-T18 | Dois JARs de builds com hashes distintos | distinguir equivalência funcional testada e identidade binária |
| E-T19 | Documento incompleto ou versão divergente | corrigir instruções e associação de origem |
| E-T20 | Relatório e captura | evidências rastreáveis, sem credenciais/dados pessoais |

E-T02/05/06/11/12/13/14 têm evidência parcial ou direta no CI C/D: pasta temporária, alvo 8, avisos registrados, comparação de classe, prefixo de pasta com espaços, 42 oráculos. Isso não certifica shell interativo com espaços nem execução em máquina de outra pessoa. E-T18 é análise de logs, não comparação nova de binários. Demais cenários são exercícios escritos, não falhas provocadas no CI. Não exigir alterar sistema nem simular perda de fonte real.

Modelo de relato: "Ambiente observado: OpenJDK 21.0.13.1, CI D, job 143184445374. Procedimento: verificador dedicado de C. Esperado: 42 execuções aprovadas. Observado: 42/42 nos logs recuperados. Limites: não executei localmente, não testei JVM 8 ou PowerShell." A pessoa que realiza prática opcional deve registrar seus próprios resultados. Oito critérios de entrega: inventário, perfil, pasta nova, sequência com interrupção por falha, oráculos, diagnóstico fundamentado, comparação de evidência e limites/privacidade.

## 7. Atividades de aplicação

### E1. Independência
Pasta temporária no mesmo CI prova outra máquina?
Pista: Grau de independência.
Solução: Não; demonstra construção sem saídas antigas naquele ambiente.

### E2. Origem
Começar com JAR antigo e sem fonte demonstra reconstrução?
Pista: Material inicial.
Solução: Não.

### E3. Perfil
JDK 8 deve receber --release 8?
Pista: Opção posterior.
Solução: Não.

### E4. Sequência
Compilação falhou. Empacotar a classe antiga?
Pista: Interromper.
Solução: Não; diagnosticar antes de prosseguir.

### E5. Classpath
Classe em build/classes/entrega; qual raiz?
Pista: Pacote.
Solução: build/classes.

### E6. Versões
UnsupportedClassVersionError indica necessariamente lógica errada?
Pista: Formato de classe.
Solução: Não; investigar compatibilidade de bytecode.

### E7. Manifesto
JAR sem entrada: renomear arquivo resolve?
Pista: Metadado.
Solução: Não; conferir Main-Class.

### E8. Avisos
javac escreve aviso em stderr, retorna 0. É necessariamente falha?
Pista: Status e diagnóstico.
Solução: Não; registrar aviso e verificar saída.

### E9. Oráculo
R01 com 10 retorna 2 e mensagem esperada. O teste falha?
Pista: Contrato.
Solução: Não; é resultado esperado.

### E10. Regressão
Corrigir teste de compilação permite ignorar stderr da execução válida?
Pista: Fases distintas.
Solução: Não.

### E11. Alvo
Avisos obrigam substituir Java 8 curricular?
Pista: Requisito acadêmico.
Solução: Não.

### E12. Hashes
Mesmo fonte e JARs com hashes diferentes provam classes diferentes entre builds?
Pista: Escopo.
Solução: Não; JARs diferem em bytes, causa não isolada.

### E13. Hipótese
Pode afirmar timestamps como causa comprovada de C/D?
Pista: Evidência ausente.
Solução: Não; é hipótese.

### E14. Referência
Usar hash de JAR anterior para todo build futuro?
Pista: Artefato concreto.
Solução: Não.

### E15. Privacidade
Publicar captura contendo senha para comprovar erro?
Pista: Dados sensíveis.
Solução: Não; revisar e ocultar.

### E16. Observação
Ler CI equivale a ter executado teste local?
Pista: Fonte da evidência.
Solução: Não.

### E17. GUI
R01 aprovado certifica Swing interno?
Pista: Escopo do programa.
Solução: Não.

### E18. Prática
É necessário excluir fonte real para simular ausência?
Pista: Cópia autorizada ou escrito.
Solução: Não; analisar cenário ou usar cópia descartável.

## 8. Síntese e continuidade

Uma verificação útil delimita ambiente, origem, operação, oráculo e evidência. A falha do validador C mostrou a necessidade de distinguir aviso de compilador de erro de execução; os hashes C/D mostraram que reconstrução funcional não garante identidade binária. Não afirmar mais do que os testes demonstram. O Java 8 permanece alvo curricular e a validação real nesse ambiente é uma pendência explícita.

Em F, reunir inventário, ambiente, documentação, distribuição e verificação em quatro entregas do projeto R01. Não criar nova implementação nem transformar todas as atividades em pré-requisito obrigatório. A revisão transversal Java/Swing e a integração com Pythoteca 2 continuam pendentes.

## Registro editorial

Reconsultados capítulos pertinentes de [302](../../modules/aula302.json), [304](../../modules/aula304.json), [402](../../modules/aula402.json) e [505](../../modules/aula505.json). Apostilas originais não reabertas. Protocolo, diagnóstico e matriz de 20 cenários previstos são aprofundamentos autorais. Logs C/D recuperados, fonte e hashes comparados textualmente; nenhum novo teste de distribuição, comparação interna de JARs entre builds, máquina independente, JVM 8 real, PowerShell, NetBeans ou runtime executado nesta unidade. Verificador dedicado existente de C reutilizado sem alteração. Java 8 curricular e revisão futura Java/Swing preservados. Contrato R01, manifestos distribuídos, runtime e banco transversal intactos.
