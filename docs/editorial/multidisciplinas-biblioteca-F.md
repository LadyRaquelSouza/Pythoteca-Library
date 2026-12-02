# Biblioteca de empréstimos — F. Projeto integrador B01

**Estado:** complemento editorial, fora do manifesto distribuído.
**Bases:** aulas204,205,303–309,505,607,608,610–612; A–E. Etapa 7. Entrega escrita suficiente; prática externa opcional.

## Objetivos

- Integrar requisitos, modelo, objetos, operações, interface e relatórios.
- Rastrear regras R1–R11 e políticas B01-P01–P08 até critérios verificáveis.
- Elaborar quatro entregas coerentes e distinguir previsão de evidência.
- Justificar revisão e limites sem modificar o contrato.

## 1. Desafio integrador: uma regra, várias representações

B01 retoma o projeto de biblioteca da aula 612 e as unidades A–E. O desafio é preservar significado e comportamento entre requisitos, relações, objetos, operações, interface e relatório. Não desenvolver outro domínio nem copiar todos os capítulos anteriores. Uma entrega inteiramente escrita com modelos, pseudocódigo, esboços, rastros e critérios é suficiente e tem a mesma pontuação possível que a prática externa opcional. Não exigir Git, NetBeans, Windows, instalação, banco de dados, outra Multidisciplina concluída ou execução gráfica.

Recuperar seleção e testes de 204/205, objetos/encapsulamento de 303, componentes/eventos/diálogos/validação de 304–309, documentos de 505 e identidade/integridade/transformação/normalização/projeto de 607,608,610–612. A aula 612 já oferece projeto conceitual; aqui acrescentamos correspondência verificável entre camadas. Java 8 é referência curricular obrigatória. O fonte integral opcional BibliotecaB01.java está em C e não será duplicado. Swing convencional é extensão prática, não certificação do runtime interno.

O recorte é cadastro inicial fictício fixo e previamente validado, uma sessão em memória, agente sequencial, retirada, devolução e consulta. Não acrescentar compras, reservas, multas, login, CPF, limite de empréstimos por leitor, persistência ou concorrência ao contrato. Novos requisitos exigiriam revisão explícita.

## 2. Entrega 1: requisitos, modelo e rastreabilidade

Entregar problema, requisitos funcionais (retirar, devolver, consultar), R1–R11 da aula 612, políticas adicionais B01-P01–P08 de A, MER/DER com legenda ou descrição equivalente, dicionário, esquema lógico e justificativa de 3FN. Preservar fatos permitidos, não só rejeições. O/D/X/L/E são apelidos de exposição, IDs efetivos são inteiros positivos; título/nome podem repetir; patrimônio é candidato alternativo único e obrigatório.

Esquema de referência:
```text
Obra(id_obra PK, titulo)
Edicao(id_edicao PK, id_obra FK, ano_publicacao, descricao_edicao)
Exemplar(id_exemplar PK, id_edicao FK, patrimonio AK, situacao)
Leitor(id_leitor PK, nome, ativo)
Emprestimo(id_emprestimo PK, id_leitor FK, id_exemplar FK,
           retirada, prevista, devolucao)
```
FKs obrigatórias, cada vínculo inverso 1..1, direção obra→edições, edição→exemplares, leitor/exemplar→empréstimos históricos 0..N. R8 limita subconjunto ativo, não histórico. Ano e devolução opcionais, ausência não zero. DFs locais de B e hipótese de ausência de dependências adicionais justificam 3FN; não afirmar que PK implica normalização. Repetição E1/E4/E5 do par L1/X2 e empate de retirada E4/E5 demonstram necessidade do ID do evento.

Matriz mínima de rastreabilidade (ampliar com resultados na entrega 4):

