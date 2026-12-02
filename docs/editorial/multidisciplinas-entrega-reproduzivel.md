# Do projeto à entrega reproduzível — planejamento

Registro 01/12/2026 (data local do projeto). Décima terceira iniciativa da carteira principal. Complemento editorial fora do catálogo distribuído. Décima segunda auditoria incorporada no PR 81, workflows 46794677934 e 46794677939 aprovados. Unidades A–C produzidas, D–F planejadas.

## Questão condutora

Como entregar fontes, instruções, dependências e resultados de modo que outra pessoa possa preparar um ambiente declarado, reconstruir e verificar um projeto sem depender de arquivos, caminhos ou configurações particulares do autor? Distinguir reconstrução funcional verificável de reprodução binária byte a byte, que exige controles adicionais e não será prometida. A entrega não é apenas um executável, uma captura de tela ou um atalho.

## Bases e progressão

Bases da carteira: 302,304,402,501,505. Recuperados títulos e trechos dos módulos consolidados; antes de redigir cada unidade, reconsultar integralmente capítulos pertinentes. Apostilas originais não reabertas. Controle de versão, JAR, classpath, manifesto de JAR, inventário, hashes, testes em ambiente limpo e registro de evidências constituem complementos autorais na profundidade não coberta pelas aulas. Não atribuir comandos específicos à professora sem fonte.

| Unidade | Bases diretas | Dependências internas | Etapa |
|---|---|---|---|
| A. Anatomia de um projeto | 302,402,501 | nenhuma | 4 |
| B. Ambiente, versões e dependências | 302,304,402 | A | 5 |
| C. Construção, recursos e artefatos | 302,304,402 | A,B | 5 |
| D. Documentação, versão e distribuição | 402,501,505 | A,C | 6 |
| E. Verificação independente e diagnóstico da entrega | 302,304,402,505 | B,C,D | 6 |
| F. Projeto integrador R01 | 302,304,402,501,505 | A–E | 7 |

Posições verificadas em percurso-guiado.md: 402=3 e 501=5 (etapa 1), 302=26 (4), 304=29 (5), 505=41 (6). Entrega escrita suficiente; nenhuma outra Multidisciplina obrigatória. Referências acadêmicas NetBeans 8.2/Java 8, Windows e Word contextualizadas; Linux/KDE e terminal opcionais. Exemplos CLI distinguem sintaxe de shell POSIX e PowerShell quando pertinente, sem exigir instalação, privilégios administrativos ou conexão externa.

## Fronteiras

Do algoritmo ao programa em execução ensina compilação e execução como camadas; esta trilha utiliza essas noções para reconstruir e entregar artefatos. Do arquivo ao dado persistente aborda dados da aplicação e recuperação; aqui se organiza o material de entrega, sem persistência de registros. Diagnóstico sem adivinhação fornece método geral; aqui se investiga discrepâncias entre ambientes e pacotes. Do dado ao documento e Interfaces que comunicam abordam significado e leitura; aqui a documentação é contrato operacional e evidência. Biblioteca de empréstimos será síntese posterior. Não repetir curso inteiro de Git, automação de CI, licenciamento, criptografia, instaladores, bancos ou sistemas de build; introduzir apenas conceitos necessários. Não presumir Swing interno ou Java 8 real disponível.

## Contrato R01 — pacote demonstrativo de classificação de materiais

Cenário autoral mínimo, separado de I01/P01 e demais projetos. Aplicação de console Java puro, sem GUI, rede, dados pessoais, persistência ou biblioteca externa. Um ponto de entrada qualificado entrega.Classificador; regra: exatamente um argumento de linha de comando, contendo um dígito ASCII de 1 a 9; valores 1–3 produzem "FAIXA: BASICA", 4–6 "FAIXA: INTERMEDIARIA", 7–9 "FAIXA: AVANCADA", cada saída com quebra de linha. Para ausência, excesso ou argumento fora do formato, stdout vazio, stderr "ERRO: informe um digito de 1 a 9" com quebra de linha e código de saída 2; sucesso retorna 0. Sem trim, sinais, zeros iniciais ou conversão tolerante. Argumentos não são entrada interativa. Regra simples ensinada com exemplo e tabela antes de cobrar, para concentrar esforço no artefato, não no algoritmo.

