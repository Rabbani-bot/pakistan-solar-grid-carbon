# Pakistan's solar surge and grid carbon intensity, 2000–2030

How has the rooftop and commercial solar boom (solar went from under 1% of generation in 2018 to about 19% in 2025) changed the carbon intensity of Pakistan's electricity, and where could it be by 2030?

![Generation mix and grid carbon intensity, Pakistan 2000-2025](mix_and_intensity.png)

## Key results
- Grid intensity **peaked at 486 g CO₂-eq/kWh in 2017** (coal build-out) and **fell to 347 g/kWh in 2025 (−29%)**, while generation grew 50%.
- **2022→2025:** power emissions fell by about 7 Mt even though demand added 6 Mt. An LMDI decomposition shows that displaced oil (−8.5 Mt) and gas (−5.1 Mt) did the work.
- Logistic S-curves with a fixed ceiling of 30, 40 or 50% put solar at **29–45% of generation by 2030**. Pakistan's **60% renewable** target is met only in the 50% case.
- Pakistan's 2025 grid is cleaner than India's (670), Bangladesh's (696) and China's (525 g/kWh).

| 2030 scenario | Solar % | Renewables % | Short of 60% (TWh) |
|---|---:|---:|---:|
| Solar flat | 18.8 | 38.5 | 51.1 |
| S-curve, 30% ceiling | 29.2 | 48.9 | 26.2 |
| S-curve, 40% ceiling | 37.6 | 57.3 | 6.4 |
| S-curve, 50% ceiling | 45.1 | 64.8 | 0 |

## Methods
- Life-cycle carbon accounting with IPCC AR5 emission factors, validated against Ember's published intensity (consistent trend, steady −13% offset).
- Additive **LMDI-I** decomposition of power-sector emissions into activity and fuel-mix effects.
- **Logistic diffusion** fits with the ceiling treated as an explicit assumption, because the free fit is unidentified.
- Scenario accounting to 2030 (4%/yr demand growth, fossil generation fills the residual).

## Layout and running
```
src/grid.py    emission factors, intensity, logistic fit
notebooks/     full executed analysis
figures/ results/ tests/
```
```bash
pip install -r requirements.txt && pytest tests
# the notebook downloads OWID energy data automatically if data/ is empty
jupyter nbconvert --to notebook --execute notebooks/pakistan_solar_grid_carbon.ipynb
```

## Limitations
Rooftop solar is partly estimated in the source data. Emission factors are global medians. The scenarios are accounting exercises, not a dispatch model, and leave out storage, curtailment and capacity payments.

**Data:** Ember and the Energy Institute via Our World in Data (CC BY 4.0). **Author:** Mohammad Rabbani
