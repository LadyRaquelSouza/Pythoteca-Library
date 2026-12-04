# Geradores de revisão — contrato experimental 0.1

04/12/2026. Base Library 14ebbc194b383d672fd14580c9abb5d85f82da95. LIB-INT-09/11. Especificação para protótipo editorial Python padrão, não schema distribuído, contrato Android aprovado ou autorização de execução de código de catálogo. Origem: revisao-continuada.md e revisao-auditoria-competencias.md. Prioridade: fluência por repetição deliberada de procedimento, sem repetir instâncias acertadas enquanto houver inéditas elegíveis.

## 1. Componentes reutilizáveis

- Família registrada: identidade, revisão semântica, competência, fontes, pré-requisitos, perfil de dificuldade, domínio finito de parâmetros, gerador de enunciado, regra de entrada e oráculo. Registro fechado de implementações confiáveis; dados externos nunca selecionam código arbitrário.
- Instância: família, revisão e parâmetros canônicos; identidade independente de ordem, semente, título e grafia de apresentação. Parâmetros que alteram tarefa ou correção integram identidade. Não usar apenas hash como garantia de ausência de colisão.
- Apresentação: enunciado e requisitos explícitos, sem gabarito em objeto público de questão pendente. Pista geral não reveladora opcional. Separar solução e dados de teste.
- Verificador: entrada limitada e validada, resultado tipado INVALIDA, INCORRETA ou CORRETA. Falha interna distinta, não erro do estudante. Não retorna resposta correta em resultado inválido/incorreto. Oráculo matemático não depende de LLM.
- Seleção: independente da correção; elegibilidade, filtros, histórico e variedade precedem sorteio. Sessão fixa instâncias e revisões na criação; retomada não sorteia novamente.
- Evidências: tentativa original, identidade/revisão, resultado, assistência e proveniência de avaliação. Persistência e UI pertencem ao aplicativo; protótipo não armazena dados pessoais.

## 2. Primeiro perfil: conversões de inteiros sem sinal

Fontes: aula107 (valor posicional), aula108 (binário/decimal, pesos, seleção, divisões, conferência, zeros e largura), aula109 (agrupamento hexadecimal e RGB complementar). Escopo: zero e inteiros não negativos; sem sinal, frações, complemento de dois, prefixos de linguagem ou notação científica. Octal e outras bases não entram neste protótipo. Hexadecimal é aprofundamento identificado, não requisito integral do curso.

Família candidata base-conversion, revisão 1. Seis direções ordenadas permitidas: 2→10, 10→2 prioritárias; 2→16,16→2,16→10,10→16 complementares. Base de origem diferente do destino. Faixas de valores experimentais: 4,8,12,16 bits, inclusive zero e 2^n−1. Faixa é filtro de seleção, não identidade: um valor encontrado em duas faixas não se torna questão nova. Perfis de dificuldade candidatos 4/8/12–16 bits; dificuldade real também depende de padrão e método, não inferir domínio pela faixa.

Parâmetros canônicos: (origem,destino,valor,largura_origem,largura_destino). Largura 0 significa escrita mínima no enunciado de origem e qualquer grafia equivalente válida na resposta de destino; largura positiva significa exatamente aquela quantidade de algarismos, inclusive zeros iniciais. Para o protótipo limitar larguras positivas a binário 4,8,12,16 ou hexadecimal 1,2,3,4; decimal somente largura 0. Rejeitar valor que não caiba na largura. Valor inteiro 0..65535. Não confundir largura em bits com número de dígitos hexadecimais. Identidade textual candidata g:base-conversion:1:ORIGEM:DESTINO:VALOR:LARGURA_ORIGEM:LARGURA_DESTINO, componentes decimais canônicos sem sinal/zeros supérfluos. Não usar como caminho. IDs não homologados.

Exemplos de instâncias distintas: 10→2 de 5 com escrita livre versus exatamente oito bits; 2→10 de 101 versus 00000101 (tarefas de leitura de largura distinta). Faixa, método de sorteio e posição na sessão não criam identidade. Não multiplicar cobertura de competências por número de instâncias. A mesma tarefa apresentada em maiúscula/minúscula não gera novo ID.

## 3. Entrada e verificação

Aceitar somente string com até 64 caracteres ASCII (limite experimental inclusive espaços); remover espaços ASCII de borda, não espaços internos; permitir 0–9/A–F/a–f conforme base destino. Sem sinais, separadores, prefixos 0b/0x, subscritos, Unicode confusável, expressão matemática ou ponto decimal. Vazio ou dígito incompatível: INVALIDA. Largura positiva divergente: INVALIDA (formato solicitado não cumprido), sem revelar valor. Grafia livre aceita zeros iniciais, caixa hex indiferente. Interpretar por acumulação posicional inteira com limite de 65535; valor válido lexicalmente acima do domínio é INCORRETA, não truncar. Não converter por float. CORRETA somente quando valor igual ao alvo e formato válido. Resultado público sem gabarito para qualquer estado não correto; consulta resolvida exige acerto confirmado da instância/revisão pertinente. Exibir explicação/método após acerto, sem dar por demonstrado método que não foi registrado. Treino direto avalia resultado; exercícios que exigem etapas são famílias distintas, estáticos ou futuros verificadores estruturados. LLM pode avaliar justificativa separadamente, não substituir cálculo.

