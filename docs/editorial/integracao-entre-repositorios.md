# Registro de encaminhamentos — integração entre repositórios

02/12/2026. Origem: desenvolvimento editorial Pythoteca-Library, após incorporação do PR 97 em efca6fbeada070a505247e23979163a183cc95f1. Carteira principal: 14 trilhas, 84 unidades, 670 capítulos, 979 atividades avulsas e 14 projetos integradores. Consolidação em multidisciplinas-consolidacao.md. Nenhuma alteração do catálogo distribuído.

## Encaminhamentos externos

- Pythoteca-2: [PR 100](https://github.com/LadyRaquelSouza/Pythoteca-2/pull/100), docs/integration/pythoteca-library/HANDOFF.md, head 24a091aa0b8346286e14ab41edb4d2fcec5455b9. LIB-P2-01..07: publicação ampliada, formato multidisciplinar, navegação/progresso, revisão/percurso, capacidades de execução, distribuição e backup.
- Cryptotheca: PR 63 no repositório privado, docs/integration/pythoteca-library/HANDOFF.md, demandas LIB-CT-01..05: contrato criptográfico, validador e publicação, confiança e continuidade, Suite Android, backup. Não reproduzir documentação privada, segredos ou detalhes operacionais privados neste repositório público.

Ambos encaminhamentos inicialmente publicados em PRs documentais; aprovação e incorporação devem ser verificadas no repositório de destino. São propostas, não implementação ou autorização de produção. IDs são referências de acompanhamento, não IDs de runtime.

## Responsabilidade da Library

| ID | Demanda | Prioridade proposta | Dependência |
|---|---|---|---|
| LIB-L-01 | Inventário estrutural dos 84 documentos, variações editoriais e requisitos de conversão sem perda | P0 | nenhuma |
| LIB-L-02 | Proposta conjunta de contrato de acervos, identidades estáveis, pré-requisitos, referências, exercícios e projetos | P0 | LIB-P2-01/02, LIB-CT-01 |
| LIB-L-03 | Conversor e validador com piloto Do bit à imagem, preservando ordem A,B,C,E,D,F e dependências reais | P1 | contrato aprovado |
| LIB-L-04 | Segundo piloto com Java e projeto complexo, validação de referências, roundtrip e evidência de interoperabilidade | P1 | piloto inicial e LIB-CT-02 |
| LIB-L-05 | Conversão restante das 14 trilhas, banco transversal e percurso conforme contrato aprovado | P1 | pilotos homologados |
| LIB-L-06 | Revisão transversal de Java 8 e Swing, exemplos acadêmicos e multidisciplinares, exercícios futuros | P1 | matriz real LIB-P2-05 |
| LIB-L-07 | Preparação de snapshots revisados para publicação autenticada | P1 | LIB-P2-01/06, LIB-CT-02/03 |
| LIB-L-08 | Expansões e exercícios acadêmicos futuros preservados, sem antecipar conteúdo curricular | P2 | planejamento e materiais reais |

P0: desenho prioritário; P1: desenvolvimento dependente ou paralelo; P2: evolução futura. Não são datas de entrega. A especificação precede schema/IDs definitivos; não inserir Markdown diretamente no runtime. Consulta livre, conhecimento equivalente, progresso próprio das Multidisciplinas e escrita suficiente continuam requisitos. O banco transversal não substitui Multidisciplinas. Não alterar PYTHCAT2 ou manifestos existentes por iniciativa unilateral. Não bloquear leitor teórico por ambiente de execução indisponível.

## Processo de continuidade

Ao detectar demanda externa, registrar origem, evidência, revisão consultada, proposta, dependências, critérios de aceite, limitações, destino e PR. Manter documentação pública restrita ao que pode ser publicado. A frente de destino confirma se demanda é nova, já atendida, bloqueada, substituída ou rejeitada com justificativa. Atualizar este registro quando houver decisão verificável. Não declarar integração pronta por documento ou CI editorial. Assinatura comprova integridade/autenticidade sob confiança adequada, não qualidade pedagógica. Chaves privadas, dados reais e material acadêmico privado nunca entram nos repositórios públicos.

Próximo incremento local proposto: LIB-L-01, inventário estrutural e de formatos sem alterar arquivos curriculares ou manifestos. Acordar LIB-L-02 antes de conversão definitiva. Não iniciar expansão nova automaticamente, nem interromper frentes independentes de aplicativo e criptografia.
