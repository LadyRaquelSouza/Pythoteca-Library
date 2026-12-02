# Do projeto à entrega reproduzível — F. Projeto integrador R01

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas302,304,402,501,505; A–E. Etapa 7. Entrega escrita suficiente; prática externa opcional.

## Objetivos

- Integrar inventário, ambiente, construção, documentação e distribuição.
- Aplicar contrato R01 e oráculos de processo sem alterar o fonte.
- Elaborar protocolo verificável, diagnóstico e relatório com revisão.
- Distinguir evidência recuperada, execução própria e previsão.

## 1. O desafio: entregar para reconstrução

R01 integra as competências A–E em uma entrega de software verificável. A tarefa não é inventar outro classificador, mas possibilitar que uma pessoa autorizada compreenda e reconstrua a versão 1.0.0 sem depender das configurações privadas do autor. Reutilizar integralmente o fonte completo da [unidade C](multidisciplinas-entrega-reproduzivel-C.md), sem duplicá-lo como novo bloco Java. A entrega escrita é suficiente; execução externa opcional, com a mesma pontuação possível.

Recuperar 302 (JDK, pacotes, construção), 304 (fontes e metadados de edição), 402 (arquivos, cópias e preservação), 501 (originais e formatos) e 505 (versões, proteção e distribuição). Inventário de software, JAR, oráculos de processo e rastreabilidade são aprofundamentos autorais. Não exigir conclusão de outra Multidisciplina, Git, conta externa, VM, NetBeans, Windows, instalação de Java ou acesso administrativo.

Contrato: entrada qualificada entrega.Classificador; exatamente um argumento de um dígito ASCII 1–9. Faixas 1–3 BASICA, 4–6 INTERMEDIARIA, 7–9 AVANCADA, com prefixo FAIXA: e quebra de linha. Sucesso stdout, stderr vazio, status 0. Qualquer argumento inválido, nenhum ou vários argumentos: stdout vazio, stderr ERRO: informe um digito de 1 a 9 com quebra de linha, status 2. Sem trim, zeros iniciais ou sinais; sem GUI, rede, persistência ou dependências externas. Não mudar contrato para facilitar empacotamento.

## 2. Entrega 1 — inventário e árvore

Entregar finalidade, origem do fonte, estrutura e classificação dos itens. Árvore de referência da entrega editável:

```text
R01-1.0.0-fontes/
  src/
    entrega/
      Classificador.java
  README.md
  docs/
    verificacao.md
```

A raiz contém src, README e docs. A pasta externa pode ter outro nome. Os arquivos README e verificacao são entregáveis a elaborar, não arquivos já materializados nesta unidade. Na resolução escrita, indicar fonte original por referência exata a C; na prática, materializar o bloco original na localização indicada e registrar eventual diferença de codificação ou quebra de linha.

| Item | Categoria | Decisão |
|---|---|---|
| Classificador.java | fonte | necessário à reconstrução |
| README.md | documentação de origem | necessário à entrega compreensível |
| docs/verificacao.md | relatório | identifica previsões/evidências |
| build/classes/entrega/Classificador.class | saída gerada | reconstruir, não depender de versão anterior |
| dist/R01-1.0.0.jar | artefato gerado | distribuição opcional, associado à versão |
| preferências privadas de IDE | configuração local | excluir da cópia quando desnecessárias |

R01 não exige .form nem recursos externos; isso não autoriza excluí-los de projetos Swing que os utilizam. Se um futuro projeto depender de metadados de construção ou bibliotecas, inventariar por responsabilidade, não por extensão. Copiar para pasta nova, conferir a seleção e preservar originais. Não realizar exclusões reais. Explicar por que um atalho, uma captura e um JAR sem fontes não bastam para reconstrução.

## 3. Entrega 2 — ambiente e construção

A matriz de ambiente distingue requisitos e observações. Java 8 permanece referência curricular; JDK 21 é perfil adicional com --release 8, não substituição. O formato de classe esperado é versão principal 52. A execução em JVM 8 real continua pendente no relatório editorial; não atribuir ao estudante teste que não realizou.

