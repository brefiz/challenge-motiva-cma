# CMA | Planejamento da Sprint 2 — Grupo 9

## EP01 — Desenvolvimento do MVP do CMA
**Objetivo:** transformar a arquitetura conceitual em um protótipo funcional com Python, JSON, NumPy e Streamlit/Matplotlib, integrando dados simulados, diagnóstico, previsão, risco e apresentação gerencial.

**Aceite:** seis ativos processados; condições, tendência, risco, fila e dashboard consistentes; testes executados e documentação versionada.

| Feature | SP (soma das US) | Esforço |
|---|---:|---:|
| F01 — Fundação e engenharia de dados | 8 | 14h |
| F02 — Motor de diagnóstico | 10 | 16h |
| F03 — Análise preditiva | 8 | 14h |
| F04 — Priorização e recomendações | 8 | 14h |
| F05 — Dashboard gerencial | 13 | 20h |
| F06 — Qualidade e entrega | 8 | 13h |
| **Total** | **55** | **91h** |

**Escopo:** 1 épico, 6 features, 12 User Stories e 44 tasks.

Story points em Fibonacci por US; horas por task; totais são rollups, não novas estimativas. Estimativas iniciais, a refinar pelo grupo. A Sprint 2 acadêmica pode ser organizada em três semanas de execução (hipótese). Não inclui integração real com a Motiva, infraestrutura corporativa, mapa georreferenciado ou ML avançado.

## F01 — Fundação e engenharia de dados
**Resultado:** contrato de dados e camadas lógicas Bronze/Silver, com entrada simulada rastreável.

### US01.1 — Estruturar o cadastro de ativos (3 SP | 6h)
Como desenvolvedor, quero cadastrar e consultar os equipamentos por ID único para manter uma base padronizada.

**Aceite:** seis registros do JSON original carregados, atributos e categorias documentados; busca por ID e filtros por tipo/rodovia disponíveis; classificação e prioridade tratadas como saídas calculadas.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T01.1.1 | Estruturar repositório, módulos e dependências | 2 |
| T01.1.2 | Formalizar contrato de dados e funções de cadastro/consulta | 2 |
| T01.1.3 | Preparar os seis ativos simulados e testar busca/filtros | 2 |

### US01.2 — Ingerir, validar e persistir dados (5 SP | 8h)
Como analista de dados, quero importar e validar registros para impedir que dados inválidos gerem recomendações incorretas.

**Aceite:** Bronze preserva entrada; Silver normaliza IDs, datas, domínios e valores de 0–100; duplicatas sinalizadas; séries com datas explícitas e lacunas preservadas; entradas rejeitadas e motivos registrados.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T01.2.1 | Criar ingestão JSON e camada Bronze local | 2 |
| T01.2.2 | Implementar validação, padronização e deduplicação | 3 |
| T01.2.3 | Persistir Silver e históricos datados de ocorrências/manutenção | 2 |
| T01.2.4 | Testar dados inválidos e ausentes | 1 |

## F02 — Motor de diagnóstico
**Resultado:** classificação determinística explicável.

### US02.1 — Implementar regras de classificação (5 SP | 8h)
Como operador, quero identificar a condição de cada ativo para distinguir normalidade, atenção, criticidade e diagnóstico desatualizado.

**Aceite:** precedência da Sprint 1 respeitada: sem diagnóstico atualizado > crítico > atenção > normal; dados inválidos e comunicação superior a 24h não viram normal; falha grave anterior preservada; preventiva vencida gera atenção quando aplicável.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T02.1.1 | Parametrizar limites e categorias | 2 |
| T02.1.2 | Implementar regras de condição e precedência | 3 |
| T02.1.3 | Tratar comunicação, preventiva e preservação de alertas | 2 |
| T02.1.4 | Testar precedência e limites | 1 |

### US02.2 — Registrar evidências e integrar tendência (5 SP | 8h)
Como gestor, quero saber por que um ativo foi classificado de determinada forma para confiar na recomendação.

**Aceite:** cada resultado inclui ID, data de referência, regra, justificativa e evidências; tendência confiável ≤ −1 p.p./dia gera atenção quando nenhuma regra anterior se aplica; reprocessamento com os mesmos dados produz o mesmo resultado.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T02.2.1 | Definir interface e integrar resultado da regressão | 2 |
| T02.2.2 | Gerar justificativa, evidências e registro de execução | 3 |
| T02.2.3 | Persistir diagnóstico e tratar ausência de tendência | 2 |
| T02.2.4 | Testar rastreabilidade e repetibilidade | 1 |

