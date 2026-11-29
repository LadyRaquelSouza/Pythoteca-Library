# Do bit à imagem — F. Aplicação integradora: laboratório de cores

**Estado:** unidade auditada editorialmente, complemento autoral, fora do manifesto distribuído.
**Bases:** unidades A, B, C, E e D. Não acrescenta pré-requisitos acadêmicos. Projeto opcional, realizável integralmente por escrito; implementação Swing opcional.
**Áreas:** Arquitetura, Lógica, Java, Sistemas Operacionais e TI.

## Problema condutor

Uma equipe precisa de uma aplicação que recebe três canais de cor, apresenta suas representações equivalentes e mantém uma prévia coerente. Ao final, deverá documentar uma cor aceita e estimar o custo de uma imagem que a utilize. A aplicação deve rejeitar entradas inadequadas sem apagar o último resultado válido.

Não vamos construir um editor de imagens, gerador de PDF ou banco de dados. O projeto conecta representações, decisões, estado e apresentação. Divida-o em quatro pequenas entregas, em sessões diferentes se necessário. Consulte a solução depois de tentar.

## 1. Especificação e contrato

A entrada consiste em três textos, na ordem R,G,B. Aceitar texto interpretável como inteiro decimal pelo procedimento da unidade D (trim e Integer.parseInt), seguido da validação inclusiva 0–255. Ausência de conteúdo, falha de conversão e valor fora do domínio recebem mensagens distintas. Não truncar frações, saturar valores ou modificar canais de uma tentativa rejeitada. Os testes usam caracteres ASCII em entradas numéricas.

A aplicação inicia com RGB (18,160,205), alfa 255, código #12A0CD e inteiro RGB24 1220813. A prévia é opaca e o texto informativo aparece separadamente, com contraste adequado. Aplicar aceita ou rejeita a tripla completa.

Após cada tentativa concluída, o estado aceito deve satisfazer:
- todos os canais inteiros entre 0 e 255;
- três grupos de oito bits e seis dígitos hexadecimais correspondentes;
- P = R×65536 + G×256 + B, recuperável pela divisão inteira;
- amostra e código textual coerentes com a mesma cor;
- rejeição pode alterar a mensagem de retorno, não a cor aceita nem suas representações; os campos candidatos continuam editáveis.

Não confundir última entrada digitada com última cor aceita. Alfa é estudado em análise complementar, não como quarto campo obrigatório. A aplicação não persiste automaticamente em disco.

## 2. Entrega 1 — ficha de representação

Utilize RGB (3,128,240), diferente da referência anterior. Prepare uma ficha contendo tripla decimal, três grupos binários de oito bits, código CSS de seis dígitos, inteiro RGB24 calculado pelos pesos, recuperação por dois quocientes e restos e contrato de ordem/largura. Justifique equivalência pelos valores, não pela aparência. Indique a tripla resultante se os mesmos bytes forem interpretados na ordem BGR.

## 3. Entrega 2 — comportamento e testes

Desenhe três campos de texto, botão Aplicar, região de prévia, rótulo informativo e mensagem. Identifique estado aceito e candidatos. Escreva fluxo em linguagem natural, pseudocódigo ou Portugol para a parte que recebe inteiros; descreva a conversão de texto separadamente se usar Portugol, sem pressupor API não ensinada.

Preencha a tabela sem reiniciar entre linhas.

| Caso | Entrada (texto R,G,B) | Aceitar/rejeitar e motivo | RGB e código aceitos depois |
|---|---|---|---|
| T0 | Inicialização | — | (18,160,205), #12A0CD |
| T1 | "3","128","240" | | |
| T2 | "3","256","240" | | |
| T3 | "azul","128","240" | | |
| T4 | "255","255","255" | | |
| T5 | " ","0","0" | | |
| T6 | "0","0","0" | | |
| T7 | "-1","0","0" | | |
| T8 | " 3 ","016","+5" | | |
| T9 | "3.0","16","5" | | |