| Dimensão | Perfil curricular | Perfil adicional |
|---|---|---|
| JDK de construção | 8 | 21 com --release 8 |
| Codificação do fonte | UTF-8 explícita | UTF-8 explícita |
| Diretório | raiz da cópia R01 | raiz de outra cópia R01 |
| Saída de classes | build/classes | build/classes |
| Ferramenta JAR | jar do JDK declarado | jar do JDK declarado |
| Execução | Java compatível, testar JVM 8 | Java efetivamente observado |
| IDE/bibliotecas externas | não obrigatórias | não obrigatórias |

Registrar SO, arquitetura quando pertinente, versões efetivas de java/javac e localização de comandos sem divulgar dados pessoais. Preparar build/classes e dist em pasta nova, conforme C. Escolher somente uma compilação:

```sh
# JDK 8:
javac -encoding UTF-8 -d build/classes src/entrega/Classificador.java
# OU JDK 21, em outra pasta nova:
javac --release 8 -encoding UTF-8 -d build/classes src/entrega/Classificador.java
```

Conferir status e classe esperada; interromper se falhar. Após sucesso:
```sh
java -cp build/classes entrega.Classificador 4
jar cfe dist/R01-1.0.0.jar entrega.Classificador -C build/classes .
jar tf dist/R01-1.0.0.jar
java -jar dist/R01-1.0.0.jar 4
```
São comandos individuais, não script com interrupção automática. Classe qualificada entrega.Classificador, classpath build/classes e Main-Class no manifesto. Não confundir manifesto do JAR com manifesto distribuído da Pythoteca. Em caminho com espaços, delimitar argumentos adequadamente ao shell. Em prática opcional, não alterar PATH global ou instalar automaticamente ferramentas. Descrever como verificar resultado de cada fase, mesmo na entrega escrita.

## 4. Entrega 3 — README, versão e distribuição

Preparar README operacional, aproveitando D: finalidade, versão 1.0.0, fonte e árvore, pré-requisitos, perfil de construção, comandos da entrega 2, exemplos de sucesso/erro, diagnóstico e limites. Instrução de uso deve funcionar sem caminhos absolutos pessoais. A versão do projeto, JDK, nome de arquivo, revisão Git opcional e SHA-256 têm significados distintos.

Exemplo de trecho de uso: ao fornecer 4, espera-se FAIXA: INTERMEDIARIA em stdout, stderr vazio, status 0. Ao fornecer 10, espera-se stdout vazio, ERRO: informe um digito de 1 a 9 em stderr, status 2. Indicar que ambos os textos terminam em quebra de linha. Argumento vazio deve ser passado como argumento vazio, não confundido com ausência de argumento. A matriz de testes pode descrever vetores de argumentos em vez de depender da sintaxe de um shell.

Propor distribuição selecionada em pasta nova; ZIP de fontes é opção de transporte, não requisito ou prova de execução. JAR é artefato opcional separado. Se realmente gerado, vincular ao fonte/revisão e calcular hash do arquivo concreto; não usar hash histórico de outro build como universal. Não afirmar assinatura ou autenticidade com base apenas em hash. Se apenas escrita, marcar pacote e artefato como propostos, não produzidos.

Revisar presença de chaves, credenciais, configurações privadas, notificações em capturas e informações ocultas de documentos. Preservar originais; PDF adicional não substitui documentação editável. Não publicar binário, enviar arquivo a terceiros ou extrair conteúdo desconhecido para cumprir a atividade. A entrega deve declarar limitações e procedimento para comunicar falhas sem dados pessoais.

## 5. Entrega 4 — protocolo, diagnóstico e revisão

