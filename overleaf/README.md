# Tamil Nadu Health Workforce — 10 slide deck

Beamer source for the supply projection to 2050.

## Uploading to Overleaf

1. Overleaf, **New Project → Upload Project**, and give it
   `TN_Workforce_Deck.zip` (one directory up from here).
2. Overleaf picks `main.tex` as the root automatically.
3. Compiler: **pdfLaTeX** (the Overleaf default). No change needed.

Everything used is in standard TeX Live: `beamer`, `newtxtext`,
`newtxmath`, `amsmath`, `booktabs`, `graphicx`, `xcolor`, `array`.

## What is here

| File | Contents |
|---|---|
| `main.tex` | The deck, 10 slides |
| `figs/fig_stock.pdf` | Supply against the WHO floor and the revised projected need |
| `figs/fig_flows.pdf` | Entrants against exits |
| `figs/fig_cagr.pdf` | CAGR extrapolation against the bounded logistic, log scale |
| `figs/fig_spec.pdf` | The ten largest specialities in 2050, with the women share |
| `figs/fig_seats.pdf` | Government against private MBBS seats (spare, not placed in the deck) |

## Slide order

1. Title
2. The question, and the answer
3. The data
4. How the projection works
5. Why we do not use CAGR
6. The central projection
7. Scenarios and sensitivity
8. Specialists, by discipline
9. The other twenty cadres
10. Assumptions, provenance and sources

## Regenerating the figures

The figures are vector PDFs written straight from the published engine, so
they cannot drift from the model. To rebuild them after a model change:

    python3 make_figs.py

It reads `dashboard/tn_engine.py` and writes into `overleaf/figs/`.

## A note on the numbers

Every figure in the deck reproduces from the workbook
`TN_Health_Workforce_Projections_2050.xlsx` and from the engine, which is
verified against the published model at 0.000000 on all thirteen series.
If a number in the deck is questioned, it can be traced to a sheet and a
cell.