| Regra | Modelo/condição | Operação ou consulta | Casos F |
|---|---|---|---|
| R1 | PK Obra, título não único | junção por ID | T01,T30 |
| R2 | FK Edicao→Obra | fixture/junção | T04,T30 |
| R3 | FK Exemplar→Edicao | fixture/junção | T05,T30 |
| R4 | leitor sem dependente | consulta inclui zero | T02,T31 |
| R5 | FKs de Emprestimo | referências | T06,T12,T13 |
| R6 | PK própria do evento | reempréstimo, histórico | T24,T25 |
| R7 | datas e ausência | retirada/devolução | T09,T18,T21,T23 |
| R8 | máximo um ativo por exemplar | conferir/retirar | T16,T20 |
| R9 | atividade do leitor no início | conferir retirada | T14 |
| R10 | situação do exemplar no início | conferir retirada | T15 |
| R11 | AK patrimônio | fixture válida | T07,T08 |
| P01 | IDs e cadastro fixo | identidade, ID livre | T03,T11,T17 |
| P02 | domínio textual/ano | fixture e apresentação | T01,T07,T08 |
| P03 | formato ID | conversão | T09,T10 |
| P04 | datas e referência | conversão/consulta | T09,T27,T28 |
| P05 | ordem de eventos | cronologia global | T19,T22,T25 |
| P06 | pré/pós-condições | rejeição e devolução | T16,T20,T21,T24 |
| P07 | histórico preservado | devolução/limpeza | T21,T24,T39 |
| P08 | escopo sequencial em memória | evidência e limites | T40,T42 |

Txx abrevia F-Txx da matriz do capítulo 6. Os casos de fixture hipotética são análises de integridade, não importação implementada. A tabela é cobertura mínima, não prova formal de todas as propriedades.

## 3. Entrega 2: objetos, operações e rastros

Mapear as cinco relações aos fatos/objetos, serviço responsável por invariantes e resultado de operação. Explicar identidade de domínio versus referência Java. Reutilizar o fonte da [unidade C](multidisciplinas-biblioteca-C.md) ou sua especificação escrita. Cadastro privado fixo, histórico privado, objetos imutáveis e cópia não modificável. Devolução substitui evento por versão com mesmo ID/fatos, não apaga linha. Não exigir importador ou CRUD que o fonte não oferece.

IDs de entrada: decimal ASCII canônico positivo, até 2147483647, sem trim/sinal/zero inicial. Datas ISO ano 0001..9999, calendário válido; LocalDate Java 8 na referência. Ordem de retirada C: FORMATO, ID_USADO, LEITOR_AUSENTE, EXEMPLAR_AUSENTE, LEITOR_INATIVO, EXEMPLAR_BAIXADO, EXEMPLAR_OCUPADO, ORDEM_DATAS, CRONOLOGIA; se nenhuma falhar, OK. Devolução: FORMATO, EMPRESTIMO_AUSENTE, JA_DEVOLVIDO, ORDEM_DATAS, CRONOLOGIA, ou OK. Conferir não muta; retirar/devolver repetem validação e só então efetivam. Rejeição preserva todo estado, não consome ID nem avança último evento. Último evento usa retiradas/devoluções, não previsões; empate permitido. A ausência de último evento em conjunto vazio não impede primeira operação, embora a fixture fixa não seja vazia.

Rastro resolvido S0–S6 da unidade A (datas de operação 2026-06-10; referência 2026-06-10):
| Passo | Operação | Disponíveis | Ativos | Atrasados | Encerrados |
|---|---|---|---|---|---|
| S0 | inicial | X1,X4 | E1 | E1 | E2 |
| S1 | E3 L3/X1, prevista 17/06 | X4 | E1,E3 | E1 | E2 |
| S2 | E4 L1/X1, prevista 17/06, rejeitada | X4 | E1,E3 | E1 | E2 |
| S3 | devolver E1 | X2,X4 | E3 | nenhum | E1,E2 |
| S4 | E4 L1/X2, prevista 10/06 | X4 | E3,E4 | nenhum | E1,E2 |
| S5 | devolver E4 | X2,X4 | E3 | nenhum | E1,E2,E4 |
| S6 | E5 L1/X2, prevista 17/06 | X4 | E3,E5 | nenhum | E1,E2,E4 |

Exemplo de integração: R8 exige no máximo um ativo por exemplar. B não transforma isso em unicidade do par histórico. C consulta ocupado(xi) antes de acrescentar evento. D não autoriza candidato rejeitado. E mantém relatório S1 após S2. F-T16/T20 exigem motivo e estado antes/depois. Esse encadeamento vale mais que repetir definições de PK ou if isoladamente. Entregar pseudocódigo completo referenciando C, ordem de validação, rastro e explicação de pelo menos duas regras de ponta a ponta.

