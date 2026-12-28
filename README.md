# TrendsIA — P1: análise de viabilidade de IA
**Zuleica Morais Firmino | Grupo Bravo | Instituto Hardware Br / SOFTEX.**

## Caso e objetivo
Avaliar quando um LLM agrega valor no atendimento educacional e quando regras simples, consulta a fontes oficiais ou uma pessoa devem tomar a decisão. A investigação é didática, com entradas fictícias, sem integração institucional.

## Estrutura da entrega
- [ANALISE_P1.md](ANALISE_P1.md): análise de nível básico e 12 atividades; três execuções independentes.
- [EXPERIMENTO_INTERMEDIARIO.md](EXPERIMENTO_INTERMEDIARIO.md): duas versões do prompt, dez casos, resultados e comparação.
- [MEMORANDO_TECNICO.md](MEMORANDO_TECNICO.md): recomendação final, evidências, riscos, LGPD e condições do piloto.
- [experimentos/](experimentos/): protocolo, prompts efetivamente enviados, respostas originais, comparação e script Python reproduzível.
- [Demonstração complementar](experimentos/DEMONSTRACAO_VIDEO.md): execução individual de T09 para evidência audiovisual.
- [Roteiro do vídeo](ROTEIRO_VIDEO.md): seis tópicos exigidos, homologados pela participante em 27/12/2026.

- [Vídeo acadêmico final (não listado, 3min19s)](https://youtu.be/TtIzlyAh_OQ): locução sintética feminina pt-BR com Kokoro-82M, legendas sincronizadas e homologação da autora.

## Ferramentas e reprodução
ChatGPT/Dot apoiou análise, critérios, documentação, script e testes iniciais. Gemini (modo Helium exibido) executou os dois lotes reais em conversas distintas. O identificador subjacente, temperatura, seed e latência não foram expostos. Para repetir, copie `v1_prompt.txt` e `v2_prompt.txt` integralmente em novas conversas, no mesmo modo, sem enviar o gabarito; preserve a resposta antes de compará-la.
```sh
python experimentos/comparar.py
```
O script usa a biblioteca padrão do Python, não chama API e utiliza as respostas observadas preservadas. As rotas exatas foram 9/10 (V1), 10/10 (V2) e 9/10 (regra exploratória). Os resultados não representam acurácia em produção. A execução complementar de T09 não entra na amostra comparativa.

## Versões e limites
- [p1-basico](https://github.com/zuleikcamorais/trendsia-p1-analise-viabilidade/releases/tag/p1-basico)
- [p1-intermediario](https://github.com/zuleikcamorais/trendsia-p1-analise-viabilidade/releases/tag/p1-intermediario)
- Avançado: memorando, experimento, roteiro e vídeo final homologados e consolidados.
- Decisão: piloto fictício e supervisionado da triagem; não implantar autonomamente. Datas vêm da fonte oficial; notas, benefícios e demais decisões de alto impacto são humanas.

Uso de IA documentado no memorando, revisão e responsabilidade da participante. Não há credenciais, dados reais ou alterações de sistemas. Custo adicional R$ 0.
