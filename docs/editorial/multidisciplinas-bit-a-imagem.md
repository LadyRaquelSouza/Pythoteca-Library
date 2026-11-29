# Do bit à imagem — plano da primeira trilha de Multidisciplinas

Estado: seis unidades produzidas e aprovadas editorialmente; integração técnica pendente. Objetivos e capítulos de 107,108,109,204,310,503,403 consultados. As bases adicionais foram conferidas durante a produção. Conteúdo novo é complemento autoral, não afirmação sobre apostilas ou aula presencial.

## Problema condutor

Como uma cor escolhida por uma pessoa torna-se valores numéricos, uma representação compacta, um estado visual de componente e parte de uma imagem ou documento? A trilha acompanha a mesma cor de referência (RGB 18, 160, 205) e introduz contraexemplos para testar o entendimento. Hexadecimal #12A0CD; bytes 00010010, 10100000, 11001101; inteiro RRGGBB = 18×65536 + 160×256 + 205 = 1.220.813. A aritmética será explicada antes de exigir sua aplicação. Não confundir empacotamento com compressão.

| Unidade de trabalho | Aulas-base | Depende de | Conhecimento novo e aplicação |
|---|---|---|---|
| A. Uma cor, várias representações | 107,108,109 | Nenhuma | Traduzir tripla, bytes e hexadecimal; interpretar ordem dos canais; explicar equivalência de representações sem confundir aparência física. |
| B. Três campos em um número | 107,108,109,203 | A | Empacotar por pesos 256², 256 e 1; recuperar por quociente e resto; demonstrar colisão de soma simples e distinção de representação RGB24. |
| C. Da regra ao valor aceito | 202,204,109 | A | Contrato de entrada RGB; validar antes de empacotar ou exibir; testar extremos, entradas inválidas e invariantes. |
| D. Da cor ao componente | 109,304,305,307,310 | B,C | Relacionar tripla e Color; RGB24 versus ARGB32 conceitualmente; distinguir inteiro empacotado, transparência e estado de foreground/background/text. Não exigir operações bit a bit. |
| E. Pixels, tela e documento | 109,403,501,503 | A | Comparar dados de cor, dimensão de exibição, resolução, escala, recorte e tamanho codificado; calcular estimativa com hipóteses explícitas. |
| F. Aplicação integradora | Todas as bases anteriores | B,C,D,E | Especificar prévia de cor com entrada, validação, representação, estado visual e relatório ilustrado; teste manual com dados fictícios, sem depender de execução. |

As letras identificam ordem editorial de trabalho, não IDs do aplicativo. Unidade A pode ser estudada após 109 (etapa 4); B após A e 203; C após A,202 e 204; E após A,403,501,503; D após 304,305,307,310 e B/C; F após todas. Ordem recomendada A→B→C→E→D→F permite aproveitar E antes de Java visual avançado; não exigir D para E. A trilha completa fica disponível após etapa 7. 202, 203, 304, 305, 307 e 501 integram as bases globais da trilha. 502 e 504 são referências complementares de E, não pré-requisitos. B é recomendada para C; a fórmula de empacotamento é retomada em C para preservar sua autonomia.

## Critérios do projeto final

Para uma tripla válida, apresentar representação decimal, binária e hexadecimal, inteiro empacotado com conferência inversa, estado esperado de cor e estimativa de dados de uma imagem fictícia. Para entrada inválida, justificar rejeição sem mudar estado válido anterior. Diferenciar arquivo, imagem, componente e documento. Entrega pode ser escrita; código Swing opcional quando executável. Não avaliar gerenciamento de cores, compressão real, operações bit a bit ou APIs não ensinadas. O projeto deve ser curto e dividido em partes, não pré-requisito obrigatório do curso principal.

## Histórico da produção

Escrever unidade A completa, com recuperação breve e conteúdo de conexão efetivamente novo, exemplos e atividades; conferir os capítulos relevantes de 107–109. A unidade A foi produzida em [multidisciplinas-bit-a-imagem-A.md](multidisciplinas-bit-a-imagem-A.md). A unidade B foi produzida em [multidisciplinas-bit-a-imagem-B.md](multidisciplinas-bit-a-imagem-B.md). A unidade C foi produzida em [multidisciplinas-bit-a-imagem-C.md](multidisciplinas-bit-a-imagem-C.md). A unidade E foi produzida em [multidisciplinas-bit-a-imagem-E.md](multidisciplinas-bit-a-imagem-E.md). A unidade D foi produzida em [multidisciplinas-bit-a-imagem-D.md](multidisciplinas-bit-a-imagem-D.md). A unidade F foi produzida em [multidisciplinas-bit-a-imagem-F.md](multidisciplinas-bit-a-imagem-F.md). Produção inicial concluída: 46 capítulos numerados, 33 exercícios avulsos e um projeto em quatro entregas. CI da unidade D aprovada (46193983123). Auditoria integral concluída em [multidisciplinas-bit-a-imagem-auditoria.md](multidisciplinas-bit-a-imagem-auditoria.md). CI da unidade F aprovada (46194379524). CI da unidade E aprovada (46191325551). Cálculos ARGB e composição simplificada conferidos; Java/Swing não executado. CI da unidade C aprovada (46190345274). Cálculos de tamanho bruto e densidade conferidos, sem teste de Word ou Windows. CI da unidade B aprovada (46190117348). Modelo lógico da unidade C conferido para 17.173.512 triplas inteiras de -1 a 256 por canal, mais rastreamento de estado; não execução em Portugol. CI da unidade A aprovada (46189835852). Conferência exaustiva do modelo de empacotamento/recuperação para todos os 16.777.216 inteiros RGB24 em JavaScript; não teste de Portugol Studio.


Próxima trilha recomendada: Da regra de negócio ao dado válido. Não integrar ao runtime antes de alinhar o contrato.