## F03 — Análise preditiva
**Resultado:** tendência estatística e previsão de cruzamento de limiar, não probabilidade estatística de falha.

### US03.1 — Calcular tendência de disponibilidade (5 SP | 8h)
Como técnico, quero calcular a tendência da disponibilidade para reconhecer sinais de degradação antes de uma falha completa.

**Aceite:** regressão linear por ativo; saída a, b e R²; n ≥ 7 dias e R² ≥ 0,70 para tendência confiável; dados insuficientes/lacunas tratadas sem imputar zero; EQ004 reproduz inclinação aproximada −1,27 p.p./dia e R² 0,989.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T03.1.1 | Preparar séries temporais e datas válidas | 2 |
| T03.1.2 | Implementar regressão linear, inclinação e R² | 3 |
| T03.1.3 | Implementar critérios de confiança e limites | 2 |
| T03.1.4 | Testar contra exemplos de referência | 1 |

### US03.2 — Estimar dias até o limiar (3 SP | 6h)
Como planejador, quero estimar quando a disponibilidade poderá cruzar 80% para planejar inspeções antecipadas.

**Aceite:** só há previsão para tendência confiável e negativa; EQ004 ≈ 6,9 dias; ativo já abaixo do limiar retorna zero dias, quando elegível; sem evidência suficiente exibir indisponível.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T03.2.1 | Implementar cálculo de dias até o limiar de 80% | 2 |
| T03.2.2 | Gerar resultados de tendência/previsão e sinalizar limitações | 2 |
| T03.2.3 | Testar tendência estável, positiva, insuficiente e negativa | 2 |

## F04 — Priorização e recomendações
**Resultado:** fila explicável, baseada no risco heurístico e na criticidade.

### US04.1 — Calcular risco e prioridade (3 SP | 6h)
Como gestor de manutenção, quero combinar condição e criticidade para identificar a urgência relativa de cada intervenção.

**Aceite:** P e I conforme Sprint 1, R = P × I; alta R ≥15, média 8–14, baixa 5–7; normais fora da fila independentemente de R; EQ004 tem R=15, prioridade alta apesar de atenção.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T04.1.1 | Implementar escore P e impacto I | 2 |
| T04.1.2 | Implementar cálculo R, faixas e ações sugeridas | 2 |
| T04.1.3 | Testar limites e exceção de ativos normais | 2 |

### US04.2 — Gerar fila e registrar decisões (5 SP | 8h)
Como responsável pela manutenção, quero uma fila ordenada e justificada para decidir o atendimento dos ativos.

**Aceite:** risco decrescente, impacto decrescente, ocorrência aberta mais antiga; empate final por ID (proposta técnica); ordem EQ003, EQ004, EQ002, EQ005, EQ006; EQ001 excluído; exportar resultados Gold e registrar confirmação/revisão simples sem confundir recomendação com reparo concluído.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T04.2.1 | Implementar algoritmo de ordenação e desempates | 3 |
| T04.2.2 | Integrar diagnósticos, risco, prioridade e justificativas | 2 |
| T04.2.3 | Persistir fila Gold e registro local de decisão | 2 |
| T04.2.4 | Testar ordem e ativos excluídos | 1 |

## F05 — Dashboard gerencial
**Resultado:** visão executiva e operacional consumindo resultados do motor.

### US05.1 — Disponibilizar indicadores de monitoramento (5 SP | 8h)
Como gestor, quero visualizar os indicadores consolidados para avaliar a saúde operacional e a cobertura da base.

**Aceite:** sete indicadores da Sprint 1; no cenário fixo, 6 ativos, 83,33% cobertura, 95,11% disponibilidade média, duas recomendações altas e duas ocorrências abertas; histórico completo e MTTR sem base exibidos como n/d; totais coerentes com os filtros e período.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T05.1.1 | Definir agregações Gold e períodos | 2 |
| T05.1.2 | Implementar indicadores, inclusive cobertura e MTTR | 3 |
| T05.1.3 | Criar cartões e gráfico de distribuição no Streamlit | 2 |
| T05.1.4 | Validar valores e dados indisponíveis | 1 |

### US05.2 — Criar painel de investigação e manutenção (8 SP | 12h)
Como operador, quero filtrar ativos, consultar tendências, localização e justificativas para planejar intervenções.

