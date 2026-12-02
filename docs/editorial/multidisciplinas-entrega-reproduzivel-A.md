# Do projeto à entrega reproduzível — A. Anatomia de um projeto

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas302,402,501. Etapa 4. Entrega escrita suficiente.

## Objetivos

- Distinguir projeto, fontes, recursos, metadados, documentação e artefatos.
- Relacionar raiz, diretório de trabalho, caminhos e pacotes Java.
- Elaborar inventário de entrega sem confundir origem e saída gerada.
- Identificar lacunas de reconstrução e preservar os originais.

## 1. O projeto é mais que o programa

A aula 302 apresenta a aplicação Java como unidade de organização no NetBeans; 402 distingue arquivos, pastas e atalhos; 501 distingue originais editáveis e formatos de distribuição. A integração dessas bases em um inventário de entrega é aprofundamento autoral.

Um programa pode ser executado a partir de um artefato já construído, mas o projeto reúne os elementos necessários para compreender e reconstruir esse artefato. Ter um JAR não significa ter o código-fonte; ter um arquivo .java não significa ter todos os recursos e configurações necessários; ter um atalho não significa possuir o programa ao qual ele aponta.

Exemplo: uma colega recebe somente um atalho para CadastroAlunos em uma pasta do computador de origem. O atalho pode apontar para um destino inexistente na máquina dela. Enviar o projeto completo, suas dependências declaradas e instruções tem finalidade diferente. Não copiar indiscriminadamente todo o diretório pessoal do autor: selecionar o material necessário, revisar privacidade e explicar o ambiente. Nesta unidade desenhamos e inventariamos; não executamos construção nem distribuição real.

## 2. Fontes, recursos, metadados e saídas

Classificar arquivos segundo sua responsabilidade, não apenas extensão ou localização.

| Categoria | Exemplo | Papel |
|---|---|---|
| Fonte | src/entrega/Classificador.java | Código editável para construção |
| Recurso de origem | imagem ou texto utilizado pela aplicação | Conteúdo que pode ser necessário à construção ou execução |
| Metadado de construção | configuração de projeto, script ou manifesto de origem | Descreve como preparar o artefato |
| Metadado de edição | formulário .form do NetBeans | Permite continuar edição visual quando utilizado |
| Documentação | README.md, docs/verificacao.md | Requisitos, instruções e evidências |
| Saída gerada | .class, JAR construído | Resultado da construção |
| Configuração local | preferências privadas da IDE, caminhos pessoais | Dados específicos do ambiente, normalmente não necessários na entrega |

A categoria depende da origem e função: um JAR gerado pelo próprio projeto é saída; um JAR de biblioteca de terceiros pode ser dependência necessária. Um recurso gerado durante a construção pode também ser saída intermediária. Não excluir arquivo apenas pela extensão. Inventariar quem o produz, quem o utiliza, se é necessário para editar, construir ou executar, e como obtê-lo de maneira autorizada.

No projeto Swing acadêmico, o GUI Builder trabalha com .java e .form. Preservar ambos e configurações de construção pertinentes ao entregar o projeto editável. O .form não precisa necessariamente acompanhar o JAR executável, pois seu papel é a edição visual; recursos de execução continuam necessários conforme o programa. Não editar à força regiões protegidas ou apagar metadados do projeto.

## 3. Raiz, diretório de trabalho e caminhos

A raiz do projeto é a pasta adotada como referência para organizar seus arquivos. O diretório de trabalho é a pasta que um processo considera atual ao resolver determinados caminhos relativos. Eles podem coincidir ou não: abrir um projeto na IDE não garante que cada execução tenha a mesma pasta de trabalho.

Um caminho absoluto identifica um local a partir da raiz do sistema de arquivos ou volume, conforme plataforma; um caminho relativo depende de uma referência. Exemplo Linux: /home/aluna/projetos/R01/src/entrega/Classificador.java. Exemplo Windows: C:\Projetos\R01\src\entrega\Classificador.java. São caminhos fictícios, não requisitos. A partir da raiz R01, src/entrega/Classificador.java descreve o mesmo percurso conceitual em ambos os casos. Separadores, regras de nomes, unidade e sensibilidade a maiúsculas variam conforme ambiente. Usar / em árvores documentais não garante que todo comando aceite essa sintaxe.

Exemplo resolvido: com raiz R01, README.md fica na raiz; docs/verificacao.md fica em docs. Se o diretório atual for docs, o caminho relativo para README.md é ../README.md. Dois arquivos chamados README.md em pastas distintas não são automaticamente o mesmo arquivo. Ao documentar um comando, indicar de onde ele deve ser executado. Nomes contendo espaços são permitidos em muitos ambientes, mas podem exigir aspas conforme shell. Não impor nomes sem acento como regra universal; preferir nomes previsíveis e verificar compatibilidade.

Não confundir caminho de arquivo, URL, atalho, pacote Java e classpath. Classpath é referência de busca de classes e recursos, a aprofundar em B/C; não precisa coincidir com diretório atual.

