# Instrumentos numéricos equivalentes — piloto editorial 0.2

06/12/2026. Base 23a971d16dce3542b2de227f1b2db8661d91ad17, PR 135 incorporado após catálogo 47710400021 e Java 47710400174 aprovados. Complementa revisao-dominio-longitudinal.md. Leitura focal dos 28 itens associados a aula107–109 nos seis lotes (14 anteriores e 14 do lote 006); não é revisão integral das apostilas nem calibração pedagógica.

## 1. Mapa focal ampliado

Cada ID aparece uma vez nesta tabela por foco primário nesta auditoria. Associação não implica evidência individual automática; preservar objetivos secundários, sem dupla contagem. As oito competências da 0.1 permanecem candidatas; acrescenta-se recorte de transferência, não requisito de domínio de toda Arquitetura.

| Foco | IDs rev- | Observação |
|---|---|---|
| Símbolos e base | 0028,0159 | 0028 inclui octal; não exigir no núcleo |
| Pesos | 0150,0151 | resultado e parcelas |
| Seleção | 0153 | método exigido |
| Divisões | 0154 | método exigido |
| Largura, capacidade, valor e grafia | 0054,0152,0155,0156,0157 | distinguir representação de compreensão de fronteira |
| Conferência | 0122,0123,0158 | erros de ordem, zeros internos, valor |
| Hexadecimal por pesos | 0160,0163 | complementar |
| Hexadecimal por grupos | 0161,0162 | complementar |
| Transferência endereçamento | 0003 | posições, endereço, capacidade |
| Transferência códigos textuais | 0032,0088 | domínio textual não equivale a numeral; 0088 complementar |
| Transferência RGB | 0004,0037,0056,0113,0135 | evidências de lógica, Java e modelagem separadas |
| Transferência imagem/interface | 0039,0086 | escala, matriz e bytes; não prova conversão |

Total: 28 IDs únicos. Núcleo de conversões binário/decimal: 14 referências nos seis primeiros focos (inclui 0028 com octal; usar somente parte pertinente); hexadecimal direto: quatro; transferência: 10. Não contar 0088 como treino de conversão hexadecimal. Não transformar exercício interdisciplinar em avaliação exclusiva de uma disciplina.

## 2. Dois instrumentos sintéticos A/B

Nove posições com requisitos idênticos, parâmetros distintos. São exemplos públicos de desenvolvimento, não prova reservada, não IDs de banco, não instâncias distribuídas. Sem sorteio de alternativas, sem resposta literal enviada ao avaliador. Em N01, a tarefa é apontar o único numeral inválido entre três e justificar; em N03 listar pesos aceitos e rejeitados da largura mínima; em N04 registrar quocientes e restos até zero e resultado; em N07 indicar valor representado e corrigir; em N09 declarar quantidade de posições, último endereço decimal/binário e capacidade em bytes. N09 é módulo de transferência separado e não requisito para confirmar apenas núcleo de conversões. Núcleo A/B tem oito posições. Não calibrado: mesma estrutura não garante dificuldade empírica equivalente.

| Slot | Foco | Tarefa | Entrada A | Entrada B | Avaliação necessária |
|---|---|---|---|---|---|
| N01 | simbolos | Reconhecer numeral inválido e justificar pela base | 1101₂, 1021₂, 1010₂ | 1011₂, 1102₂, 1001₂ | contextual/formal de símbolos |
| N02 | pesos | Converter por soma de pesos, com zero interno | 1010011₂ | 1100101₂ | formal de etapas |
| N03 | selecao | Converter por seleção; indicar pesos aceitos e rejeitados | 109₁₀ | 115₁₀ | formal de etapas |
| N04 | divisoes | Converter por divisões sucessivas; registrar quocientes/restos | 173₁₀ | 181₁₀ | formal de etapas |
| N05 | largura | Representar valor em exatamente oito bits | 53₁₀ | 57₁₀ | formal de resultado |
| N06 | largura | Indicar menor largura sem sinal para potência de dois e explicar fronteira | 64₁₀ | 256₁₀ | formal + contextual |
| N07 | conferencia | Conferir afirmação incorreta pelos pesos e corrigir numeral | 91₁₀ = 1011001₂ | 107₁₀ = 1101001₂ | formal + contextual |
| N08 | largura | Comparar numeral com e sem zero inicial; distinguir valor e comprimento | 001011₂ e 1011₂ | 001101₂ e 1101₂ | formal + contextual |
| N09 | transferencia | Calcular número de posições e último endereço, um byte por posição | 9 bits | 11 bits | formal + contextual |

### Referência interna de desenvolvimento (não mostrar durante avaliação)

| Slot | A | B |
|---|---|---|
| N01 | 1021₂ | 1102₂ |
| N02 | 64+16+2+1=83 | 64+32+4+1=101 |
| N03 | 1101101₂; aceita 64,32,8,4,1; rejeita 16,2 | 1110011₂; aceita 64,32,16,2,1; rejeita 8,4 |
| N04 | 86r1,43r0,21r1,10r1,5r0,2r1,1r0,0r1; 10101101₂ | 90r1,45r0,22r1,11r0,5r1,2r1,1r0,0r1; 10110101₂ |
| N05 | 00110101₂ | 00111001₂ |
| N06 | 7 bits; 6 bits até 63 | 9 bits; 8 bits até 255 |
| N07 | 89≠91; 1011011₂ | 105≠107; 1101011₂ |
| N08 | 11 em ambos; 6 e 4 bits | 13 em ambos; 6 e 4 bits |
| N09 | 512 posições/bytes; 511; 111111111₂ | 2048 posições/bytes; 2047; 11111111111₂ |