**Aceite:** filtros por período, rodovia, tipo e condição; fila ordenada e detalhamento por ID; gráfico temporal com previsão quando válida; localização esquemática por km e sentido; cor, texto e ícone; indicação de data de referência e confirmação/revisão simples da recomendação.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T05.2.1 | Implementar filtros e navegação | 3 |
| T05.2.2 | Construir fila interativa e detalhamento/decisão | 3 |
| T05.2.3 | Criar gráfico de tendência e previsão | 3 |
| T05.2.4 | Criar visualização esquemática da rodovia | 2 |
| T05.2.5 | Revisar acessibilidade e estados sem dados | 1 |

## F06 — Qualidade e entrega
**Resultado:** MVP executável e reproduzível, com evidências de validação.

### US06.1 — Validar o fluxo ponta a ponta (5 SP | 8h)
Como equipe, queremos demonstrar que os módulos funcionam juntos para entregar uma solução confiável.

**Aceite:** seis cenários originais, dados inválidos, limites, desempates e alertas anteriores cobertos; execução do JSON ao dashboard consistente; testes automatizados e relatório de resultados.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T06.1.1 | Consolidar e automatizar testes unitários e de integração | 3 |
| T06.1.2 | Testar fluxo completo e confrontar indicadores | 3 |
| T06.1.3 | Corrigir defeitos e executar regressão final | 2 |

### US06.2 — Documentar e entregar o MVP (3 SP | 5h)
Como avaliador, quero reproduzir o protótipo e conhecer suas limitações para verificar a entrega da equipe.

**Aceite:** README com instalação, execução, arquitetura, regras e limitações; dependências versionadas; execução em ambiente limpo; evidências e demonstração disponíveis no repositório.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T06.2.1 | Atualizar README, arquitetura e instruções de execução | 2 |
| T06.2.2 | Preparar demonstração e evidências | 2 |
| T06.2.3 | Revisar repositório e criar release da Sprint 2 | 1 |

## Dependências e sequência
- US01.1 → US01.2.
- US01.2 → US02.1 e US03.1, em paralelo.
- US03.1 → US03.2; US02.1 + US03.1 → US02.2.
- US02.2 → US04.1 → US04.2.
- US01.2 permite construir a interface com dados simulados; US04.2 e US03.2 permitem concluir US05.1 e US05.2 com resultados reais do motor.
- Integração e testes contínuos; conclusão de US06.1 após US05.1/US05.2, seguida de US06.2.

## Capacidade proposta
Equipe de cinco pessoas, três semanas, 8h líquidas por integrante por semana (hipótese): 120h de capacidade. Base 91h + 18,2h de contingência (20%) = 109,2h; saldo 10,8h. Pontos não são convertidos em horas. Não há histórico de velocidade para afirmar prazo. Considerar capacidade individual e calendário acadêmico antes de assumir compromisso.

| Semana | Foco | Horas-base |
|---|---|---:|
| 1 | US01.1, US01.2, US02.1, US03.1 | 30 |
| 2 | US02.2, US03.2, US04.1, US04.2 | 28 |
| 3 | US05.1, US05.2, US06.1, US06.2 | 33 |

Os testes de cada US ocorrem durante a implementação. Em caso de atraso, antecipar estrutura do dashboard e preservar o fluxo mínimo de ponta a ponta; recursos visuais adicionais são negociáveis.

## Definition of Done e gestão
Código versionado, PR revisado, critérios de aceite satisfeitos, testes aprovados, documentação atualizada, dados simulados identificados e nenhuma informação ausente tratada como zero. Board: New → Active → Resolved → Closed; responsável por cada task; registrar Original Estimate, Remaining Work e Completed Work em horas; Story Points somente nas US. Usar Area Path CMA e Iteration Path Sprint 2 (ou subiterações se desejado); tags dados/diagnóstico/preditiva/risco/dashboard/QA. Acompanhar burndown de esforço, % US aceitas, capacidade restante, bloqueios e cobertura dos testes. Não contar pontos de histórias incompletas como concluídos.

## Fonte e premissas
Base: README consolidado da Sprint 1 (seções 4–12) e exemplos do Grupo 9. Limiares são hipóteses simuladas, não políticas Motiva. Estimativas, tarefas, precedência técnica de desempate por ID, mecanismo local de decisões e janela de três semanas são propostas de planejamento, não requisitos adicionais oficiais.