## 4. Pacotes e organização Java

A aula 302 apresenta pacotes, fontes e classe principal. Um pacote organiza nomes de classes. No projeto de referência, a raiz de fontes será src, o pacote entrega corresponde à pasta entrega dentro dela, e a classe pública Classificador será definida no arquivo Classificador.java. A identidade qualificada da classe é entrega.Classificador, não src.entrega.Classificador, nem entrega/Classificador.java. A declaração package entrega; identifica o pacote no código; não é uma instrução de criação automática de pasta.

A estrutura convencional de fontes deve corresponder ao pacote para facilitar descoberta, construção e manutenção. Um compilador pode aceitar arquivos explicitamente indicados fora dessa organização em situações específicas; isso não torna a estrutura indiferente para ferramentas de projeto. A saída compilada deverá respeitar a organização de pacotes necessária à localização de classes; exemplo esperado build/classes/entrega/Classificador.class.

Um projeto pode conter mais de uma classe com main. Configurar o ponto de entrada é diferente de apagar as demais classes. Em R01 adotaremos apenas entrega.Classificador como entrada; não há necessidade de criar JFrame ou utilizar editor visual. Na atividade acadêmica de NetBeans, selecionar a classe principal adequada preserva fontes úteis.

Exemplo: duas classes chamadas Tela em pacotes cadastro e consulta possuem nomes qualificados distintos. Uma classe de mesmo nome no mesmo pacote pode provocar conflito. Não escolher pacote apenas pela pasta atual da pessoa. Não é necessário escrever código Java nesta unidade; C apresentará o fonte completo e os comandos de construção.

## 5. Original editável e material de distribuição

A aula 501 distingue DOCX e ODT editáveis, PDF destinado a distribuição e TXT de texto simples. Exportar PDF não substitui necessariamente o original editável; renomear extensão não converte formato. A mesma distinção se aplica conceitualmente à entrega de software: o JAR construído pode permitir execução, mas não substitui fontes e instruções necessárias para reconstrução. A analogia não implica equivalência técnica entre PDF e JAR.

README.md será documento de texto com convenções Markdown para leitura por pessoas e ferramentas compatíveis. A extensão não transforma conteúdo em programa; Markdown não é requisito de execução de R01. docs/verificacao.md registrará protocolo e resultados, distinguindo previsto de observado. A documentação precisa acompanhar a versão dos fontes; uma captura não comprova todos os arquivos ou passos, nem substitui o original.

Salvar fontes não equivale a construir; construir não equivale a executar; executar uma vez não comprova funcionamento em outro ambiente. Saídas antigas podem continuar disponíveis após mudança nos fontes. Uma entrega que contém apenas um JAR antigo pode parecer correta quando o projeto atual não foi reconstruído.

Copiar para uma pasta de entrega nova, verificar o conjunto e preservar originais é preferível a excluir arquivos desconhecidos. Não utilizar Shift+Delete para limpar projeto; a aula 402 adverte que exclusão sem Lixeira pode impedir recuperação. Não confundir Lixeira e backup, nem atalho e cópia. A revisão de distribuição e versões será aprofundada em D.

## 6. Laboratório escrito: inventário R01

O [planejamento](multidisciplinas-entrega-reproduzivel.md) define R01: aplicação de console Java puro com ponto de entrada entrega.Classificador, um argumento ASCII de 1 a 9 e classificação em três faixas, sem bibliotecas externas obrigatórias, GUI, rede ou persistência. Não implementar agora. O algoritmo será ensinado em C.

Árvore de referência proposta, não estrutura já criada em disco:

```text
R01/
  src/
    entrega/
      Classificador.java
  README.md
  docs/
    verificacao.md
  build/                       (gerado)
    classes/
      entrega/
        Classificador.class
  dist/                        (gerado)
    R01-1.0.0.jar
```

O arquivo Java e os documentos são materiais de origem; build/classes e dist são saídas planejadas. Não exigir que já existam antes da construção. R01 não possui imagens, banco, .form, JAR de terceiros ou arquivo privado necessário. A versão didática 1.0.0 será contextualizada em D; não confundir com versão do JDK. Uma configuração de construção que venha a ser adotada deve ser incluída no inventário como origem, não como saída descartável.

| Item | Editar/reconstruir | Executar artefato |
|---|---|---|
| Classificador.java | necessário | não é entrada do JAR já construído |
| README.md | necessário para entrega compreensível | orienta execução, não é classe Java |
| docs/verificacao.md | necessário para evidência da entrega | não é requisito da JVM |
| Classificador.class | gerável a partir da origem | necessário na execução por classes ou dentro do JAR |
| R01-1.0.0.jar | gerável, opcional na entrega de fontes | necessário para execução pela modalidade JAR |
| JDK/plataforma declarada | requisito a detalhar em B | ambiente compatível necessário, não incluído por presunção |

