# CMA — Centro Inteligente de Monitoramento de Ativos Rodoviários

**FIAP × Motiva | Challenge 2026.2 | Sprint 1 | Grupo 9**  
Ciência da Computação — turma 1CCOS | 02 de dezembro de 2026

## 1. Equipe

| Integrante | RM |
|---|---|
| Reinaldo Dias Esteves Macieira Júnior | A preencher |
| Gabriel Eduardo Alvite Mendes | 576675 |
| Beatriz Lopes de Lima | 575983 |
| Abner Miranda Romao | A preencher |
| Bianca Pavan Andre | A preencher |

## 2. Problema e contexto da Motiva

A operação rodoviária depende de equipamentos tecnológicos que apoiam a fiscalização operacional, o monitoramento do tráfego, a comunicação com usuários, a identificação de ocorrências e o acompanhamento de condições ambientais. Câmeras, painéis, sensores e dispositivos de emergência produzem registros de funcionamento, alarmes, medições e históricos de manutenção. Quando essas informações estão distribuídas em diferentes sistemas e planilhas, torna-se difícil reconhecer degradações, consolidar a situação dos ativos e decidir quais intervenções devem ser realizadas primeiro.

O desafio propõe um **Centro Inteligente de Monitoramento de Ativos Rodoviários (CMA)** para centralizar dados, detectar anomalias, avaliar a condição dos equipamentos e recomendar prioridades de manutenção com base no risco e na criticidade operacional. O CMA será uma ferramenta de apoio à decisão dos gestores e técnicos, não um substituto do centro de controle operacional ou da avaliação humana.

A Sprint 1 é dedicada à pesquisa e ao desenho conceitual. Os dados, limiares, ativos e trechos apresentados são simulados; não representam dados internos ou políticas oficiais da Motiva. Na Sprint 2 será desenvolvido um protótipo computacional.

## 3. Frente 1 — Equipamentos e manutenção

### 3.1 Principais ativos, falhas, dados e impacto

| Equipamento e função | Falhas possíveis | Dados úteis | Impacto operacional |
|---|---|---|---|
| CFTV — monitoramento visual de ocorrências e tráfego | Perda de conexão, vídeo congelado, escuro ou desfocado, falha de movimentação ou energia | Conexão, disponibilidade, integridade do vídeo, alarmes, alimentação | Menor visibilidade do trecho e dificuldade de confirmar ocorrências |
| PMV — exibição de mensagens aos motoristas | Falha de comunicação, LEDs, controlador, alimentação ou atualização de mensagens | Status, comando e mensagem exibida, módulos de LED, energia, alarmes | Alertas indisponíveis, incorretos ou desatualizados |
| SAT — sensoriamento/análise de tráfego | Sensor descalibrado, leitura inconsistente, perda de comunicação | Contagem, velocidade, classificação, densidade, status de transmissão | Dados incorretos ou ausentes para acompanhamento e planejamento |
| SCA — sensoriamento meteorológico | Sensores defeituosos, leituras incoerentes, falta de energia ou comunicação | Temperatura, chuva, umidade, visibilidade, vento quando disponível | Menor capacidade de avaliar condições ambientais e apoiar alertas |
| Callbox — comunicação de emergência | Botão, terminal, áudio, alimentação ou comunicação indisponível | Testes de chamada, conexão, energia, alarmes e histórico | Dificuldade de solicitar auxílio à operação |
| Radar de velocidade — exemplo adicional do cadastro | Sensor, calibração, alimentação ou transmissão com falha | Leituras, status, eventos e disponibilidade | Redução da confiabilidade dos registros de velocidade |

Os ativos são complementares: o SAT e o CFTV ajudam a compreender uma ocorrência; o PMV divulga orientações; o SCA subsidia decisões em condições climáticas adversas; e o Callbox facilita solicitações de auxílio. O impacto de uma falha depende da função, do trecho, da redundância disponível e da criticidade operacional. Os dados específicos dependem da telemetria que cada equipamento efetivamente oferece.

Além dos dados da tabela, o CMA deve registrar identificação, tipo, localização, status, tempo de funcionamento, disponibilidade, duração das interrupções, alarmes com data e hora, histórico de inspeções, reparos, substituições e criticidade. Uma falha isolada pode ter significado distinto de interrupções recorrentes, mesmo que o equipamento ainda esteja operacional.

### 3.2 Manutenção corretiva, preventiva e preditiva

| Abordagem | Quando e como | Exemplo rodoviário | Objetivo |
|---|---|---|---|
| Corretiva | Após a identificação de uma falha | Reparar câmera que deixou de transmitir | Restabelecer a função; pode haver indisponibilidade não planejada |
| Preventiva | Intervalos definidos por tempo, uso ou orientação técnica | Inspecionar e limpar componentes e conexões periodicamente | Reduzir a probabilidade de falha e controlar desgaste |
| Preditiva | Com base em medições e tendências da condição do ativo | Investigar aumento de quedas de conexão antes da interrupção total | Antecipar intervenções com evidências de degradação |

As três abordagens são complementares. O monitoramento contínuo permite acompanhar disponibilidade, detectar anomalias, analisar recorrência, planejar inspeções, priorizar por risco e registrar a justificativa das decisões.

### 3.3 Aprofundamento escolhido — Opção A: análise de três equipamentos