## 4. Entrega 3: interface, autorização e relatório

Esboçar Retirada e Devolução com rótulos persistentes, seleções por itens/IDs, datas, Conferir, Confirmar, Limpar, resumo e estado da sessão. Distinguir E (entradas), C (candidato imutável com identidade e fotografia do estado) e S (estado do serviço). Não acessar cadastro privado de C; usar catálogo fixo de apresentação derivado de A e consultas existentes, conforme D. API genérica de projeções seria extensão. Identificadores exibidos L1/L3 distinguem Leitor A; enviar ID canônico 1/3, não rótulo ou índice. Campos inativos não participam da conferência. Operação inicialmente ausente.

Tabela mínima de transições: selecionar operação sem entrada não muta; edição invalida candidato mesmo se restaurar valor; Conferir OK cria candidato novo, rejeição preserva campos; Confirmar captura candidato/argumentos/estado e bloqueia reentrada; somente YES_OPTION com candidato atual e estado/entradas iguais autoriza revalidação e tentativa mutável; Não/Cancelar/Fechar preservam domínio e candidato ainda atual; resposta obsoleta não ressuscita candidato; sucesso consome candidato, atualiza consultas, limpa campos da operação e mantém seleção. Limpar manualmente restaura formulário inicial após autorização se houver dados; nunca cria outro Servico ou apaga histórico. Troca de operação com entrada requer confirmação conforme D; negativa restaura seleção anterior. Diálogo de limpeza/troca obsoleto não descarta novos dados. Restaurar guardas/habilitação em finally; não tratar botão desabilitado como garantia de integridade. A autorização da interface não é autenticação ou controle de acesso do serviço.

Apresentar relatório textual S0/S6 com estado e referência explícitos, ordenado por ID, disponibilidade e histórico. S6, 10/06/2026: quatro exemplares, um disponível X4, dois ativos E3/E5, zero atrasados, três encerrados E1/E2/E4, cinco eventos. O1 tem três exemplares, zero disponíveis, cinco eventos; O2 tem um exemplar disponível e zero eventos. L1 tem três eventos/um ativo, L2 um/zero, L3 um/um. L1 e L3 são dois leitores distintos com ativo. S0: dois disponíveis, um ativo/atrasado, um encerrado, dois eventos. A referência 17/06 em S6 dá zero atrasados; 18/06 dá dois, sem mutação. Se confirmação cria evento posterior à referência atual, elevar referência ao menos ao último evento e informar, conforme D. Não apresentar relatório retroativo.

Relatório não é persistência. Mensagem de sucesso deve dizer "Operação registrada nesta sessão; não persistida em arquivo ou banco". Mala direta fictícia opcional de E gera um aviso por evento atrasado, um em S0 e zero em S6 na referência 10/06. Não enviar, imprimir ou coletar dados reais. Preservar texto editável, proposta PDF opcional, revisar privacidade/legibilidade. Entregar esboços e tabela de eventos suficientes, sem JFrame executável obrigatório.

## 5. Entrega 4: verificação, documentação e evolução

Reunir matriz de cenários, estado inicial, entradas, resultado esperado, resultado observado ou não executado, origem da evidência, regra e eventual correção. Testes independentes restauram fixture; sequência de A mantém efeitos. Comparar estado() antes/depois de rejeição, conferir e consulta quando aplicável; verificar resultado e fatos, não só contagem. Não contar cada subexpressão do main como teste independente.

README proposto: finalidade B01, recorte e versão didática, origem exata do fonte C, JDK 8 curricular, perfil adicional moderno com --release 8, sem dependências externas obrigatórias, comandos e resultado. Em pasta nova com BibliotecaB01.java extraído de C, escolher apenas um perfil: javac -encoding UTF-8 BibliotecaB01.java (JDK 8) ou javac --release 8 -encoding UTF-8 BibliotecaB01.java (JDK moderno compatível). Após compilação bem-sucedida, java BibliotecaB01. Espera-se status 0 e saída 51 verificacoes B01 aprovadas seguida de quebra de linha; o oráculo do validador geral é textual conforme sua implementação, não prova igualdade de bytes ou teste em JVM 8 real. O main é suíte didática headless, não aplicativo interativo. Não distribuir binário, instalar ou alterar sistema para cumprir entrega escrita.