Proponha ainda um teste que revele a omissão do limite inferior de G e outro que revele a omissão do limite superior de B. Explicite os resultados esperados. A tabela avalia sequência e classes de falha, não cobertura exaustiva.

## 4. Entrega 3 — implementação conceitual e alfa

Relacione o fluxo aos componentes e métodos da unidade D: JTextField.getText, conversão, verificações, new Color(r,g,b), setBackground, setOpaque e setText. Indique o método que concentra a atualização. Não construir Color para candidatos inválidos.

Para a cor da entrega 1, compare a construção opaca com alfa 128. Escreva os dois padrões ARGB32 em hexadecimal, suas interpretações sem sinal e como int Java. Indique como recuperar a cor preservando alfa a partir de getRGB(). Explique por que sinal negativo não define validade. Calcule pelo modelo simplificado de D a aparência da variante de alfa 128 sobre branco e preto, arredondando cada canal ao inteiro mais próximo.

A composição é exercício separado; não alterar a política de prévia opaca nem confundir setOpaque com alfa. Implementação opcional: adaptar o método de D ao JFrame já criado. Para os grupos binários, pode apresentar a ficha manual separadamente. Não exigir APIs novas ou alegar execução quando apenas simulou.

## 5. Entrega 4 — relatório da cor

Prepare relatório curto, de uma página ou texto estruturado, contendo:
- título, tripla e código da entrega 1;
- ficha de representação e resumo de dois testes de rejeição;
- amostra ilustrativa ou descrição textual, sem depender exclusivamente da aparência;
- comparação de imagem fictícia de 900 × 600 RGB24 com versão reamostrada de 450 × 300;
- bytes brutos e redução percentual;
- densidade efetiva das duas matrizes a 6 × 4 polegadas na página;
- efeito de aumentar zoom do documento e escala do sistema sem reamostrar;
- decisão sobre preservar original e produzir versão de distribuição.

Hipóteses: três bytes por pixel, sem compressão, preenchimento, metadados ou cabeçalhos. Não prometer tamanho real de PNG, JPEG, PDF ou DOCX. Se usar imagem fictícia em documento, manter original e conferir apresentação antes de exportar. Não exigir Word, Windows, impressão ou arquivo real.

A ficha documenta a cor de referência da entrega 1, não automaticamente o estado após T9. Se gerar relatório a partir da aplicação real, identificar qual estado foi registrado e quando. Não misturar resultados de estados diferentes como simultâneos.

## 6. Referência de solução

### Entrega 1
RGB (3,128,240) = 00000011 | 10000000 | 11110000 = #0380F0. P = 3×65536 + 128×256 + 240 = 229616. Dividir: 229616 = 256×896 + 240; 896 = 256×3 + 128. Recuperação (3,128,240). Os mesmos bytes em BGR resultam RGB (240,128,3).

### Entrega 2
Fluxo: ler textos; verificar ausência; converter e tratar falha; testar todos os limites; se inválido, informar e encerrar tentativa; se válido, criar cor candidata, calcular representações, atualizar estado e exibição a partir da mesma cor e informar sucesso. Inicialização ocorre uma vez.

| Caso | Resultado | RGB aceito | Código | P |
|---|---|---|---|---:|
| T0 | Inicialização | (18,160,205) | #12A0CD | 1220813 |
| T1 | Aceita | (3,128,240) | #0380F0 | 229616 |
| T2 | Rejeita: domínio | (3,128,240) | #0380F0 | 229616 |
| T3 | Rejeita: formato | (3,128,240) | #0380F0 | 229616 |
| T4 | Aceita | (255,255,255) | #FFFFFF | 16777215 |
| T5 | Rejeita: ausência | (255,255,255) | #FFFFFF | 16777215 |
| T6 | Aceita | (0,0,0) | #000000 | 0 |
| T7 | Rejeita: domínio | (0,0,0) | #000000 | 0 |
| T8 | Aceita | (3,16,5) | #031005 | 200709 |
| T9 | Rejeita: formato | (3,16,5) | #031005 | 200709 |