**CFTV — câmeras de monitoramento.** As imagens apoiam a identificação e confirmação de acidentes, congestionamentos, veículos parados e demais ocorrências. Podem ocorrer perda de conexão, interrupção do vídeo, imagem escura ou congelada, problemas de movimentação, falha elétrica, danos físicos ou sujeira na lente.

| Dado | Uso no CMA |
|---|---|
| Conexão e disponibilidade | Identificar ausência de comunicação e duração de interrupções |
| Integridade e qualidade do vídeo | Identificar congelamento ou degradação, quando tecnicamente possível |
| Energia e componentes | Investigar alimentação e hardware quando houver telemetria |
| Alarmes, inspeções e manutenção | Relacionar recorrência com intervenções anteriores |

A indisponibilidade reduz a visibilidade dos operadores, pode dificultar a confirmação de ocorrências e atrasar a avaliação e o acionamento de recursos. Quedas recorrentes podem justificar investigação antes de uma interrupção completa.

**PMV — painéis de mensagens variáveis.** Exibem avisos de incidentes, obras, interdições, condições do trajeto e recomendações de segurança. Os problemas incluem falhas de comunicação, módulos LED, controlador eletrônico, energia e mensagens divergentes do comando.

| Dado | Uso no CMA |
|---|---|
| Status operacional e comunicação | Verificar funcionamento e conexão com o centro de controle |
| Comando e mensagem efetivamente exibida | Comparar conteúdo, se o equipamento fornecer confirmação |
| Integridade dos módulos LED e alimentação | Identificar segmentos defeituosos e falhas elétricas |
| Alarmes e histórico de manutenção | Reconhecer reincidências e intervenções |

Um painel indisponível ou com mensagem incorreta compromete a comunicação operacional e pode confundir motoristas. A análise de módulos com defeitos recorrentes pode orientar inspeções.

**SCA — estações de sensoriamento meteorológico.** Coletam variáveis ambientais relevantes para a segurança e a circulação. Podem apresentar sensores descalibrados, dados ausentes ou incoerentes, perda de transmissão, falha elétrica e degradação física pela exposição ao ambiente.

| Dado | Uso no CMA |
|---|---|
| Temperatura e umidade | Verificar ausência ou inconsistência de medições |
| Precipitação e visibilidade | Acompanhar chuva, neblina e condições de circulação |
| Velocidade e direção do vento | Monitorar a variável quando houver sensor específico |
| Status, alarmes e manutenção | Verificar comunicação, calibrações e reincidências |

A indisponibilidade ou baixa confiabilidade reduz as informações ambientais para a operação. Valores inesperados devem ser investigados, e não classificados automaticamente como falhas do equipamento, pois podem refletir fenômenos reais.

Os três tipos exigem dados específicos: vídeo e conexão no CFTV, integridade da mensagem no PMV e consistência de medições no SCA. A análise histórica e o monitoramento podem apoiar a manutenção preditiva, mas dependem da qualidade dos dados, dos limites do fabricante e da avaliação técnica.

## 4. Frente 2 — Organização e análise dos dados

### 4.1 Informações e estruturas de dados

A opção de aprofundamento selecionada é a **A — propor uma estrutura de dados com exemplos de equipamentos**. O cadastro utiliza um dicionário Python indexado pelo identificador único do ativo; cada valor é um registro com atributos cadastrais, estado atual, ocorrências abertas e histórico de disponibilidade. A localização é um dicionário aninhado e as ocorrências e medições históricas são listas. O JSON permite persistência e intercâmbio do protótipo.

O contrato inicial integra os campos utilizados pela Frente 3. Em uma evolução para banco de dados, recomenda-se separar cadastro, telemetria, ocorrências e intervenções, relacionando-os pelo ID do equipamento. Isso evita sobrescrever históricos e permite calcular indicadores por período.

### 4.2 Busca, ordenação e algoritmos

A busca direta por ID em dicionário (`equipamentos.get(id)`) tem custo médio O(1). A busca por tipo, condição, rodovia ou criticidade pode ser realizada por filtragem linear, com custo O(n). Uma busca binária só se aplica a uma lista ordenada pela mesma chave. A fila de manutenção será formada pelos ativos com intervenção recomendada e ordenada com `sorted()` por risco decrescente, impacto decrescente e ocorrência aberta mais antiga, com custo O(n log n) no pior caso.

Condicionais (`if`, `elif`, `else`) implementam as regras de diagnóstico; laços `for` percorrem equipamentos e ocorrências; funções isolam validação, cálculo de tendência, risco, prioridade e indicadores. A agregação das informações permite transformar registros técnicos em indicadores gerenciais. O código de verificação fornecido usa NumPy para a regressão.

```python
# Exemplo de busca e processamento (esboço da Sprint 2)
ativo = equipamentos.get("EQ001")
for id_ativo, registro in equipamentos.items():
    resultado = diagnosticar_e_priorizar(registro)
    # Persistir o resultado e os motivos da decisão.
```

### 4.3 Exemplo de registro — Opção A

O arquivo [exemplos_formato_frente2.json](exemplos_formato_frente2.json) contém seis ativos simulados. Exemplo do radar de velocidade, no formato do arquivo:

```json
{
  "EQ002": {
    "tipo": "Radar de velocidade",
    "localizacao": {"rodovia": "BR-000", "km": 32, "sentido": "Sul"},
    "criticidade": "alta",
    "status_operacional": "degradado",
    "classificacao": "atencao",
    "ultima_comunicacao": "2026-11-30T10:00:00-03:00",
    "ocorrencias_abertas": [
      {"id": "OC001", "inicio": "2026-11-30T08:00:00-03:00", "severidade": "media"}
    ],
    "proxima_manutencao": "2026-12-15",
    "prioridade_manutencao": "media",
    "disponibilidade_diaria_pct": [99.0, 98.7, 98.9, 98.3, 98.0, 97.6, 97.8, 97.2, 96.9, 96.5]
  }
}
```

A classificação e a prioridade são resultados calculados pela Frente 3, não atributos fixos do equipamento. A série diária complementa o modelo original para permitir regressão linear. O cadastro contempla CFTV, PMV, radar, SAT, SCA e Callbox. Não se adota índice de saúde de 0 a 100 nesta Sprint: condição, risco e prioridade são tratados separadamente.

## 5. Frente 3 — Desenho conceitual do CMA

A arquitetura proposta integra aquisição, armazenamento, processamento, diagnóstico, priorização e apresentação de informações. As opções de aprofundamento contempladas são A (regras de diagnóstico e priorização), B (regressão linear) e C (diagrama de arquitetura).

| Questão | Solução proposta |
|---|---|
| Como receber dados? | APIs e telemetria, arquivos CSV, históricos e planilhas de manutenção |
| Onde armazenar? | Camadas Bronze, Silver e Gold, com persistência do histórico |
| Como processar? | Validação, deduplicação, normalização, agregações e cálculo de tendências |
| Como identificar problemas? | Regras determinísticas e análise da disponibilidade histórica |
| Como priorizar? | Escore de risco R = P × I, com justificativa e critérios de desempate |
| Como apresentar? | Dashboard gerencial com indicadores, fila, localização e evidências |

## 6. Definição dos dados e indicadores

### 6.1 Dicionário de dados

| Campo | Tipo / domínio | Finalidade |
|---|---|---|
| Chave do registro (ex.: EQ001) | String única | Identificação e busca do equipamento |
| `tipo` | String | Categoria tecnológica |
| `localizacao` | Objeto: rodovia, km, sentido | Localização do ativo |
| `criticidade` | baixa, media, alta, muito alta | Impacto operacional |
| `status_operacional` | operacional, degradado, indisponivel, desconhecido | Estado informado pela fonte |
| `ultima_comunicacao` | Data e hora ISO 8601 com fuso | Atualidade da comunicação |
| `ocorrencias_abertas` | Lista de objetos: id, inicio, severidade | Eventos ativos, com severidade baixa, media ou alta |
| `proxima_manutencao` | Data ISO 8601 | Controle da preventiva |
| `disponibilidade_diaria_pct` | Lista numérica 0–100 ou null | Série histórica; nulo significa ausência de informação |
| `classificacao` | normal, atencao, critico, sem diagnostico atualizado | Diagnóstico calculado |
| `prioridade_manutencao` | alta, media, baixa, sem intervenção imediata | Prioridade calculada |

Os valores do JSON usam as categorias acima; na interface, serão exibidos com acentuação adequada. O modelo futuro deve incluir históricos de telemetria e ocorrências com data, hora, unidade, qualidade, início e fim; manutenções com identificação, tipo, responsável, início, conclusão, descrição e peças substituídas. Séries temporais devem ter datas explícitas e identificar lacunas. Dados inválidos ou ausentes não podem ser substituídos por zero.

### 6.2 Indicadores gerenciais

| Indicador | Definição / cálculo | Exemplo simulado |
|---|---|---|
| Total de ativos | Contagem dos IDs cadastrados | 6 |
| Ativos por classificação | 100 × quantidade da classe / total | Normal 16,7%; atenção 50%; crítico 16,7%; sem diagnóstico 16,7% |
| Disponibilidade operacional | Por ativo: 100 × tempo disponível / tempo observado válido. No exemplo: média das séries diárias válidas | 95,11% (5 ativos, 10 dias) |
| Ocorrências de falha no período | Contagem de eventos distintos no intervalo | 2 abertas; histórico completo ainda indisponível |
| Manutenções prioritárias pendentes | Ativos com prioridade alta e intervenção não concluída | 2 recomendações altas |
| MTTR — tempo médio de reparo | Soma da duração dos reparos concluídos / número de reparos concluídos | n/d, sem reparos concluídos registrados |
| Cobertura de monitoramento | 100 × ativos com dados válidos e atualizados / ativos cadastrados | 83,33% (5 de 6) |

Os resultados referem-se ao cenário simulado de 30/11/2026 às 12h (UTC−03:00). A média de disponibilidade é calculada com os dados disponíveis, não imputando zeros para EQ005. Em produção, diferentes períodos de observação exigem ponderação pelo tempo válido. Indicadores sem base suficiente serão apresentados como indisponíveis, acompanhados da cobertura e período de referência.


## 7. Diagrama da arquitetura do CMA

![Arquitetura proposta do CMA](img/01_arquitetura_cma.png)

O fluxo tem seis etapas:

1. **Fontes:** CFTV, PMV, SAT, SCA e Callbox (o modelo da Frente 2 também aceita outros tipos, como o radar de velocidade).
2. **Aquisição:** recebe a telemetria por API, lê arquivos CSV e históricos e importa as planilhas de manutenção.
3. **Engenharia de dados**, em três camadas (arquitetura *medallion*):
   - **Bronze:** guarda o dado exatamente como chegou, sem alterar.
   - **Silver:** valida e padroniza. É aqui que entra o **cadastro da Frente 2** (dicionário indexado pelo ID do equipamento), com datas, unidades e categorias padronizadas. **Informação ausente nunca é trocada por zero.**
   - **Gold:** guarda os indicadores prontos (disponibilidade, ocorrências, tendência por ativo).
4. **Diagnóstico e previsão:** o *motor determinístico* valida os dados e aplica as regras; a *análise preditiva* calcula a tendência da disponibilidade.
5. **Priorização:** combina classificação, probabilidade de falha e criticidade e monta a fila de manutenção.
6. **Apresentação:** o dashboard do CMA.

Há uma **retroalimentação**: as manutenções executadas e as novas ocorrências voltam ao histórico.

**Por que essa arquitetura?**
- As camadas dão **rastreabilidade**: sempre é possível voltar ao dado original.
- **Regras explícitas** em vez de um modelo "caixa-preta": o gestor precisa entender por que cada recomendação foi gerada.
- A análise estatística inicial se limita à **regressão linear simples**, cuja adequação será avaliada com os dados da Sprint 2.

**Correspondência com a ISO 13374-2** (processamento de dados para monitoramento de condição):

| Bloco ISO 13374 | Função | No CMA |
|---|---|---|
| DA | Aquisição de dados | Etapa 2 |
| DM | Tratamento dos dados | Camada Silver |
| SD | Detecção de estado | Regras de diagnóstico |
| HA | Avaliação da saúde | Classificação de diagnóstico |
| PA | Prognóstico | Regressão linear |
| AG | Geração de recomendações | Priorização e dashboard |

## 8. Regras de diagnóstico e classificação

![Fluxo de decisão](img/02_fluxo_decisao.png)

As regras usam **os campos do contrato integrado das Frentes 2 e 3** e são avaliadas **nesta ordem** (a primeira que for verdadeira vale):

| Ordem | Classificação | Regra |
|---|---|---|
| 1 | **Sem diagnóstico atualizado** | sem comunicação há mais de 24 h **ou** status operacional "desconhecido". Não pode ser tratado como normal (a Frente 2 pede isso). |
| 2 | **Crítico** | status "indisponível" **ou** falha confirmada de severidade alta aberta |
| 3 | **Atenção** | status "degradado" **ou** ocorrência aberta (severidade baixa ou média) **ou** disponibilidade em queda acentuada (≤ −1,0 ponto percentual por dia, com R² ≥ 0,70 e pelo menos 7 dias) **ou** manutenção preventiva vencida |
| 4 | **Normal** | nenhuma das anteriores |

Os limiares (24 h, −1,0 p.p./dia, R² ≥ 0,70) são **parâmetros iniciais**, para ajustar com dados reais. Antes de classificar, o sistema deverá verificar se os dados são válidos e atualizados. A ausência de informação obrigatória ou sua invalidade deve gerar diagnóstico indisponível, e não condição normal. Se houver falha grave já confirmada, o sistema deve preservar o alerta anterior e encaminhar a verificação da comunicação; a regra inicial não declara resolução de incidentes.

## 9. Regras de priorização da manutenção

**Classificação e prioridade não são a mesma coisa.** Um ativo em atenção pode ser mais urgente que outro em condição pior, porque a prioridade considera também a criticidade (a importância do ativo para a operação e a segurança). Isso segue a distinção que a Frente 2 faz entre *diagnóstico*, *criticidade* e *prioridade*.

**Passo 1 — Escore ordinal de probabilidade de falha (P, de 1 a 5)**

P é uma pontuação heurística, não uma probabilidade estatística calibrada.

| Situação | P |
|---|---|
| Normal | 1 |
| Atenção (base) | 2 |
| Atenção com status degradado ou ocorrência aberta | +1 |
| Atenção com queda acentuada de disponibilidade | +1 (máximo 5) |
| Sem diagnóstico atualizado | 3 (precaução) |
| Crítico | 5 |

**Passo 2 — Impacto (I), pela criticidade do ativo** (campo `criticidade` da Frente 2):

| Criticidade | I |
|---|---|
| baixa | 2 |
| média | 3 |
| alta | 4 |
| muito alta | 5 |

**Passo 3 — Risco R = P × I** e nível de prioridade (matriz de risco, conceito da IEC 31010):

| P × I | Baixa (2) | Média (3) | Alta (4) | Muito alta (5) |
|---|---:|---:|---:|---:|
| 1 | 2 | 3 | 4 | 5 |
| 2 | 4 | 6 | 8 | 10 |
| 3 | 6 | 9 | 12 | 15 |
| 4 | 8 | 12 | 16 | 20 |
| 5 | 10 | 15 | 20 | 25 |

| Prioridade (`prioridade_manutencao`) | Risco | Ação recomendada |
|---|---|---|
| alta | R ≥ 15 | Priorizar atendimento |
| média | 8 a 14 | Programar manutenção |
| baixa | 5 a 7 | Inspecionar |
| sem intervenção imediata | R < 5 ou Normal | Monitorar (fora da fila) |

![Matriz de risco — probabilidade de falha × criticidade do ativo](img/03_matriz_risco.png)