Estrutura de referência: src/entrega/Classificador.java, README.md, docs/verificacao.md. Versão didática 1.0.0, sem alegar uso integral de SemVer. Saídas geradas em diretórios novos de trabalho (por exemplo build/classes e dist/R01-1.0.0.jar), não substituir fontes. JAR com ponto de entrada entrega.Classificador; construção com javac e jar da plataforma declarada. Manifesto de JAR é metadado do artefato Java, não manifesto distribuído da Pythoteca. Pode incluir um manifesto explícito separado se ensinado, mantendo inventário coerente. Sem recursos externos obrigatórios; C usa cenário complementar de recurso textual apenas se explicar caminho/classpath e não mudar R01. NetBeans opcional, não exigir GUI Builder para console. Se abordar projeto Swing, preservar .java/.form, recursos e metadados de construção pertinentes, sem confundir .form com requisito do JAR executável.

Alvo de linguagem/API Java 8; distinguir JDK 8 (javac da versão, sem --release) de JDK moderno compatível que oferece --release 8. Registrar JDK efetivamente utilizado e versões; Java 8 real exige teste próprio. Não ensinar -source/-target isoladamente como garantia de API antiga. Comandos verificados antes de publicação, com caminhos relativos ao diretório raiz declarado, separadores e aspas contextualizados. Evitar comandos destrutivos, downloads automáticos, sudo ou mudanças globais; reconstruir em diretório novo. A existência de JAR não garante ponto de entrada, compatibilidade ou dependências. Verificação em ambiente limpo = pasta nova sem saídas antigas, com pré-requisitos declarados; não confundir com VM isolada ou máquina independente se não utilizadas.

Entregáveis: fontes e documentação editável; artefato opcional gerado; inventário distinguindo fontes, recursos, metadados, saídas e arquivos locais excluídos; versão e ambiente; instruções exatas de reconstrução/execução; matriz de entradas, stdout/stderr/códigos de saída; evidências verificáveis e limitações. SHA-256 opcional para identidade de bytes com referência confiável, não prova de autoria, segurança ou reprodutibilidade binária. Não embutir segredo, caminho absoluto pessoal ou arquivo local da IDE. Sem publicar binários em repositório editorial nem inventar pacote executado.

## Unidades e critérios

### A. Anatomia de um projeto
Recuperar projeto, pacotes, fontes .java, bytecode .class, .form, arquivo/pasta/atalho, formatos editáveis e distribuição. Ensinar inventário de fontes, recursos, metadados necessários, saídas geradas e configurações locais. Diferenciar diretório de trabalho, raiz do projeto e pacote; nomes e caminhos relativos, espaços e sensibilidade a maiúsculas conforme sistema. Propor árvores de projeto e avaliar lacunas. Sem comandos destrutivos, Java novo ou repetição de teoria de execução.

### B. Ambiente, versões e dependências
Recuperar IDE/JDK/JVM e Swing como biblioteca da plataforma. Ensinar requisitos de construção versus execução, versão declarada versus observada, dependência de plataforma versus externa, classpath introdutório, compatibilidade de linguagem/API/bytecode. JDK 8 e moderno com --release 8 como perfis distintos; registrar limitações de prova. Matriz de ambiente (SO/arquitetura quando relevante, versão JDK, ferramenta, codificação, diretório e dependências). Não exigir Maven/Gradle, gerenciadores de pacote, instalações ou runtime interno. Confirmar documentação oficial de comandos/opções antes de redigir.

### C. Construção, recursos e artefatos
Recuperar construir versus executar, configuração de classe principal, .form e recursos. Produzir fonte completo R01 com pacote e regra ensinada; mostrar javac -d em diretório preparado, java -cp e jar com classe principal, executar java -jar. Sintaxes compatíveis com perfis declarados; conferir documentação Java oficial. Diferenciar saída gerada e origem editável, manifesto Java e manifesto da Pythoteca, caminho relativo e classpath. O validador atual identifica classe pública em Markdown, extrai arquivo por nome e executa entry point simples: classe com package exige tratamento explícito. Antes de publicar, adaptar minimamente o validador apenas se necessário, preservando inventário/oráculos/compatibilidade anteriores, com revisão de regressão; não alterar pacote do R01 só para contornar o teste. Verificar args, stdout, stderr e saída 0/2 em casos explícitos ou teste headless dedicado, sem falsificar oráculo. Não executar GUI no CI.

### D. Documentação, versão e distribuição
Recuperar formatos editáveis/PDF/TXT, Salvar como, versões, privacidade de capturas e distribuição. Elaborar README com finalidade, requisitos, árvore, comandos por perfil, exemplos, limitações e solução de problemas. Registro de versão do projeto separado de versão JDK e nome de arquivo; introduzir commits/tags como identificadores opcionais, não exigir Git. Inventário e cópia de entrega em pasta nova; conferir conteúdo, excluir saídas antigas e configurações pessoais desnecessárias sem apagar originais. Se usar ZIP, distinguir empacotamento de execução, inspecionar entradas e evitar extração insegura. Integridade SHA-256 e procedência contextualizadas; não confundir hash com assinatura. Sem publicar executáveis externos ou incluir chaves.

