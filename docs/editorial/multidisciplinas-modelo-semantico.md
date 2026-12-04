# Multidisciplinas — proposta de modelo semântico 0.1

Estado: proposta editorial para discussão, não contrato de distribuição aprovado. LIB-INT-01/02/04/05/06/07. 03/12/2026. Base Library main 25fcaff617898ca4c087b488c308d2a3ff77972f; PR 102 head anterior 61f1613822098030691a17a58ff8d636699d7905, partição integral ainda sem CI registrado. Pythoteca-2 main 88914de2a46f6fae7cb6ff34a5cf01d6dfa4c32d; Cryptotheca main fdeb43c0eb0fe19d99259297ebe2e4c76f64c7c5. Reconsultados STUDY-001, REVIEW-001, CATALOG-V2, CATALOG_SIGN e encaminhamentos dos dois projetos. Não há aprovação interprojetos inferida.

## 1. Escopo e separação

Modelo lógico independente da serialização, do envelope criptográfico e do armazenamento de progresso. Abrange carteira principal de 14 trilhas, 84 unidades, 670 capítulos, 979 atividades avulsas, 14 projetos, 56 entregas em 58 seções. Os 45 módulos acadêmicos e banco transversal mantêm identidades e contratos próprios. Não criar conteúdo acadêmico ausente. Não transformar consulta livre em desbloqueio. Não converter acervo antes de acordo e piloto. Preservar originais editoriais e referências de revisão.

## 2. Entidades candidatas

| Entidade | Relações e informação necessária |
|---|---|
| Acervo | identidade do tipo, versão semântica, lista ordenada de trilhas; não geração criptográfica |
| Trilha | identidade estável, título, propósito, áreas, unidades, ordem recomendada explícita |
| Unidade | identidade, título, trilha, bases, relações de dependência/recomendação, etapa indicativa, objetivos e problema quando existentes, capítulos ordenados |
| Capítulo | identidade, título, unidade, sequência de blocos e referências a atividades/entregas |
| Bloco | identidade quando referenciado, tipo de conteúdo, papel pedagógico e visibilidade; texto, tabela, código, lista ou representação textual, sem execução implícita |
| Atividade | identidade, capítulo proprietário, enunciado, pistas ordenadas, solução de referência e instruções de evidência/autoavaliação quando existentes |
| Projeto | identidade, unidade F proprietária, desafio, contrato, entregas ordenadas, critérios e avaliação; não duplicar atividades F |
| Entrega | identidade própria, projeto, sequência, referências ordenadas a segmentos dos capítulos; evidências/alternativas quando declaradas |
| Critério | identidade, avaliação proprietária, descrição, evidência mínima, referências de retomada, peso somente se fonte o declarar |
| Referência | alvo tipado (aula/unidade/capítulo/recurso externo), finalidade (base, dependência, recomendação, consulta, proveniência), texto e fonte |
| Proveniência | revisão de fonte, caminho, digest dos bytes, intervalos revisados, transformações e evidência; não estado do aluno |

Identidades de projeto/entrega/atividade não são posições de tela. A ausência de seção própria de problema ou objetivos não autoriza fabricar texto; manter informação quando incorporada a capítulos ou metadados. Conteúdo deve possuir proprietário único; referências não criam cópias com progresso independente. Texto original pode aparecer em mais de uma vista por referência, não por duplicação persistida.

## 3. Identidade e evolução

Proposta de namespace lógico distinto de aula e rev-*: identificador de trilha e identificadores estáveis dentro dela, sem colisão global após qualificação. Exemplos meramente ilustrativos: multi/bit-a-imagem/A, multi/bit-a-imagem/A/ch-01, multi/bit-a-imagem/A/act-A1. Não são IDs aprovados, caminhos físicos ou formato de banco. Manter registro explícito de identidade e aliases, proibir reuso de ID aposentado; reordenar não renumera identidade. Separar rótulo exibido de chave persistida. Offset, título, digest, índice e revisão Git não são identidade de progresso.

Versão de esquema, revisão de conteúdo, revisão de fonte e geração de publicação são dimensões distintas. Fixar revisão imutável em sessão/avaliação; mudanças meramente apresentacionais e mudanças semânticas exigem classificação explícita. Não reinterpretar respostas antigas sob novo gabarito. Migração de progresso depende de correspondência revisada, preservação de histórico e política de incompatibilidade; não reiniciar ou remapear silenciosamente. Identidades de capítulos, entregas, critérios e atividades devem sobreviver a reordenação, e divisão/fusão exige decisão documentada.

## 4. Dependências e modos

Distinguir bases acadêmicas consultadas, conhecimento necessário, sugestão de preparação, etapa indicativa, referência de leitura e capacidade executável. Dependências internas formam DAG; validar alvos e ciclos, não inferir pela ordem dos arquivos. Conhecimento equivalente permitido, sem tornar conclusão anterior condição técnica de leitura. Ordem recomendada é explícita e não precisa ser topológica única. Piloto Do bit à imagem: A,B,C,E,D,F; C exige A, recomenda B; E exige A, não D; D exige B/C; F exige B/C/D/E. Conferir bases de cada unidade no plano, não inferir de links no registro. Nenhuma outra Multidisciplina obrigatória.

Estudo por disciplina e percurso principal compartilham progresso por ID de aula; Multidisciplinas têm modo e progresso próprios; revisão transversal continua opcional e separada. Consultar uma referência acadêmica não marca aula concluída. Projetos e atividades avulsas têm estados distintos. Escrita suficiente, práticas opcionais; ausência de capacidade desativa execução, não leitura nem avaliação escrita. Não exigir que todas as atividades sejam feitas para avançar.

## 5. Blocos, atividades e avaliação