Um ativo normal fica fora da fila independentemente do valor de R. Os limites e pesos são propostas iniciais, não prescrições normativas.

**Fila de manutenção:** ordena por R (maior primeiro); em empate, maior criticidade; persistindo, a ocorrência aberta há mais tempo. Ativos "sem intervenção imediata" **não entram na fila**, como pede a Frente 2.

### Exemplo completo (dados simulados)

EQ001 a EQ003 são os exemplos da Frente 2. EQ004 a EQ006 foram acrescentados na Frente 3 para mostrar os outros casos. Os resultados foram reproduzidos pelo script de verificação.

| # fila | ID | Equipamento (km) | Criticidade (I) | Classificação | P | R | Prioridade | Ação |
|---|---|---|---|---|---|---|---|---|
| 1 | EQ003 | Painel de mensagens variáveis (48) | alta (4) | Crítico | 5 | 20 | alta | Priorizar atendimento |
| 2 | EQ004 | Callbox (87) | muito alta (5) | Atenção | 3 | 15 | alta | Priorizar atendimento |
| 3 | EQ002 | Radar de velocidade (32) | alta (4) | Atenção | 3 | 12 | média | Programar manutenção |
| 4 | EQ005 | Estação meteorológica SCA (60) | média (3) | Sem diagnóstico atualizado | 3 | 9 | média | Inspecionar (verificar comunicação) |
| 5 | EQ006 | SAT (71) | média (3) | Atenção (preventiva vencida) | 2 | 6 | baixa | Inspecionar |
| — | EQ001 | Câmera CFTV (15) | alta (4) | Normal | 1 | 4 | sem intervenção imediata | Monitorar |

**Três casos que mostram o valor das regras:**
- **EQ004 está só em "Atenção", mas tem prioridade alta.** Está operacional e sem ocorrência aberta, mas a disponibilidade cai 1,27 p.p. por dia e o Callbox é um ativo de criticidade muito alta. Sem a análise de tendência, ele ficaria invisível.
- **EQ005 não é "normal" só porque não há alarme.** Está sem comunicar há 3 dias; a ausência de dados não prova que funciona.
- **EQ001 tem criticidade alta, mas não precisa de manutenção agora.** Importante não significa urgente.

## 10. Funcionalidades e visualizações do dashboard

O painel será o ponto de consulta para a operação e os gestores, reunindo os sete indicadores da seção 6, classificação dos equipamentos, fila de manutenção, histórico e justificativas das recomendações. Os valores são calculados em uma data de referência e acompanhados da cobertura do monitoramento.

| Componente | Funcionalidade |
|---|---|
| Visão executiva | Cartões de total, disponibilidade, ocorrências, recomendações altas, cobertura e MTTR |
| Distribuição por condição | Gráfico de ativos normais, em atenção, críticos e sem diagnóstico atualizado |
| Fila de manutenção | Tabela ordenada por risco, criticidade e antiguidade, com ID, equipamento, trecho, prioridade e ação |
| Evolução temporal | Gráfico de disponibilidade diária, tendência e previsão quando confiável |
| Localização | Esquema por km e sentido da rodovia, com possibilidade de mapa real futuro |
| Detalhamento do ativo | Dados técnicos, última comunicação, histórico, ocorrência, regra acionada e motivação |
| Filtros | Período, rodovia, tipo de equipamento e condição |

A classificação será comunicada com cor, ícone e texto, nunca apenas cor. A visualização deverá distinguir recomendações de ordens de serviço executadas e deixar claro quando dados estão desatualizados. O gestor poderá confirmar ou revisar a recomendação; a decisão e as intervenções devem ser registradas para retroalimentação.

![Esboço conceitual do dashboard — dados simulados](img/05_dashboard_esboco.png)

## 11. Papel da análise computacional e da Inteligência Artificial

| Técnica | Uso no CMA | Por quê |
|---|---|---|
| Regras determinísticas | Validação, diagnóstico e priorização | Explicáveis e auditáveis |
| Regressão linear simples | Tendência da disponibilidade e previsão | Simples de explicar, adequada a poucos dados |
| *Fora do escopo agora* | Detecção de anomalias com IA | Depende de volume e qualidade de dados (a Frente 2 faz a mesma ressalva) |

**Regressão linear (aprofundamento B).** Para cada equipamento, ajustamos a reta **Ŷ = a + b·X** à *disponibilidade operacional diária (%)* dos últimos dias (X = dia, de 1 a n), pelo método dos mínimos quadrados:
- **b** = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)² é a tendência (p.p. por dia);
- **a** = ȳ − b·x̄;
- **R²** = 1 − SQres/SQtot mede o quanto a reta explica os dados.

Usamos a disponibilidade porque é um indicador que **todos os tipos de equipamento têm** (definido pela Frente 2) e é comparável entre eles.

**Previsão:** dias até o limiar = máximo(0, (a + b·n − 80) / |b|), somente para tendência negativa (b < 0) e confiável, com n = número de dias. O limiar de 80% é um parâmetro inicial.
**Regra de confiança:** só usamos a tendência se **R² ≥ 0,70 e n ≥ 7 dias**; sem isso, não há previsão (EQ001 e EQ006 têm R² abaixo do limiar, pois a disponibilidade está aproximadamente estável).

![Regressão EQ004](img/04_regressao_tendencia.png)