### E. Verificação independente e diagnóstico da entrega
Recuperar logs da IDE, falhas de compilação, execução e lógica; arquivos/atalhos; compatibilidade e revisão documental. Reconstruir em diretório novo com fontes declarados, sem usar artefato prévio, registrar ambiente, comandos, saídas e códigos de retorno. Comparar execução por classes e JAR; distinguir stdout/stderr e status. Verificar falta de JDK, entrada qualificada incorreta, ausência de classpath/recurso, divergência de versão, caminho/maiúsculas, documento incompleto e artefato stale com cenários escritos e não destrutivos. Não executar código não confiável, não afirmar independência de máquina com teste só em pasta temporária. CI do fonte não equivale a teste de distribuição; se possível, acrescentar teste explícito de construção/empacotamento/execução R01 separado do teste de fonte, sem alterar runtime. Se indisponível, registrar limitação e manter entrega escrita suficiente.

### F. Projeto integrador R01
Quatro entregas: (1) inventário e árvore do projeto com finalidade; (2) matriz de ambiente e plano de construção/artefato; (3) README, versão e pacote de distribuição proposto; (4) protocolo de reconstrução, testes e diagnóstico com evidências e revisão. Rubrica editorial clara, resolução escrita e prática externa com mesma pontuação possível. Casos mínimos: 1/3/4/6/7/9, 0/10/vazio/sinal/zero inicial/espaço/dígito não ASCII, nenhum e vários argumentos, saída/erro/status, classe principal qualificada, fonte faltante, JDK inadequado, caminho com espaço, build limpo, JAR executável versus fontes, documento e versão coerentes, divergência de hash e limites. Não exigir reprodução binária, Git, CI próprio, VM, Windows ou GUI. Distinguir testes previstos, observados e não executados.

## Validação e publicação

Meta de oito capítulos por unidade, recuperação, objetivos, explicações, exemplos resolvidos, atividades com pistas e soluções, síntese e registro editorial. Atividades não obrigatórias em bloco. Consultar módulos e fontes oficiais quando pertinentes; verificar cálculos e comandos antes de afirmar observação. Registrar exemplos completos no validador no mesmo PR, com inventário, SHA-256, oráculos e limites; manter alvo Java 8 e execução headless. Para R01, planejar suporte mínimo a pacote e oráculo de stderr/status conforme contrato, sem enfraquecer casos existentes. Catálogo e Java aprovados no head final antes de merge.

Manifestos distribuídos, runtime, banco transversal, carteira ampliada e exercícios acadêmicos pendentes preservados. Revisão transversal Java/Swing após estabilização da Pythoteca 2 permanece obrigatória. Não confundir suporte de ferramentas externas com ambiente interno. Próxima produção A após CI duplo e incorporação do planejamento.

CI do planejamento aprovado (46795319585 e 46795319503), PR 82 incorporado. [Unidade A](multidisciplinas-entrega-reproduzivel-A.md): oito capítulos, 18 atividades com pistas e soluções, inventário R01 e oito critérios previstos. Sem novo fonte Java, construção ou distribuição executada. Contrato R01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados. CI duplo pendente; próxima produção B após aprovação e incorporação.

CI da unidade A aprovado (46795862353 e 46795862362), PR 83 incorporado. [Unidade B](multidisciplinas-entrega-reproduzivel-B.md): oito capítulos, 18 atividades com pistas e soluções, matriz de ambiente e oito critérios previstos. Perfis JDK 8 e JDK 21 com --release 8, referências Oracle, dependências e classpath. Sem novo fonte Java ou execução de construção. Contrato R01 e revisão futura Java/Swing preservados. CI duplo pendente; próxima produção C após aprovação e incorporação.

CI da unidade B aprovado (46796654788 e 46796654902), PR 84 incorporado. [Unidade C](multidisciplinas-entrega-reproduzivel-C.md): oito capítulos, 18 atividades, oito critérios previstos, fonte completo entrega.Classificador e 21 casos de argumentos em duas modalidades (42 execuções previstas). Validador mantém oráculos anteriores e acrescenta inventário de nome qualificado, construção em pasta temporária, inspeção de JAR e oráculos exatos de stdout/stderr/status. CI duplo pendente; próxima produção D após aprovação e incorporação. Contrato R01 e revisão futura Java/Swing preservados.