Reunir matriz de ambiente, inventário e README. Conferir correspondência entre os três antes de construir. Definir sequência de operações com critério de parada. Para cada caso da matriz seguinte registrar ambiente, pré-condição, argumentos ou comando, expectativa, observação (ou não executado), evidência, hipótese/correção quando aplicável. Usar rótulos distintos para previsão, execução própria e evidência recuperada de CI. Não simular resultados como reais.

Exemplo resolvido 1: compilação emite aviso sobre alvo 8 e termina com status 0. Registrar aviso, conferir classe e seguir se critérios da construção forem atendidos. O primeiro CI de C rejeitou stderr do compilador; a correção distinguiu diagnóstico e status sem enfraquecer oráculos do programa. Não abandonar Java 8 por esse aviso.

Exemplo resolvido 2: classe está em build/classes/entrega/Classificador.class, mas lançamento utiliza -cp build/classes/entrega entrega.Classificador. Hipótese: raiz incorreta. Conferir árvore, corrigir para build/classes e repetir. Não remover package.

Exemplo resolvido 3: logs C e D registram fonte idêntico, 42/42 execuções aprovadas e hashes de JAR distintos. Concluir equivalência funcional nos casos testados e diferença de bytes, não igualdade binária nem causa específica da diferença. Para comparar recebimento de um artefato, usar referência confiável daquele arquivo concreto.

A revisão deve propor pelo menos uma melhoria justificada de documentação ou procedimento (por exemplo explicitar a raiz antes do comando), sem inventar falha observada. Em prática externa, registrar o ambiente efetivo; não alterar arquivos originais nem executar material desconhecido.

## 6. Matriz integradora e evidências

Casos de argumentos de C: cada vetor abaixo é uma execução por modalidade classes e JAR. stdout/stderr são texto com quebra de linha nos canais indicados; vazio significa sem conteúdo. Os oráculos exatos do CI usam captura textual UTF-8 com normalização de quebras de linha. Não exigir igualdade de bytes de saída entre plataformas.

| ID | Argumentos | stdout | stderr | Status |
|---|---|---|---|---:|
| F-T01–03 | 1, 2, 3 individualmente | FAIXA: BASICA | vazio | 0 |
| F-T04–06 | 4, 5, 6 individualmente | FAIXA: INTERMEDIARIA | vazio | 0 |
| F-T07–09 | 7, 8, 9 individualmente | FAIXA: AVANCADA | vazio | 0 |
| F-T10 | nenhum | vazio | mensagem de erro | 2 |
| F-T11 | 1 e 2 | vazio | mensagem de erro | 2 |
| F-T12 | string vazia | vazio | mensagem de erro | 2 |
| F-T13 | 0 | vazio | mensagem de erro | 2 |
| F-T14 | 10 | vazio | mensagem de erro | 2 |
| F-T15 | 03 | vazio | mensagem de erro | 2 |
| F-T16 | +3 | vazio | mensagem de erro | 2 |
| F-T17 | -3 | vazio | mensagem de erro | 2 |
| F-T18 | espaço antes de 3 | vazio | mensagem de erro | 2 |
| F-T19 | espaço depois de 3 | vazio | mensagem de erro | 2 |
| F-T20 | espaço isolado | vazio | mensagem de erro | 2 |
| F-T21 | dígito árabe-indiano ٣ | vazio | mensagem de erro | 2 |

Mensagem de erro = ERRO: informe um digito de 1 a 9. Os 21 vetores em duas modalidades correspondem a 42 execuções previstas e já observadas no CI de C/E, não a novos testes criados em F.