T8 usa decimal: 016 é 16 em Integer.parseInt(texto), não literal octal do código-fonte. Testes discriminantes possíveis: (30,-1,40) e (30,40,256); ambos rejeitados, preservando estado precedente.

### Entrega 3
O método atualizarPrevia da unidade D centraliza alterações de corAceita, fundo e código; ações inválidas não o chamam. Informação textual fica separada da amostra. Não exigir reprodução literal do método.

Opaca: 0xFF0380F0, 4278419696 sem sinal, -16547600 com sinal.
Alfa 128: 0x800380F0, 2147713264 sem sinal, -2147254032 com sinal.
Recuperação: new Color(valor,true); getRGB inclui alfa. O bit mais significativo ligado implica int negativo, não canal inválido. Composição simplificada sobre branco: (129,191,247); sobre preto: (2,64,120). Não são medidas de pintura Swing.

### Entrega 4
900×600 = 540000 pixels, 1620000 B (1,62 MB). 450×300 = 135000 pixels, 405000 B (0,405 MB). Redução de 75% nos dados brutos. Ambas as matrizes têm proporção 3:2. A 6×4 polegadas, a primeira tem 150 PPI e a segunda 75 PPI nos dois eixos. Zoom e escala não alteram necessariamente matriz ou dimensão da figura na página. Reamostrar se a densidade resultante satisfizer o objetivo; manter original, salvar cópia e conferir arquivo real. Não há limiar universal de qualidade.

## 7. Critérios de aceitação

Rubrica de autoavaliação, sem nota obrigatória. Para cada critério, marcar demonstrado, precisa revisar ou ainda não realizado.

| Critério | Evidência | Retomar |
|---|---|---|
| Equivalência e ordem | Campos corretos, largura preservada, BGR distinguido | A |
| Reversibilidade | P e dois quocientes/restos corretos | B |
| Validação e estado | Rejeição preserva cor; testes isolam limites | C |
| Interface e alfa | Objeto e componente distintos; ARGB com sinal e composição justificados | D |
| Imagem e documento | Bytes/PPI corretos; zoom, escala e reamostragem separados | E |
| Comunicação | Relatório distingue estado registrado, dados brutos e arquivo real; descrição textual | A,E,D |

Se faltar evidência, revisar somente o ponto necessário e repetir um teste relevante. Não exigir instalação, execução ou impressão. A solução é uma referência, não o único desenho aceitável. O projeto não bloqueia o percurso principal.

## 8. Síntese e transferência

O projeto conecta convenções, aritmética posicional, domínio, decisões, estado, objetos, pixels e documentos. O aprendizado central é preservar identidade e significado dos dados enquanto atravessam camadas de um sistema.

Da regra de negócio ao dado válido aprofundará restrições e testes; Quando os números não são exatos aprofundará limites e sinal; Do caractere ao arquivo aprofundará codificação; Interfaces que comunicam aprofundará apresentação e acessibilidade.

## Registro editorial

Reconsultados plano, objetivos e estrutura das cinco unidades anteriores. Projeto autoral com quatro entregas, nove tentativas mais inicialização, dois testes adicionais e rubrica de seis critérios. Contabilizar como um projeto distinto dos 33 exercícios avulsos anteriores. Conferência em JavaScript de aritmética e sequência de estado: a primeira verificação detectou e corrigiu erro de 64 unidades na interpretação com sinal do ARGB opaco antes da publicação. Não executados Java, Portugol, Word ou Swing; não reabertas apostilas. Sem IDs de runtime, sem alteração de catálogo ou banco transversal. Próximo passo: auditoria editorial integral das seis unidades.
