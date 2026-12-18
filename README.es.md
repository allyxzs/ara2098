# ara2098 · Constructor de Líneas de Tiempo del Futuro

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Líneas de tiempo del futuro basadas en evidencia, con bandas de incertidumbre.**

## Qué hace

Construye líneas de tiempo del futuro donde cada evento lleva banda de año más temprano / probable / más tardío, confianza (0–100) y fuerza de la evidencia (0–5). El análisis ordena por año probable y mide ancho medio de banda, confianza media, puntuación ponderada por la evidencia, cubos de horizonte cerca/medio/lejos, pares de bandas solapadas, la banda más ancha y la señal más fuerte. La página dibuja el abanico de incertidumbre; el gráfico lo genera la propia herramienta. Parte de la familia 20xx (Sistemas Autónomos y Futuros); la central es ara2099.

## Demo (determinista, sin conexión)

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

Gráfico generado por la propia herramienta (`./bin/ara2098 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutar

```bash
./bin/ara2098 serve        # http://127.0.0.1:20980
./bin/ara2098 --version
make check
```

Abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara2098","porta":20980}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/timeline` | cálculo principal, cuerpo JSON como `exemplo/eventos.json` |

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres READMEs.

## Privacidad

Local-first: solo 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Cuaderno local de planificación para escenarios que escribes, con previsiones ilustrativas en la demo. Las bandas y puntuaciones organizan tu juicio — no predicen el futuro ni sustituyen la prospectiva especializada, las estadísticas oficiales ni el asesoramiento profesional.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (20xx — Sistemas Autónomos y Futuros).