**Exemplo, EQ004:** disponibilidade dos 10 dias = 99,5; 98,9; 97,6; 96,8; 95,1; 94,6; 92,4; 91,0; 89,8; 88,5. Resultado: **Ŷ = 101,40 − 1,27·X**, R² = 0,989. Disponibilidade ajustada hoje = 101,40 − 1,27·10 ≈ 88,7. Dias até 80% = (88,7 − 80) / 1,27 ≈ **6,9 dias**. Conferido com `numpy.polyfit` (mesmos a e b).

**Limites do método:** supõe queda linear; não prevê falha súbita; usa dados simulados; exige histórico de medições. R² não garante acurácia futura. Em produção, a previsão precisa ser validada fora da amostra, com horizonte definido e tratamento de lacunas. A regressão não estima diretamente a probabilidade de falha.

A inteligência do CMA será inicialmente explicável e baseada em regras, com regressão linear como análise estatística preditiva. Técnicas de aprendizado de máquina e detecção automatizada de anomalias poderão ser investigadas posteriormente, se houver dados suficientes, rótulos confiáveis e evidência de benefício. Nenhum modelo de IA autônomo está implementado nesta etapa.

## 12. Planejamento da Sprint 2

O desenvolvimento será gerenciado com uma hierarquia inspirada no processo Agile do Azure DevOps: **épico → feature → User Story → task**. A pontuação de complexidade é estimada nas histórias e o esforço em horas nas tarefas. O detalhamento também está disponível no arquivo [Planejamento_Sprint2_CMA.md](Planejamento_Sprint2_CMA.md).

### EP01 — Desenvolvimento do MVP do CMA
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

### F01 — Fundação e engenharia de dados
**Resultado:** contrato de dados e camadas lógicas Bronze/Silver, com entrada simulada rastreável.

#### US01.1 — Estruturar o cadastro de ativos (3 SP | 6h)
Como desenvolvedor, quero cadastrar e consultar os equipamentos por ID único para manter uma base padronizada.

**Aceite:** seis registros do JSON original carregados, atributos e categorias documentados; busca por ID e filtros por tipo/rodovia disponíveis; classificação e prioridade tratadas como saídas calculadas.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T01.1.1 | Estruturar repositório, módulos e dependências | 2 |
| T01.1.2 | Formalizar contrato de dados e funções de cadastro/consulta | 2 |
| T01.1.3 | Preparar os seis ativos simulados e testar busca/filtros | 2 |

#### US01.2 — Ingerir, validar e persistir dados (5 SP | 8h)
Como analista de dados, quero importar e validar registros para impedir que dados inválidos gerem recomendações incorretas.

**Aceite:** Bronze preserva entrada; Silver normaliza IDs, datas, domínios e valores de 0–100; duplicatas sinalizadas; séries com datas explícitas e lacunas preservadas; entradas rejeitadas e motivos registrados.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T01.2.1 | Criar ingestão JSON e camada Bronze local | 2 |
| T01.2.2 | Implementar validação, padronização e deduplicação | 3 |
| T01.2.3 | Persistir Silver e históricos datados de ocorrências/manutenção | 2 |
| T01.2.4 | Testar dados inválidos e ausentes | 1 |

### F02 — Motor de diagnóstico
**Resultado:** classificação determinística explicável.

#### US02.1 — Implementar regras de classificação (5 SP | 8h)
Como operador, quero identificar a condição de cada ativo para distinguir normalidade, atenção, criticidade e diagnóstico desatualizado.

**Aceite:** precedência da Sprint 1 respeitada: sem diagnóstico atualizado > crítico > atenção > normal; dados inválidos e comunicação superior a 24h não viram normal; falha grave anterior preservada; preventiva vencida gera atenção quando aplicável.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T02.1.1 | Parametrizar limites e categorias | 2 |
| T02.1.2 | Implementar regras de condição e precedência | 3 |
| T02.1.3 | Tratar comunicação, preventiva e preservação de alertas | 2 |
| T02.1.4 | Testar precedência e limites | 1 |

#### US02.2 — Registrar evidências e integrar tendência (5 SP | 8h)
Como gestor, quero saber por que um ativo foi classificado de determinada forma para confiar na recomendação.

**Aceite:** cada resultado inclui ID, data de referência, regra, justificativa e evidências; tendência confiável ≤ −1 p.p./dia gera atenção quando nenhuma regra anterior se aplica; reprocessamento com os mesmos dados produz o mesmo resultado.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T02.2.1 | Definir interface e integrar resultado da regressão | 2 |
| T02.2.2 | Gerar justificativa, evidências e registro de execução | 3 |
| T02.2.3 | Persistir diagnóstico e tratar ausência de tendência | 2 |
| T02.2.4 | Testar rastreabilidade e repetibilidade | 1 |

### F03 — Análise preditiva
**Resultado:** tendência estatística e previsão de cruzamento de limiar, não probabilidade estatística de falha.

#### US03.1 — Calcular tendência de disponibilidade (5 SP | 8h)
Como técnico, quero calcular a tendência da disponibilidade para reconhecer sinais de degradação antes de uma falha completa.

**Aceite:** regressão linear por ativo; saída a, b e R²; n ≥ 7 dias e R² ≥ 0,70 para tendência confiável; dados insuficientes/lacunas tratadas sem imputar zero; EQ004 reproduz inclinação aproximada −1,27 p.p./dia e R² 0,989.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T03.1.1 | Preparar séries temporais e datas válidas | 2 |
| T03.1.2 | Implementar regressão linear, inclinação e R² | 3 |
| T03.1.3 | Implementar critérios de confiança e limites | 2 |
| T03.1.4 | Testar contra exemplos de referência | 1 |

