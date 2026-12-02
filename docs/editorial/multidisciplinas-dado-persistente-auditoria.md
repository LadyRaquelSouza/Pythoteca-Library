# Auditoria editorial — Do arquivo ao dado persistente

01/12/2026 (data local do projeto). PR 72 incorporado após catálogo 46789385932 e Java 46789386008 aprovados. Seis unidades na main em 98e1e7ef6ca918ffe9b137a3c892aea4b8a411fb. Parecer editorial; integração técnica pendente.

## Inventário e progressão

| Unidade | Capítulos | Atividades avulsas | Etapa |
|---|---:|---:|---:|
| A | 8 | 16 | 2 |
| B | 8 | 18 | 2 |
| C | 8 | 18 | 5 |
| D | 8 | 18 | 5 |
| E | 8 | 18 | 6 |
| F | 8 | 18 | 6 |

48 capítulos, 106 atividades e um projeto em quatro entregas. Conferência automatizada de contagens, sequência dos IDs, pistas, soluções e inventário Java nos seis arquivos publicados. Não equivale a certificação semântica de cada resposta ou medição pedagógica. A/B introduzem memória, caminhos e representação sem exigir Java; C valida o snapshot integral; D prepara e substitui condicionalmente; E distingue proteção e recuperação; F integra. Bases e etapas permanecem as do planejamento; apostilas originais não reabertas.

## Contrato e ajustes

P01 mantém ID 1–9999 único e imutável, descrição ASCII 1–40 com espaços internos simples, quantidade 0–999, até 20 itens. Cabeçalho P01, UTF-8 estrito, sem BOM, LF final, números canônicos, ordem crescente, 2048 bytes máximos. Exemplo de 31 bytes (4+13+14); máximo estrutural de 1004 bytes (4+20×50), logo o limite de leitura não é meta de preenchimento. Ausência, vazio válido e corrupção distintos; candidato integral antes de publicação. Temporário único no mesmo diretório, sem fallback destrutivo, atomicidade dependente do provedor e sem garantia física de durabilidade. Backup exclusivo e validado, referência confiável, restauração explícita com preservação anterior quando possível. Modelo sequencial, sem links ou interferência externa.

Ajustes em F: estado recém-criado mesmo vazio ainda não possui versão persistida quando P está ausente; falha antes do move preserva M/P/B de origem, mas versão adicional de preservação já concluída pode permanecer. Não confundir ausência de publicação com ausência de todo efeito colateral. Nenhuma alteração do formato ou das fontes Java. Repetições entre unidades são recuperações dirigidas (M/P/B, confirmação e limites), não novas exigências de outra trilha. Rubrica de 100 pontos permite entrega escrita integral, sem exigir execução.

## Evidência Java

[CI 46789386008](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46789386008), commit f8c2d7b41746879a4973a7807b8237cff71f22b7, OpenJDK 21.0.13.1, alvo 8 conforme validador. 66 documentos, 24 fontes completas, 17 fragmentos excluídos, 21/21 pontos de entrada aprovados.

| Programa | Resultado observado | SHA-256 do fonte |
|---|---|---|
| SnapshotP01 | 36 verificações aprovadas | d7898f301bd0e74a3d97cd10796fd1806c2a60a6bc0e4332f74dda3c5f8f066a |
| GravacaoP01 | Substituição atômica observada; 9 verificações aprovadas | 03882106ad30f5abdfd2bad8489e6b4d95e851430241a5d8ec393e775a2dc4ae |

45 verificações observadas nesses dois programas, não 45 casos independentes. O hash de SnapshotP01 coincide no teste C e na dependência D. E e F contêm respectivamente dez e 26 cenários previstos, sem implementação nova executada. Não reproduzidas nesta auditoria as 28812 comparações idealizadas registradas em A; não tratá-las como nova execução. Sem JVM 8 real, NetBeans, GUI, runtime interno, concorrência, permissões reais ou falha de energia. Revisão Java/Swing permanece obrigatória antes de concluir integração.

## Parecer

Trilha auditada editorialmente, sujeita ao CI e incorporação deste PR. Manifestos, runtime e banco transversal preservados. Acumulado: onze trilhas, 66 unidades, 526 capítulos, 655 atividades avulsas e onze projetos. Próxima prioridade proposta: Interfaces que comunicam, antes de Do projeto à entrega reproduzível e Biblioteca de empréstimos. Carteira e expansões preservadas.