| ID | Cenário adicional de entrega | Critério |
|---|---|---|
| F-T22 | Inventário/origem | fonte e documentos identificados, sem atalho substituto |
| F-T23 | Fonte faltante ou caixa divergente no nome | conferir árvore e corrigir origem em cópia |
| F-T24 | JDK inadequado ou indisponível | identificar requisito, não instalar automaticamente |
| F-T25 | Pasta nova com espaços | argumentos corretos, sem saídas antigas |
| F-T26 | Compilação com aviso/status 0 | registrar aviso e conferir classe |
| F-T27 | Compilação falha | interromper empacotamento |
| F-T28 | Classpath/nome qualificado incorreto | diagnosticar raiz e nome |
| F-T29 | Classe gerada | formato principal 52 esperado |
| F-T30 | JAR e manifesto | entrada correta, classe empacotada igual à compilada naquele build |
| F-T31 | Entrega só de JAR ou fonte sem README | identificar insuficiência para reconstrução documentada |
| F-T32 | Versão/documentação incoerentes | corrigir associação ao fonte e comandos |
| F-T33 | Hash recebido diverge | investigar versão, origem e transferência antes de executar |
| F-T34 | Hashes distintos entre builds aprovados | distinguir comportamento testado de identidade binária |
| F-T35 | JDK/JVM 8 real | registrar pendência se não executado |
| F-T36 | Relatório e privacidade | origem da evidência, limites e dados sensíveis tratados |

São 36 cenários numerados (21 vetores e 15 cenários adicionais); não somar como 36 novas execuções automatizadas. Evidência recuperada do [CI E 46801118063](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46801118063), job 143187504692, commit 74e1fc01b66e7572e94ff82295966d6915d06b3b: OpenJDK 21.0.13.1, 42/42 execuções e 23/23 entradas transversais; fonte SHA-256 51eb45fcd59df7cf1664826af622222bfcc9d691bfc014f1aaf67fb5bfbdc108; JAR SHA-256 200a6fbba71a15c137779e4f8ef6824810e275ce0fd971a860d3ddf0be6a3e0f. O verificador de C também inspeciona formato, conteúdo do JAR e classe empacotada, em pasta temporária com espaços. Não comprova comandos interativos em PowerShell, outra máquina, distribuição pública, JVM 8 real, Swing ou runtime interno. Não afirmar que a causa da diferença de hashes foi isolada. A matriz escrita pode usar esses logs como evidência recuperada, indicando o que falta verificar.

## 7. Atividades de revisão e integração

### F1. Inventário incompleto
A entrega contém apenas JAR, atalho e captura. O que falta para reconstruir R01?
Pista: Origem e instruções.
Solução: Fonte autorizado, documentação, requisitos e procedimento verificável; não confundir atalho com cópia.

### F2. Árvore
Onde localizar Classificador.java e qual a raiz de fontes?
Pista: Pacote entrega.
Solução: src/entrega/Classificador.java; raiz src.

### F3. Metadados
É seguro aplicar a ausência de .form em R01 a qualquer projeto Swing?
Pista: Papel do arquivo.
Solução: Não; preservar metadados necessários à edição visual.

### F4. Ambiente
java está disponível e javac não. Qual conclusão possível?
Pista: Fases.
Solução: Execução pode ser possível; reconstrução ainda não demonstrada.

### F5. Perfil 8
Qual ajuste ao comando --release 8 para JDK 8?
Pista: Opção posterior.
Solução: Usar javac da versão 8 sem --release, mantendo codificação e diretório de saída.

### F6. Alvo
Compilar em JDK 21 com --release 8 e executar em 21 demonstra qual limite?
Pista: Ambiente observado.
Solução: Construção para alvo 8 e execução em 21; JVM 8 real ainda não testada.

### F7. Classpath
A execução usa -cp build/classes/entrega. Como corrigir?
Pista: Raiz antes do pacote.
Solução: Usar -cp build/classes entrega.Classificador.

### F8. Empacotamento
jar tf mostra a classe. É suficiente para afirmar execução válida?
Pista: Manifesto e oráculos.
Solução: Não; conferir entrada e executar casos.

### F9. Limites
Quais resultados esperados para 3, 4 e 7?
Pista: Fronteiras.
Solução: BASICA, INTERMEDIARIA e AVANCADA com prefixo FAIXA: em stdout, status 0.

### F10. Formato
Por que 03 e ٣ não são aceitos?
Pista: Formato ASCII exato.
Solução: 03 tem dois caracteres; ٣ não é dígito ASCII 1–9.