Evidência recuperada do [CI E 46887818752](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46887818752), job 143483519461, commit 821d43add1b99c6fae1f4b5e00747f0692e6f4f9: OpenJDK 21.0.13.1; alvo Java 8; 83 documentos, 27 fontes completos, 21 fragmentos excluídos, 24/24 entradas; R01 42/42; BibliotecaB01 exit=0 e 51 verificações agrupadas aprovadas; SHA-256 do fonte 43303c73463a7b56992439bee33d0c967aca0511b8ac8a600215c812b8f284b7. D/E reutilizaram o mesmo fonte de C. Não declarar teste local próprio por leitura de logs. Simulações auxiliares A/E conferiram rastros e contagens, não todos os inválidos. GUI, SGBD, concorrência, exportação Office e JVM 8 real não testados.

Propor uma revisão justificada do projeto, sem inventar erro observado. Exemplo: incluir referência explícita no cabeçalho do relatório evita interpretação ambígua. Uma extensão futura precisa requisito e critérios próprios: persistência exige representação, carga/validação, gravação e recuperação; JDBC exige SGBD, transações e configuração; concorrência exige garantia de R8 e condições de início sob acessos simultâneos; reserva é evento distinto de retirada; alterações cadastrais exigem política histórica. Não implementar essas extensões agora nem confundir memória com durabilidade. Preservar arquivos originais e não divulgar credenciais/capturas privadas.

## 6. Matriz integradora de aceitação

Matriz de 42 cenários numerados, reunindo e selecionando critérios de A–E. Txx em capítulos anteriores corresponde a F-Txx. Não são 42 novos testes automatizados; vários reusam evidências ou são análises conceituais. Para os casos de retirada independentes, usar S0, ID novo 3, L3/X1, retirada 10/06 e prevista 17/06 de 2026, alterando apenas condição testada. Devolução usa E1 e 10/06, salvo indicação. Casos de sequência seguem A. Em rejeição, exigir ausência de mudança do estado.

| ID | Cenário | Critério esperado |
|---|---|---|
| F-T01 | O1/O2 título igual | duas obras por ID |
| F-T02 | L1/L3 nome igual; L3 sem histórico em S0 | IDs distintos, zero eventos de L3 |
| F-T03 | ID duplicado de exemplar na fixture hipotética | conjunto inválido |
| F-T04 | edição aponta para obra inexistente | conjunto inválido |
| F-T05 | exemplar sem edição válida | conjunto inválido |
| F-T06 | empréstimo referencia leitor inexistente | conjunto inválido |
| F-T07 | patrimônio duplicado | conjunto inválido |
| F-T08 | patrimônio ausente/vazio; ano opcional ausente em caso separado | primeiro inválido; ano ausente permitido |
| F-T09 | IDs 01/+1/0/espaço/não ASCII; data 2026-02-30 | FORMATO; testar separadamente |
| F-T10 | ID máximo 2147483647 e excedente | conversor aceita máximo; rejeita excedente |
| F-T11 | ID de evento 1 já usado | ID_USADO |
| F-T12 | leitor 9 inexistente | LEITOR_AUSENTE |
| F-T13 | exemplar 9 inexistente | EXEMPLAR_AUSENTE |
| F-T14 | leitor L2 inativo | LEITOR_INATIVO |
| F-T15 | exemplar X3 baixado | EXEMPLAR_BAIXADO |
| F-T16 | X2 já ocupado em S0 | EXEMPLAR_OCUPADO |
| F-T17 | retirada E3 válida em S0 | S1, novo evento |
| F-T18 | prevista anterior à retirada | ORDEM_DATAS |
| F-T19 | retirada anterior ao último evento, 31/05 | CRONOLOGIA |
| F-T20 | S2, E4 tenta X1 após S1 | rejeitada, S1 preservado, ID livre |
| F-T21 | devolver E1 de S0 ou S1 | preservar ID/fatos, preencher devolução |
| F-T22 | devolver E1 em 09/06 após S1 | CRONOLOGIA |
| F-T23 | devolver E1 antes da retirada, 31/05 | ORDEM_DATAS |
| F-T24 | devolver E2 novamente em S0; nova retirada após devolver E1 em sequência | JA_DEVOLVIDO no primeiro; novo ID no segundo |
| F-T25 | E4 retirada/devolução e E5 retirada em 10/06 | igualdade permitida, histórico S6 |
| F-T26 | datas 2024-02-29 e 2026-02-29 no conversor | válida e inválida, respectivamente |
| F-T27 | S6 referência 17/06 e 18/06 | zero e dois atrasados, sem mutação |
| F-T28 | S6 referência anterior ao último evento | rejeitar consulta |
| F-T29 | totais S0/S6 na referência 10/06 | resumo 2,1,1,1 e 1,2,0,3 |
| F-T30 | junção de eventos por FKs em S6 | cinco linhas, todas O1, O2 preservada no acervo |
| F-T31 | agrupamentos por obra/leitor | contagens E, incluir zeros |
| F-T32 | combo reorganizado, rótulos iguais | enviar ID correto |
| F-T33 | Conferir OK | candidato criado, domínio inalterado |
| F-T34 | editar/restaurar campo após conferência | candidato ausente, reconferir |
| F-T35 | Não, Cancelar, Fechar (independentes) | nenhuma mutação |
| F-T36 | Sim candidato atual e serviço válido | efetivar uma vez, consumir candidato |
| F-T37 | Sim candidato obsoleto ou reentrada | não efetivar candidato antigo/duplicado |
| F-T38 | sucesso com evento posterior à referência | atualizar consultas e referência explícita |
| F-T39 | limpar/trocar operação com confirmação e negativa em casos separados | somente formulário muda quando autorizado; histórico intacto |
| F-T40 | relatório e mesclagem fictícia | totais/avisos coerentes, sem envio ou persistência |
| F-T41 | consulta sem mutação e fotografia não modificável | estado preservado, lista não modificável |
| F-T42 | documentação, acessibilidade e limites | origem, Java 8, texto/IDs, evidência sem alegações indevidas |