#### US03.2 — Estimar dias até o limiar (3 SP | 6h)
Como planejador, quero estimar quando a disponibilidade poderá cruzar 80% para planejar inspeções antecipadas.

**Aceite:** só há previsão para tendência confiável e negativa; EQ004 ≈ 6,9 dias; ativo já abaixo do limiar retorna zero dias, quando elegível; sem evidência suficiente exibir indisponível.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T03.2.1 | Implementar cálculo de dias até o limiar de 80% | 2 |
| T03.2.2 | Gerar resultados de tendência/previsão e sinalizar limitações | 2 |
| T03.2.3 | Testar tendência estável, positiva, insuficiente e negativa | 2 |

### F04 — Priorização e recomendações
**Resultado:** fila explicável, baseada no risco heurístico e na criticidade.

#### US04.1 — Calcular risco e prioridade (3 SP | 6h)
Como gestor de manutenção, quero combinar condição e criticidade para identificar a urgência relativa de cada intervenção.

**Aceite:** P e I conforme Sprint 1, R = P × I; alta R ≥15, média 8–14, baixa 5–7; normais fora da fila independentemente de R; EQ004 tem R=15, prioridade alta apesar de atenção.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T04.1.1 | Implementar escore P e impacto I | 2 |
| T04.1.2 | Implementar cálculo R, faixas e ações sugeridas | 2 |
| T04.1.3 | Testar limites e exceção de ativos normais | 2 |

#### US04.2 — Gerar fila e registrar decisões (5 SP | 8h)
Como responsável pela manutenção, quero uma fila ordenada e justificada para decidir o atendimento dos ativos.

**Aceite:** risco decrescente, impacto decrescente, ocorrência aberta mais antiga; empate final por ID (proposta técnica); ordem EQ003, EQ004, EQ002, EQ005, EQ006; EQ001 excluído; exportar resultados Gold e registrar confirmação/revisão simples sem confundir recomendação com reparo concluído.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T04.2.1 | Implementar algoritmo de ordenação e desempates | 3 |
| T04.2.2 | Integrar diagnósticos, risco, prioridade e justificativas | 2 |
| T04.2.3 | Persistir fila Gold e registro local de decisão | 2 |
| T04.2.4 | Testar ordem e ativos excluídos | 1 |

### F05 — Dashboard gerencial
**Resultado:** visão executiva e operacional consumindo resultados do motor.

#### US05.1 — Disponibilizar indicadores de monitoramento (5 SP | 8h)
Como gestor, quero visualizar os indicadores consolidados para avaliar a saúde operacional e a cobertura da base.

**Aceite:** sete indicadores da Sprint 1; no cenário fixo, 6 ativos, 83,33% cobertura, 95,11% disponibilidade média, duas recomendações altas e duas ocorrências abertas; histórico completo e MTTR sem base exibidos como n/d; totais coerentes com os filtros e período.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T05.1.1 | Definir agregações Gold e períodos | 2 |
| T05.1.2 | Implementar indicadores, inclusive cobertura e MTTR | 3 |
| T05.1.3 | Criar cartões e gráfico de distribuição no Streamlit | 2 |
| T05.1.4 | Validar valores e dados indisponíveis | 1 |

#### US05.2 — Criar painel de investigação e manutenção (8 SP | 12h)
Como operador, quero filtrar ativos, consultar tendências, localização e justificativas para planejar intervenções.

**Aceite:** filtros por período, rodovia, tipo e condição; fila ordenada e detalhamento por ID; gráfico temporal com previsão quando válida; localização esquemática por km e sentido; cor, texto e ícone; indicação de data de referência e confirmação/revisão simples da recomendação.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T05.2.1 | Implementar filtros e navegação | 3 |
| T05.2.2 | Construir fila interativa e detalhamento/decisão | 3 |
| T05.2.3 | Criar gráfico de tendência e previsão | 3 |
| T05.2.4 | Criar visualização esquemática da rodovia | 2 |
| T05.2.5 | Revisar acessibilidade e estados sem dados | 1 |

### F06 — Qualidade e entrega
**Resultado:** MVP executável e reproduzível, com evidências de validação.

#### US06.1 — Validar o fluxo ponta a ponta (5 SP | 8h)
Como equipe, queremos demonstrar que os módulos funcionam juntos para entregar uma solução confiável.

**Aceite:** seis cenários originais, dados inválidos, limites, desempates e alertas anteriores cobertos; execução do JSON ao dashboard consistente; testes automatizados e relatório de resultados.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T06.1.1 | Consolidar e automatizar testes unitários e de integração | 3 |
| T06.1.2 | Testar fluxo completo e confrontar indicadores | 3 |
| T06.1.3 | Corrigir defeitos e executar regressão final | 2 |

#### US06.2 — Documentar e entregar o MVP (3 SP | 5h)
Como avaliador, quero reproduzir o protótipo e conhecer suas limitações para verificar a entrega da equipe.

**Aceite:** README com instalação, execução, arquitetura, regras e limitações; dependências versionadas; execução em ambiente limpo; evidências e demonstração disponíveis no repositório.

