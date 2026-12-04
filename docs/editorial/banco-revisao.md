# Banco transversal de revisão — contrato editorial v1

Estado: especificação editorial inicial, não contrato de runtime nem novo schema de módulos. O banco será produzido em docs/editorial/revisao/ por lotes JSON independentes, não em modules/index.json. O leitor não precisa consumir esses arquivos até integração explícita. Não alterar módulos existentes para duplicar questões de revisão.

## Estrutura de cada lote

Objeto JSON com editorial_version: 1, batch (identificador estável), exercises (array). Cada exercício possui:

| Campo | Regra |
|---|---|
| id | rev-NNNN, permanente e único entre lotes |
| title | título neutro, sem entregar a resposta |
| modules | lista não vazia de IDs aulaNNN existentes, todos exigidos para elegibilidade |
| primary_discipline | disciplina de foco editorial, pertencente a disciplines; não restringe a revisão transversal |
| disciplines | conjunto de prefixos de disciplina do manifesto, derivado dos módulos |
| objectives | lista de competências específicas, verificáveis |
| family | identificador estável da competência/procedimento predominante para reduzir repetição |
| difficulty | 1 recuperação direta; 2 aplicação/diagnóstico; 3 integração ou justificativa complexa |
| format | text ou quiz; text inclui cálculos, rastreamento, fragmentos e argumentação |
| prompt | enunciado autônomo, dados e hipóteses necessários |
| hints | lista de pistas graduais, pode ser vazia |
| solution | resposta de referência ou critérios de aceitação, incluindo alternativas quando pertinentes |
| explanation | justificativa e erro típico |
| options / answer | somente quiz: opções com id/text e identificador correto, sem ambiguidade |
| origin | autoral; referência a módulos e convenções acadêmicas sem copiar questões de apostilas |
| environment | none para revisão conceitual; outros requisitos só após integração acordada |
| estimated_minutes | estimativa editorial inteira positiva, não medição |

Todos são opcionais para progressão. Não usar required como mecanismo de desbloqueio no banco. Não presumir avaliação automática de resposta aberta. Não exigir Windows, Word, Swing, Portugol ou compilador para os lotes iniciais; fragmentos podem ser analisados manualmente. Projetos extensos permanecem em trilhas próprias, não na sessão breve.

## Elegibilidade e distribuição

Usar todos os módulos listados como requisito de conhecimento apresentado (ou explicitamente marcado como conhecido), em qualquer fluxo. A posição de liberação no percurso é a maior posição dos módulos exigidos. Questão integradora deve realmente mobilizar cada disciplina listada. Revisão diagnóstica de assunto não estudado deve ser separada e identificada. A sessão pode misturar questões monodisciplinares e integradoras; alternar assuntos e famílias quando houver alternativas. Priorizar recuperação recente, erros e conteúdos mais distantes, sem especificar algoritmo de agendamento como já implementado. Manter consulta livre e sessões por disciplina.

## Produção e critérios de qualidade

Primeiro lote piloto de 24 questões, quatro com foco principal em cada disciplina, incluindo pelo menos seis integrações reais. É um ponto de partida editorial, não teto de expansão. Depois ampliar por objetivos e sete etapas, com prioridade a operadores relacionais/lógicos, atalhos Word contextualizados, cálculos de Arquitetura com escolha de método, diagnóstico SO, estado e validação Java, requisitos/contraexemplos de Modelagem. Garantir cobertura dos 45 módulos em lotes sucessivos, não necessariamente no piloto. Não inflar contagem com variantes que trocam apenas números ou nomes. Questões curtas continuam úteis para recuperação de atalhos e conceitos. Soluções não devem presumir conhecimento além dos módulos listados.

## Verificação antes de integração

Conferir JSON válido, IDs únicos, referências existentes, disciplinas coerentes, campos obrigatórios, formato e resposta de quiz, estimativas positivas e elegibilidade por etapa. Verificar manualmente cálculos, código em papel, regras e autonomia de enunciados; comparar famílias e exemplos existentes para evitar cópias. Documentar cobertura e lacunas. Não afirmar execução de código ou certificação pedagógica apenas por validação estrutural. O piloto lote-001 e o validador scripts/validate_review_bank.py foram publicados. O gate autoriza exclusivamente nomes de lote JSON no diretório editorial e o validador; CI inclui sua execução. A verificação não altera o manifesto de runtime.


A matriz de cobertura e a política de sessões estão em [distribuicao-revisoes.md](distribuicao-revisoes.md). As famílias são rótulos editoriais provisórios; evitar subdividir artificialmente competências equivalentes.

## Expansão continuada

A expansão inicial de 149 questões não é teto. A mantenedora solicitou revisão cumulativa entre períodos, variedade, sorteio ponderado sem repetição habitual de IDs respondidos, consulta de questões acertadas, identificação formativa de déficits e domínio voluntário reversível. Ver [revisao-continuada.md](revisao-continuada.md) para política, fila de novos lotes e critérios de aceite. Preservar schema e IDs atuais até acordo; não confundir planejamento com implementação.

Correção da mantenedora: consulta de questões antigas e gabaritos somente após acerto confirmado; erros retornam para nova tentativa sem solução revelada. Priorizar fluência 2↔10 e hexadecimal complementar conforme módulos 107–109. Ver revisao-continuada.md; política anterior de consulta irrestrita fica superada para o banco de revisão.