Separar subconjuntos e oráculos: T03–08 de integridade hipotética são previstos, não execução de importador; T09–28 têm cobertura direta ou parcial por C conforme caso (não afirmar todos os subcasos independentes executados); T29–31 têm conferência de contagens/junções por simulação auxiliar e parte dos totais por C; T32–40 são principalmente especificações D/E, não execução gráfica/documental; T41 fotografia foi testada em C, comparação de todo caminho de relatório permanece prevista; T42 revisão escrita. Marcar cada linha com fonte de evidência e lacuna. T01/T02 identidades e T08 ano ausente têm também verificações de fixture em C. A numeração da matriz identifica critérios, não quantidade de chamadas conferir. Não somar 51 verificações C, 42 execuções R01 e 42 cenários F como uma única cobertura B01.

## 7. Atividades de revisão e integração

### F1. Rastreabilidade
Qual caminho relaciona R8 à rejeição de S2?
Pista: Modelo, serviço, interface, teste.
Solução: Restrição de um ativo; serviço ocupado; candidato rejeitado; estado S1 preservado em F-T20.

### F2. Identidade
Por que O1/O2 não devem ser fundidas?
Pista: R1.
Solução: Mesmo título não identifica obra; PKs distintas.

### F3. Evento
Par L1/X2 mais data de retirada distingue E4/E5?
Pista: Empate P05.
Solução: Não; ambos em 10/06; ID próprio.

### F4. Normalização
Ter PK em todas as relações basta para 3FN?
Pista: DFs.
Solução: Não; justificar determinantes e candidatas sob hipóteses.

### F5. Referência
FK válida para X2 garante retirada permitida?
Pista: R8.
Solução: Não; verificar situação e ativos.

### F6. Formato
ID 03 é aceito após parseInt?
Pista: P03 antes de converter.
Solução: Não; formato não canônico.

### F7. Calendário
2024-02-29 e 2026-02-29 são ambas válidas?
Pista: Bissexto.
Solução: Apenas 2024-02-29.

### F8. Prioridade
Formato inválido e leitor inativo: qual resultado de C?
Pista: Primeira condição.
Solução: FORMATO.

### F9. Conferência
Conferir OK reserva exemplar?
Pista: Candidato versus domínio.
Solução: Não; operação sem mutação.