N01 requer razão: dígito 2 não permitido na base 2. N08 exige declarar que zeros iniciais não alteram o valor, mas alteram comprimento. N09 requer distinguir número de posições de endereço máximo (origem zero). Conferir cálculo via oráculo exato; não comparar prosa por igualdade literal. Formas não compartilham valores dos pares correspondentes; isso não prova novidade em relação a todo histórico. A/B não são designações de grupo de estudantes. Todos os slots requerem resposta individual; não entregar tabela de referência na UI. Em caso de erro, preservar tentativa e permitir revisão sem entregar gabarito. Consulta apenas após acerto confirmado.

## 3. Cobertura e capacidades atuais

N05 é diretamente compatível com o conceito de gerador de conversão por resultado/largura, após validação do contrato consumidor e de novidade; N02–N04 não podem ser reduzidos a esse formato. N01, N06–N09 requerem critérios adicionais, parte formal e/ou contextual; não afirmar que já existe correção automática. Instrumento completo não é operacional hoje. Para cada slot, registrar avaliador/revisão/finalidade, evidência e condição de assistência. Não considerar H2 experimental como acerto acadêmico.

Proposta de cobertura para simulação, não limiar aprovado: núcleo exige cobertura de seis focos, oito slots; largura possui três observações (formato, fronteira, grafia). Uma ocorrência por outros focos é insuficiente para inferência robusta; ampliar antes de uso real. Transferência N09 reportada à parte. Se um slot obrigatório não tiver candidato inédito/avaliador disponível, informar cobertura incompleta; não trocar método por resultado, nem reciclar questão correta para maquiar cobertura. Futuros instrumentos devem considerar mais famílias e dificuldade, versões comparáveis e assistência. Sem nota/limiar definitivo.

## 4. Vetores de comportamento (propostas, não testes executados)

| Cenário | Estado esperado |
|---|---|
| Oito slots corretos, evidência válida mas única por foco | cobertura do instrumento piloto; não certificação robusta de domínio |
| N04 indisponível | incompleto, sem nota global ou erro imputado |
| N03 numeral correto sem pesos | parcial ou insuficiente conforme rubrica; não acerto integral |
| N05 correto, N06 incorreto | distinguir largura de representação e fronteira |
| N08 pendente, N09 correto | transferência não compensa núcleo ausente |
| Reavaliação B com N07 incorreto após A correta | preservar A; sugerir revisão de conferência |
| B com item já acertado ou consultado, sem substituto equivalente | cobertura indisponível; não alegar novidade |
| Ajuda não prevista em N04 | evidência formativa, não autônoma equivalente |
| Resposta H2 experimental correta | sem autoridade para domínio ou liberação de gabarito |

## 5. Próximos passos

Produzir simulação editorial reproduzível de cobertura e comparação, com vetores negativos e critérios versionados; ampliar mapa para Lógica e Java 8; planejar lote 007 com lacunas de símbolos, métodos, fronteiras e transferência. Não autorar exercícios práticos acadêmicos reservados à mantenedora. Verificar fontes curriculares acessíveis antes de expansão. Encaminhar ao consumidor após revisão, sem duplicar worker/armazenamento da Pythoteca 2. H1-D01–D05 preservadas, H3 proporcional, H4 e G1 Multi abertos. Nenhum modelo real, banco, manifesto, runtime ou dados pessoais alterados. Valores aritméticos conferidos por JS independente para conversões e capacidades; não houve verificador persistente de instrumentos, execução em Android ou calibração.

## 6. Simulação editorial reproduzível — 0.3

Base PR 136 incorporado em 6360f009d5512777ccceeea8e17b6f75d3b780a3, catálogo 47715361374 e Java 47715361376 aprovados. Política synthetic-coverage-0.1 sobre formas numeric-pilot-0.2, em scripts/domain_coverage.py e scripts/test_domain_coverage.py. Executar na raiz: `python -m unittest discover -s scripts -p 'test_domain_coverage.py' -v`. CI de catálogo executa os mesmos testes.

Seleção fixa A/B com identidade sintética por posição, exclusão de instância exposta e de posição sem avaliador; sem substituir método por resultado, reciclar item, misturar formas ou gerar novos parâmetros. Exposição aqui é uma entrada simulada, não detecção de consulta externa ou prova de novidade semântica. Observações finais (correta/parcial/incorreta) são fornecidas por fixtures, não calculadas de respostas. Assistência não prevista mantém evidência formativa fora da cobertura autônoma. Pendente, falha técnica, inconclusiva e experimental não são erros nem evidência acadêmica. Oito posições obrigatórias; transferência separada. Cobertura de posições e acerto integral do instrumento sintético são resultados distintos, sem nota, limiar de domínio ou gabarito. Comparação por posição e versão entre A/B, preservando ambos os relatórios imutáveis; só compara evidência final autônoma de ambos os lados, indica dificuldades recentes comparáveis, não afirma perda de conhecimento.

Onze testes cobrem os nove vetores anteriores, ausência de resposta, esgotamento, transferência opcional, duplicatas, identidade, política incompatível e vínculo dos slots ao documento. CI pendente. Sem avaliação real de texto, calibragem, geração de itens, persistência, aplicativo, LLM, acesso a referência ou alteração de banco; o simulador não é contrato consumidor e os resultados não habilitam gabaritos. Próximo: ampliar mapa de competências de Lógica e Java 8 e planejar lote 007 com lacunas comprovadas; aprofundar equivalência e critérios antes de encaminhamento ao aplicativo.