| Task | Atividade | Horas |
|------------|------------------------------------------------------------|-------:|
| T06.2.1 | Atualizar README, arquitetura e instruções de execução | 2 |
| T06.2.2 | Preparar demonstração e evidências | 2 |
| T06.2.3 | Revisar repositório e criar release da Sprint 2 | 1 |

### Dependências e sequência
- US01.1 → US01.2.
- US01.2 → US02.1 e US03.1, em paralelo.
- US03.1 → US03.2; US02.1 + US03.1 → US02.2.
- US02.2 → US04.1 → US04.2.
- US01.2 permite construir a interface com dados simulados; US04.2 e US03.2 permitem concluir US05.1 e US05.2 com resultados reais do motor.
- Integração e testes contínuos; conclusão de US06.1 após US05.1/US05.2, seguida de US06.2.

### Capacidade proposta
Equipe de cinco pessoas, três semanas, 8h líquidas por integrante por semana (hipótese): 120h de capacidade. Base 91h + 18,2h de contingência (20%) = 109,2h; saldo 10,8h. Pontos não são convertidos em horas. Não há histórico de velocidade para afirmar prazo. Considerar capacidade individual e calendário acadêmico antes de assumir compromisso.

| Semana | Foco | Horas-base |
|---|---|---:|
| 1 | US01.1, US01.2, US02.1, US03.1 | 30 |
| 2 | US02.2, US03.2, US04.1, US04.2 | 28 |
| 3 | US05.1, US05.2, US06.1, US06.2 | 33 |

Os testes de cada US ocorrem durante a implementação. Em caso de atraso, antecipar estrutura do dashboard e preservar o fluxo mínimo de ponta a ponta; recursos visuais adicionais são negociáveis.

### Definition of Done e gestão
Código versionado, PR revisado, critérios de aceite satisfeitos, testes aprovados, documentação atualizada, dados simulados identificados e nenhuma informação ausente tratada como zero. Board: New → Active → Resolved → Closed; responsável por cada task; registrar Original Estimate, Remaining Work e Completed Work em horas; Story Points somente nas US. Usar Area Path CMA e Iteration Path Sprint 2 (ou subiterações se desejado); tags dados/diagnóstico/preditiva/risco/dashboard/QA. Acompanhar burndown de esforço, % US aceitas, capacidade restante, bloqueios e cobertura dos testes. Não contar pontos de histórias incompletas como concluídos.

### Fonte e premissas
Base: pesquisa e desenho conceitual das seções anteriores e exemplos simulados do Grupo 9. Limiares são hipóteses simuladas, não políticas Motiva. Estimativas, tarefas, precedência técnica de desempate por ID, mecanismo local de decisões e janela de três semanas são propostas de planejamento, não requisitos adicionais oficiais.

### Como reproduzir os exemplos da Sprint 1

O arquivo [calculo_exemplos.py](calculo_exemplos.py) é uma verificação numérica conceitual que utiliza registros simulados e data de referência fixa. Não é o protótipo completo do CMA. Com Python e NumPy instalados, execute:

```bash
pip install -r requirements.txt
python calculo_exemplos.py
```

O script imprime classificação, risco, prioridade e ordem da fila, além de gerar `exemplos.json` com os resultados detalhados. O arquivo [exemplos_formato_frente2.json](exemplos_formato_frente2.json) contém o contrato de dados e exemplos correspondentes.

## 13. Referências bibliográficas

- FIAP; MOTIVA. *Motiva Challenge 2026.2 — Sprint 1*. Enunciado acadêmico do desafio.
- ABNT. *NBR 5462: Confiabilidade e mantenabilidade*. Referência terminológica para manutenção.
- ISO. *ISO 13374-2 — Condition monitoring and diagnostics of machines — Data processing, communication and presentation — Part 2: Data processing*.
- IEC. *IEC 31010:2019 — Risk management — Risk assessment techniques*.
- DATABRICKS. *Medallion architecture*. Disponível em: https://docs.databricks.com/aws/en/lakehouse/medallion.
- MONTGOMERY, D. C.; PECK, E. A.; VINING, G. G. *Introduction to Linear Regression Analysis*. Wiley.
- PYTHON SOFTWARE FOUNDATION. *Python Tutorial — Data Structures*. https://docs.python.org/3/tutorial/datastructures.html.
- NUMPY DEVELOPERS. *numpy.polyfit*. https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html.
- Documentação técnica do grupo: pesquisa da Frente 1 (`Challenge.pdf`); modelo de dados e exemplos JSON; arquitetura e regras (`README_frente3.md`); documento de alinhamento entre Frentes 2 e 3.

As referências normativas são bases conceituais, não certificações do sistema; os pesos e limiares do CMA são hipóteses do grupo a validar.

## Encerramento — O que será desenvolvido na próxima etapa

Na Sprint 2, pretendemos transformar o desenho conceitual em um protótipo funcional capaz de cadastrar e consultar ativos, importar dados simulados, validar registros, detectar condições anormais, analisar tendências de disponibilidade e gerar uma fila de manutenção explicável. O painel permitirá que gestores visualizem os indicadores, filtrem os equipamentos, acompanhem a evolução de cada ativo e entendam os motivos de cada recomendação. A validação dos resultados será realizada por cenários simulados e testes de regras, garantindo a consistência entre dados, diagnóstico, risco e apresentação antes de avançar para a integração com dados reais da Motiva.