### F10. Rejeição
S2 consome ID E4?
Pista: P06.
Solução: Não; pode ser usado em S4.

### F11. Devolução
E1 devolvido deve desaparecer do histórico?
Pista: P07.
Solução: Não; preservar fatos e preencher devolução.

### F12. Autorização
Sim após edição que restaurou valor antigo autoriza?
Pista: Identidade do candidato.
Solução: Não; reconferir.

### F13. Limpeza
Limpar formulário deve criar novo serviço?
Pista: Estado separado.
Solução: Não; histórico permanece.

### F14. Contagem
Quantos eventos e leitores distintos com ativo em S6?
Pista: Identidade.
Solução: Cinco eventos, dois leitores distintos com ativo.

### F15. Atraso
Em S6, 17/06 e 18/06 dão quais totais?
Pista: Anterior estrita.
Solução: Zero e dois, respectivamente.

### F16. Relatório
Exportar PDF garante recuperação do domínio?
Pista: Representação.
Solução: Não; não é persistência.

### F17. Evidência
51 verificações C aprovadas certificam diálogos Swing?
Pista: Headless.
Solução: Não; interface especificada, não executada.

### F18. Evolução
Adicionar JDBC garante R8 sob concorrência automaticamente?
Pista: Coordenação.
Solução: Não; especificar restrições/transações e testar no ambiente apropriado.

## 8. Síntese, rubrica e encerramento

Rubrica editorial de 100 pontos, quatro entregas de 25. Entrega 1: requisitos/regras 8, modelo/dicionário/DFs 12, rastreabilidade 5. Entrega 2: objetos e fronteiras 6, validação e operações 10, rastros e preservação 9. Entrega 3: componentes/IDs e eventos 8, candidato/autorização/limpeza 10, consultas/relatório 7. Entrega 4: matriz e oráculos 10, evidências/limites e README 10, revisão/privacidade 5. Escrito suficiente com mesma pontuação possível; execução opcional não acrescenta bônus obrigatório. Aceitar organização alternativa que preserve contrato e justifique resultados.

Correções essenciais antes de considerar domínio demonstrado: fundir entidades por título/nome; eliminar histórico ou tratar par como chave única; admitir dois ativos por exemplar; permitir retirada inativa/baixada; mutar em conferência/rejeição/cancelamento/limpeza; ignorar candidato obsoleto; contar atraso como evento adicional; omitir referência; substituir Java 8 curricular; anunciar persistência inexistente; inventar evidência ou expor dados pessoais. Pontuação não converte essas contradições em aprovação automática. Checklist: quatro entregas, R1–R11 e P01–P08, cinco entidades e FKs, sequência S0–S6, ordem de resultados, duas operações de interface, relatório com referência, matriz e evidências, revisão e limites.

B01 encerra a produção planejada da carteira principal após auditoria editorial e CI. Isso não encerra integração técnica da Library com Pythoteca 2, revisão Java/Swing, validação em JVM 8 real, exercícios acadêmicos futuros ou carteira de expansões. As extensões continuam condicionadas aos conhecimentos e ferramentas; não inventar IDs ou schema de distribuição. O aprendizado central é manter significado e evidência ao atravessar disciplinas.

## Registro editorial

Reconsultados capítulos pertinentes dos 15 módulos [204](../../modules/aula204.json), [205](../../modules/aula205.json), [303](../../modules/aula303.json), [304](../../modules/aula304.json), [305](../../modules/aula305.json), [306](../../modules/aula306.json), [307](../../modules/aula307.json), [308](../../modules/aula308.json), [309](../../modules/aula309.json), [505](../../modules/aula505.json), [607](../../modules/aula607.json), [608](../../modules/aula608.json), [610](../../modules/aula610.json), [611](../../modules/aula611.json) e [612](../../modules/aula612.json), e unidades A–E. Apostilas originais não reabertas. Quatro entregas, rastreabilidade, 42 cenários previstos, 18 atividades e rubrica autorais. Evidências do CI E recuperadas; nenhum novo fonte completo ou alteração de validador, nenhuma execução GUI, SQL, Office, concorrência, persistência, distribuição ou JVM 8 real nesta unidade. Java 8 curricular, contrato B01, manifestos distribuídos, runtime, banco transversal, expansões e revisão futura Java/Swing preservados.