### F11. Argumentos
Nenhum argumento e um argumento vazio são o mesmo vetor?
Pista: Quantidade versus valor.
Solução: Não; ambos inválidos, por razões distintas.

### F12. Oráculo
10 retorna 2 e mensagem correta em stderr. O teste falha?
Pista: Contrato.
Solução: Não; stdout vazio e demais expectativas satisfeitas significam aprovação.

### F13. Aviso
javac emite aviso e status 0. O que registrar?
Pista: Diagnóstico e saída.
Solução: Aviso, status e verificação de classe; não rejeitar apenas pela presença de stderr.

### F14. Versão
README 1.0.0 e JAR antigo renomeado. Qual correção?
Pista: Nome não comprova origem.
Solução: Associar versão e fonte corretos, reconstruir e conferir.

### F15. Hash
Fonte igual, JAR diferente e mesmos oráculos aprovados. Qual conclusão?
Pista: Escopo de equivalência.
Solução: Bytes do JAR diferem; comportamento coincide nos casos testados; causa não isolada.

### F16. Integridade
Referência de hash confiável não coincide com arquivo recebido. Qual providência?
Pista: Artefato específico.
Solução: Não executar; conferir referência, versão, origem e transferência.

### F17. Privacidade
Relatório contém caminho pessoal e notificação com credencial. Como revisar?
Pista: Minimização.
Solução: Preservar informação técnica, remover dados sensíveis da cópia a distribuir.

### F18. Evidência
Você leu logs de CI com 42/42, sem executar localmente. Como relatar?
Pista: Origem da observação.
Solução: Evidência recuperada do CI identificado; execução local e JVM 8 real não observadas.

## 8. Síntese, rubrica e encerramento

Rubrica editorial de 100 pontos: entrega 1, 25 (finalidade/contrato 8, árvore e categorias 12, preservação 5); entrega 2, 25 (ambiente e alvo 10, sequência e artefato 10, critérios de parada 5); entrega 3, 25 (README operacional 12, versão/distribuição 8, privacidade/integridade 5); entrega 4, 25 (matriz e oráculos 10, diagnóstico/revisão 8, evidência e limites 7). Resolução escrita e prática externa têm mesma pontuação possível. Não penalizar ausência de execução opcional honestamente registrada. Exigir correção de contradições essenciais antes de considerar domínio demonstrado: alterar contrato R01, eliminar requisito curricular Java 8, usar artefato antigo como prova de reconstrução, anunciar sucesso com oráculo incompatível, inventar evidência ou expor credenciais. Rubrica não converte esses problemas em aprovação automática.

Checklist final: quatro entregas coerentes; fonte original referenciado; árvore e versão identificadas; perfis JDK distintos; sequência verificável; casos de argumento e canais/status corretos; distribuição proposta ou observada rotulada; evidência rastreável; revisão justificada; originais e privacidade preservados. Não exigir novo programa, Git, VM ou instalação. O próximo passo editorial é a décima terceira auditoria transversal A–F. A integração técnica, validação em JVM 8 real e revisão Java/Swing da Pythoteca 2 permanecem pendentes. Biblioteca de empréstimos é próxima iniciativa da carteira principal, não pré-requisito deste projeto.

## Registro editorial

Reconsultados capítulos pertinentes de [302](../../modules/aula302.json), [304](../../modules/aula304.json), [402](../../modules/aula402.json), [501](../../modules/aula501.json) e [505](../../modules/aula505.json). Apostilas originais não reabertas. Quatro entregas, matriz de 36 cenários numerados, atividades e rubrica autorais. Evidências do CI E recuperadas; verificador e fonte de C reutilizados sem alterações. Nenhum novo teste de JVM 8 real, execução em máquina independente, pacote distribuído, JAR publicado ou comparação binária executado nesta unidade. Java 8 curricular obrigatório, contrato R01, manifestos distribuídos, runtime, banco transversal e revisão futura Java/Swing preservados.