Preferir estrutura tipada com sequência ordenada e conteúdo inerte. Avaliar representação de texto enriquecido restrito, tabelas com cabeçalhos/células, listas, blocos monoespaçados com whitespace exato; não aceitar HTML ativo, carregamento remoto automático ou comandos executados por presença de código. Papel e visibilidade independentes do tipo: explicação, exemplo, tarefa, pista, solução, evidência, registro editorial. Revisar trechos mistos; falhar fechado em caso de delimitação desconhecida, não revelar soluções automaticamente. Exibir solução apenas mediante ação explícita quando designada como referência de atividade/projeto. Exemplos resolvidos de ensino não são automaticamente respostas ocultas.

Atividades abertas conservam enunciado, pista, solução de referência/possível e alternativas; não inventar resposta canônica, quiz ou autocorreção. 23 pistas inline exigem separação sem perder bytes originais. Projetos: seis rubricas qualitativas com evidência e retomada, quatro avaliações em prosa, quatro pontuadas (100 pontos em quatro entregas de 25). Permitir avaliação qualitativa, critérios textuais e pesos explícitos; não converter tudo para notas. Pontuação não implica autocorreção. Preservar condições essenciais, subcritérios, revisão sugerida e solução de referência. Dois projetos possuem entrega 3 em duas seções; uma identidade de entrega, dois segmentos. Unidades F tardias têm também atividades numeradas independentes.

## 6. Capacidades e execução

Separar linguagem declarada, finalidade (fragmento, programa completo, pseudocódigo, comando ilustrativo, representação), ambiente de referência, requisitos e evidência de execução. Matriz de capacidades aprovada pelo aplicativo, não inferida de cercas. Java 8 curricular obrigatório; JDK moderno com alvo 8 não substitui teste JDK/JVM 8 real. Swing convencional e variante compatível documentadas separadamente. Não executar SQL, shell, código remoto ou fragmentos por leitura. Executor isolado, ação explícita, recursos/limites e política de arquivos acordados; nenhum mecanismo novo autorizado. Revisão futura Java/Swing preservada.

## 7. Fidelidade e proveniência

Manter bytes originais no repositório; usar revisão imutável, SHA-256 do fonte para evidência de correspondência (não assinatura) e intervalos UTF-8 [início,fim) para rastreabilidade. Os scripts existentes fornecem candidatos, não verdade semântica. Cada segmento fonte precisa destino semântico ou classificação editorial explícita; recomposição e cobertura sem lacunas/duplicação acidental; referências a segmentos não duplicam bytes. Registrar transformações permitidas (remoção de delimitadores de apresentação, separação de marcadores) com mapeamento verificável. Não normalizar Unicode, quebras ou espaços de código indiscriminadamente. Distinguir versão do texto de versão renderizada. Revisão de campos ambíguos, rubricas, metadados e links antes de aceite. Testar casos com tabelas, Unicode, código, links, pistas inline e soluções multilinhas; comparar contagens e conteúdo, não somente quantidade. Manter registro editorial consultável separadamente, sem confundir evidência CI com nota.

## 8. Fronteira de publicação e segurança

PYTHCAT2 existente autentica índice único modules schema 2; não reaproveitar envelope como se cobrisse novos acervos. Modelo 0.1 não define JSON definitivo, magic, assinatura, caminhos de distribuição, limites ou chaves. LIB-INT-01 deve definir snapshot autenticado multiacervo, identidade/tipo, versão, caminhos restritos, tamanhos e hashes, bytes exatos assinados, ausência/extra, consistência referencial, âncora, geração, rollback, compatibilidade e ativação coerente. Validação de estrutura e semântica no produtor/consumidor; Cryptotheca valida e assina bytes de publicação revisada, não interpreta mérito pedagógico. Hash sem âncora não autentica origem. Preservar assinatura editorial separada da identidade APK, material descartável para ensaio, staging sem cofre, autorização explícita e gates de produção. Não aceitar fallback unsigned. Limites defensivos e vetores negativos compartilhados, inclusive dados desconhecidos, duplicatas, ciclos e caminhos inseguros. Nenhuma mudança de manifesto, assinatura ou ferramenta criptográfica neste PR.

## 9. Portas de aceite e decisões em aberto

- G0: PR 102 validado (partição integral, quatro testes, CI catálogo e Java); bloqueador de consolidação desta base.
- G1: revisar modelo lógico com Pythoteca-2 (parser, progresso, navegação, capacidades) e Cryptotheca (fronteira autenticada e validador); acordar identidade/versionamento, representação de conteúdo, visibilidade, limites e política de migração. Registrar decisões e divergências nos encaminhamentos, não considerar aceito por este documento.
- G2: especificar serialização e fixtures de contrato sem alterar publicação vigente; determinar caminhos, versão, representação de blocos, registro de IDs, revisão de metadados e rubricas.
- G3: conversor/validador e piloto Do bit à imagem (6 unidades, 46 capítulos, 33 atividades, 4 entregas), fidelidade e casos negativos; leitura, progresso, autoavaliação e referências em Pythoteca-2, assinatura descartável em etapa coordenada.
- G4: homologar piloto antes de converter as outras 13 trilhas; testar corpus completo, preservar v2 e publicação anterior; nenhuma autorização de produção implícita.

Questões abertas: granularidade de atualização e identidade de blocos; representação restrita de rich text e tabelas; critérios de revisão e compatibilidade de sessão; contrato de progresso de projetos; limites reais de Android; resolução de referências acadêmicas e rubricas; relação entre geração global e acervos. Não congelar valores provisórios sem decisão dos responsáveis. Preservar todos os planos de expansão e exercícios acadêmicos futuros. Esta proposta não altera manuscritos, inventário, scripts, banco transversal, manifesto ou outros repositórios.
