# Auditoria editorial — Do modelo aos objetos

01/12/2026. CI da unidade F aprovada (46721084817), seis unidades incorporadas à main. Parecer editorial; integração técnica pendente.

## Inventário

| Unidade | Capítulos | Atividades avulsas | Etapa |
|---|---:|---:|---:|
| A | 8 | 15 | 4 |
| B | 8 | 16 | 5 |
| C | 8 | 16 | 4 |
| D | 8 | 16 | 5 |
| E | 8 | 17 | 6 |
| F | 8 | 0 | 6 |

48 capítulos, 80 atividades com pistas e soluções, um projeto de quatro entregas. 102 verificações estruturais em JavaScript: 12 contagens, 80 verificações agrupadas de pista/solução por atividade, dez IDs de aulas-base no manifesto de 45 módulos. Não equivale a revisão semântica integral de todas as respostas.

## Coerência e limites

A introduz entidade/classe/instância e domínio; B distingue identidade de negócio e referência e introduz coleção; C interpreta as duas convenções de cardinalidade, sem exigir B; D representa funções no vínculo; E distingue integridade, existência, identificação e especialização; F integra três representações. M01 mantém vínculos atuais, IDs positivos únicos por categoria, capacidade 1–3, par único, máximo um coordenador, extremos cadastrados, exclusão restrita. Consulta deriva de uma coleção única de vínculos; cópias estruturais e objetos imutáveis preservam encapsulamento. Sem persistência ou histórico. O esquema relacional explicita restrições que PK/FK sozinhas não garantem, não constitui DDL testado. Os diagramas seguem legenda explícita; o contraexemplo de C é propositalmente invertido, não modelo de referência. A redação desse contraexemplo foi ajustada para sinalizá-lo antes do desenho.

## Execução Java verificável

Correção do registro: as afirmações anteriores de compilação local, versão do JDK e comparação de transcrições não possuem evidência de execução recuperável suficiente e são retiradas como comprovação. A evidência primária é agora [GitHub Actions 46724744024](https://github.com/LadyRaquelSouza/Pythoteca-Library/actions/runs/46724744024), commit fae4afdb47b05db37acc8f91c18f0d52dddcea22, OpenJDK 21.0.13.1. Os quatro fontes completos foram extraídos diretamente dos documentos, compilados com --release 8 e major version 52 verificada.

| Programa | Saída observada | Verificações |
|---|---|---:|
| DemonstracaoM01 | Exemplo concluido | 8 chamadas previstas, execução normal |
| IdentidadeM01 | 19 verificacoes aprovadas | 19 |
| TesteOficina | 5789 verificacoes aprovadas | 5789 |

Total 5816 verificações incluindo as oito chamadas de A, contadas estaticamente. F abrange 43 configurações admissíveis, 258 tentativas de associação, 129 sequências de retirada/exclusão e sequência adicional. Contagens incluem preparação e condições agrupadas, não casos independentes. C/D são fragmentos não compilados isoladamente. Sem JVM 8 real, NetBeans, SQL/SGBD, concorrência ou interface gráfica. Não repetidas todas as verificações JavaScript de produção. Apostilas originais não reabertas. [Relatório transversal](multidisciplinas-validacao-java.md) registra escopo e limites. A execução no CI não comprova execuções locais anteriores.

## Parecer

Trilha concluída editorialmente, sujeita ao CI da consolidação. Manifestos, runtime, banco transversal e práticas acadêmicas preservados. Acumulado: dez trilhas, 60 unidades, 478 capítulos, 549 atividades avulsas e dez projetos. Próxima prioridade: Do arquivo ao dado persistente.
