# ara2098 · Construtor de Linhas do Tempo do Futuro

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Linhas do tempo do futuro baseadas em evidências, com faixas de incerteza.**

## O que faz

Construa linhas do tempo do futuro em que cada evento traz faixa de ano mais cedo / provável / mais tarde, confiança (0–100) e força da evidência (0–5). A análise ordena por ano provável e mede largura média da faixa, confiança média, pontuação ponderada pela evidência, baldes de horizonte perto/médio/longe, pares de faixas sobrepostas, a faixa mais larga e o sinal mais forte. A página desenha o leque de incerteza; o gráfico é gerado pela própria ferramenta. Parte da família 20xx (Sistemas Autônomos & Futuros); a central é o ara2099.

## Demo (determinística, offline)

```bash
./bin/ara2098 demo
./bin/ara2098 timeline exemplo/eventos.json
```

```text
ARA 2098 — Future Timeline Builder (demo, 2026-12-18)
- 2029  [2027..2033]  Grid batteries cheaper than gas peakers      energy   conf  71%  evidence 4/5  score 63.9
- 2030  [2027..2035]  AI tutors as default homework help           ai       conf  74%  evidence 4/5  score 66.6
- 2032  [2028..2038]  Robotaxis in most large cities               cities   conf  66%  evidence 4/5  score 59.4
- 2033  [2028..2040]  Blood test screens 20 cancers                health   conf  63%  evidence 3/5  score 50.4
- 2034  [2029..2042]  Home robot in 1 in 10 homes                  robots   conf  58%  evidence 3/5  score 46.4
- 2036  [2030..2045]  Permanent crewed Moon base                   space    conf  52%  evidence 3/5  score 41.6
- 2038  [2030..2050]  Lab-grown meat at price parity               climate  conf  45%  evidence 2/5  score 31.5
- 2042  [2032..2060]  Four-day week in half of office jobs         work     conf  38%  evidence 2/5  score 26.6
8 events · horizon 2027–2060 · avg confidence 58.4% · avg band 14.0 years · evidence-weighted score 48.3 · near/mid/far 5/3/0 · overlapping pairs 28
widest band: Four-day week in half of office jobs · strongest signal: AI tutors as default homework help
```

![Screenshot](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara2098 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara2098 serve        # http://127.0.0.1:20980
./bin/ara2098 --version
make check
```

Abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara2098","porta":20980}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/timeline` | cálculo principal, corpo JSON como `exemplo/eventos.json` |

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: só 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Caderno local de planejamento para cenários que você escreve, com previsões ilustrativas na demo. Faixas e pontuações organizam o seu julgamento — não preveem o futuro nem substituem prospectiva especializada, estatísticas oficiais ou orientação profissional.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (20xx — Sistemas Autônomos & Futuros).