Oráculo de referência: representação por divisões inteiras sucessivas (zero tratado explicitamente), leitura por soma/accumulação de pesos; verificador de teste independente usando int/string formatting da biblioteca padrão e vetores manuais. Não testar gerador somente contra si mesmo. Exemplos de oráculo editorial (não retorno de erro): 0 em todas as bases; 5 = 101₂ = 5₁₆; 41 = 101001₂ = 29₁₆; 255 = 11111111₂ = FF₁₆; 256 = 100000000₂ = 100₁₆; 65535 = 16 bits 1 = FFFF₁₆.

## 4. Seleção, repetição e esgotamento

Primeiro protótipo: domínio enumerável por perfil, sem materializar todas as combinações globais. Perfil fixa direções, faixa e larguras permitidas. Enumerar somente instâncias válidas, deduplicar identidade em filtros sobrepostos. Seleção pseudoaleatória local com semente explícita para testes, sem pretensão criptográfica ou estabilidade entre versões de Python; identidade não depende da semente. Priorizar direção pouco representada e padrões (zero, potências/vizinhos, zeros internos, alternância, demais), sem tornar categorias sobrepostas novas instâncias. Prioridade e ponderação exatas serão experimentadas depois; primeiro garantir invariantes.

Receber conjuntos de IDs acertados, apresentados e errados como evidências distintas. Revisão habitual exclui acertados; prefere inéditos não apresentados e não respondidos; retomada de erro explicitamente solicitada permite selecionar erros ainda não acertados sem revelar gabarito. Não repetir ID na sessão. Se elegíveis inéditos insuficientes, retornar menos e estado de esgotamento, oferecer ampliação voluntária ou nova rodada explícita; não repetir silenciosamente. Nova rodada não apaga histórico de acertos, nem altera revisão. Consulta de resolvidas separada de nova tentativa. Não inferir domínio automaticamente. Declaração voluntária de domínio é política do consumidor, reversível. Sem armazenamento ou alteração do banco no protótipo.

## 5. Testes e aceite experimental

- Validação estrita de parâmetros (inclusive bool não é inteiro aceito), bases, faixa, largura e identidade canônica; rejeitar família/revisão desconhecida.
- Todos os 256 valores de oito bits nas seis direções com escrita livre: 1536 instâncias; confrontar representação e interpretação com oráculo independente, aceitar resposta correta e rejeitar valor distinto. Casos de largura fixa, zero, potências e vizinhos, máximo 16 bits, 256 em oito bits impossível.
- Entradas inválidas, hex minúsculo, zeros iniciais, whitespace, Unicode, prefixos, sinais, largura, limites e valores fora de faixa. Verificar ausência de gabarito nos objetos públicos e retornos de erro.
- Identidade invariável ao trocar semente/faixa, distinta por direção/largura/valor; sem colisões no corpus testado. Seleção reproduzível na mesma versão, sem duplicatas, exclusão de acertados, recuperação de erros, esgotamento explícito, filtros sobrepostos.
- Falha interna não altera evidência nem libera solução. Prototipagem somente local/editorial, sem runtime Android, sem contrato distribuído, sem execução de conteúdo vindo do catálogo.
- Registrar contagens reais, versões, limites e divergências; CI catálogo e Java preservados. Antes de homologação no aplicativo, acordar serialização declarativa, limites, identidade/versionamento, armazenamento, política de acesso à solução e vetores interoperáveis. Testes não comprovam eficácia pedagógica.

## 6. Expansão

Novas famílias poderão reutilizar interfaces de domínio/identidade, apresentação, validação, oráculo e seleção: porcentagem com racional exato e arredondamento explícito, capacidade e unidades, RGB, tabelas-verdade e rastros formalizáveis, conforme conteúdo efetivamente estudado. Não generalizar a aritmética inteira a toda avaliação. Não misturar questões discursivas com resultado determinístico: autoavaliação provisória preservada e LLMs como prioridade desejada do primeiro lançamento; acesso ao gabarito discursivo ainda requer resolução. Lote 006 estático continua planejado, assim como rubricas e mapa granular. G1 Multi permanece aberto.

Próximo incremento: implementar protótipo e testes Python, documentar comandos e integrar validação editorial após revisão de allowlist. Nenhuma escolha aqui é contrato permanente do aplicativo. Não alterar banco v1, manifesto, conteúdo curricular ou outros repositórios.