Caso de diagnóstico: entrega contém um atalho, Classificador.class antigo, uma captura da execução e README com caminho absoluto pessoal, mas não Classificador.java. Pode haver alguma saída executável em condições específicas, porém não há conjunto suficiente para reconstrução. Correção proposta: obter fonte autorizado, organizar árvore, declarar ambiente, substituir instruções dependentes de caminho pessoal e reconstruir em pasta nova; não inventar que a correção já foi executada.

Entregue árvore, inventário com categoria/origem/finalidade/necessidade de cada item e indicação do diretório de trabalho. Explique como distinguir entrega de fontes e entrega de artefato. Oito critérios previstos: raiz identificada; fonte no pacote coerente; nome qualificado correto; documentação presente; saídas separadas; requisitos externos declarados sem inventar dependências; caminhos relativos contextualizados; originais preservados e ausência de arquivos privados desnecessários. Não executar exclusão ou criar arquivos reais para cumprir a atividade.

## 7. Atividades de aplicação

### A1. Projeto
Um JAR executável é necessariamente o projeto editável completo?
Pista: Artefato versus origem.
Solução: Não; pode faltar fonte, documentação e configuração.

### A2. Atalho
Enviar apenas um atalho garante que destinatário possui o programa?
Pista: Destino.
Solução: Não; atalho aponta para um destino.

### A3. Fonte
Qual papel de Classificador.java?
Pista: Origem editável.
Solução: Código-fonte necessário à reconstrução.

### A4. Saída
Classificador.class é normalmente origem editável do projeto Java?
Pista: Compilação.
Solução: Não; é saída gerada.

### A5. Dependência
Todo JAR deve ser classificado como saída descartável?
Pista: Origem e uso.
Solução: Não; pode ser dependência necessária.

### A6. Formulário
Para preservar edição visual NetBeans, basta apagar .form e manter .java?
Pista: Metadados de edição.
Solução: Não; preservar os dois e configurações pertinentes.

### A7. Raiz
Raiz do projeto e diretório de trabalho são sempre iguais?
Pista: Referências distintas.
Solução: Não; depende da configuração de execução.

### A8. Relativo
Partindo de R01, qual caminho para verificacao.md em docs?
Pista: Árvore.
Solução: docs/verificacao.md.

### A9. Retorno
Partindo de R01/docs, qual caminho para README.md na raiz?
Pista: Pasta pai.
Solução: ../README.md.

### A10. Portabilidade
C:\\Projetos\\R01 precisa existir em todo computador?
Pista: Exemplo local.
Solução: Não; documentar raiz relativa.

### A11. Espaços
Um caminho com espaço é necessariamente inválido?
Pista: Shell e sistema de arquivos.
Solução: Não; pode exigir aspas e tratamento adequado.

### A12. Pacote
Qual nome qualificado da classe Classificador em entrega?
Pista: Pacote e classe.
Solução: entrega.Classificador.

### A13. Fonte raiz
O nome da classe começa com src.entrega?
Pista: Raiz de fontes não é pacote.
Solução: Não.

### A14. Entrada
Várias classes main obrigam excluir todas menos uma?
Pista: Configuração.
Solução: Não; escolher ponto de entrada apropriado.

### A15. Formato
Renomear DOCX para PDF converte o documento?
Pista: Conteúdo versus extensão.
Solução: Não; exportar ou converter adequadamente.

### A16. Construção
Salvar fonte garante que JAR existente está atualizado?
Pista: Saída antiga.
Solução: Não; reconstruir e verificar.

### A17. Entrega segura
Para preparar pacote, deve apagar arquivos desconhecidos do original?
Pista: Preservação.
Solução: Não; selecionar cópia em pasta nova e conferir.

### A18. Evidência
Captura de execução prova que destinatário consegue reconstruir R01?
Pista: Escopo da evidência.
Solução: Não; necessita origem, ambiente, instruções e verificação.

## 8. Síntese e continuidade

Projeto, programa e artefato não são sinônimos. O inventário conecta cada item a seu papel: editar, construir, executar ou compreender. Pacotes e caminhos organizam nomes e localização, enquanto a documentação informa referências e condições. Um arquivo gerado pode ser útil, mas não substitui sua origem. A entrega deve ser intencional, não cópia indiscriminada do computador.

Em B, identificaremos os requisitos que permitem construir e executar R01, distinguindo versões, dependências e ambientes. C apresentará fonte completo e construção verificável. Nesta unidade, resolução escrita suficiente; nenhuma instalação, compilação, mudança de configuração ou exclusão é necessária.

## Registro editorial

Reconsultados capítulos pertinentes de [302](../../modules/aula302.json) (Criar um projeto, Pacotes e arquivos, Classe principal, Construir e executar, Painéis e editor visual), [402](../../modules/aula402.json) (1–3) e [501](../../modules/aula501.json) (3–4). Apostilas originais não reabertas. Inventário, árvores, caminhos exemplares e oito critérios previstos são aprofundamentos autorais. Nenhum fonte Java completo, comando de construção, instalação, distribuição, exclusão ou teste de reconstrução executado. Contrato R01, manifestos, runtime, banco transversal e revisão futura Java/Swing preservados.
