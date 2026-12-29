# Pool Heating & Turnover Calculator

A tiny, dependency-free Python calculator for two questions every pool owner asks:

1. How much energy does it take to heat my pool?
2. What flow rate do I need for a given water-turnover time?

```python
from pool_heat_calculator import thermal_kwh, electricity_kwh, turnover_flow_m3h

thermal_kwh(50, 5)          # 290.7 kWh thermal (50 m3, +5 K, before losses)
electricity_kwh(50, 5, 5)   # 58.1 kWh electricity at COP 5
turnover_flow_m3h(50, 6)    # 8.33 m3/h for a 6-hour turnover
```

Run the demo:

```bash
python3 pool_heat_calculator.py
python3 -m pytest test_pool_heat_calculator.py  # or: python3 test_pool_heat_calculator.py
```

## Reference data

- `data/pool-heating-energy-model.csv` — thermal energy and electricity at COP 3/5/8 for 15–100 m³ pools and 1/3/5/10 K temperature rises.
- `data/pool-turnover-reference.csv` — flow rates for 4/6/8/12-hour turnovers and circulation times at fixed flow rates.

Companion dataset on Kaggle: https://www.kaggle.com/datasets/wanywang/pool-heating-and-turnover-reference-data
Companion dataset on Zenodo (DOI): https://doi.org/10.5281/zenodo.25734771
Companion dataset on Figshare (DOI): https://doi.org/10.6084/m9.figshare.35502049

## Model and limits

Heating 1 m³ of water by 1 K requires ≈1.163 kWh of thermal energy (1,000 kg × 4.186 kJ/kg·K ÷ 3,600). Electricity = thermal energy ÷ COP. Heat losses (evaporation, convection, radiation), climate, covers and equipment part-load behaviour are **not** modelled, so real consumption will be higher — sometimes substantially outdoors. COP here is a scenario input, not a rating of any product. Turnover time is a planning heuristic, not a water-quality guarantee; follow local codes and equipment manuals.

## Who made this

Published by the iGarden team at Fairland Group, a manufacturer of pool heat pumps, robotic pool cleaners, robotic lawn mowers and related outdoor equipment: https://www.igarden.ai

Issues and corrections are welcome — especially if you spot an arithmetic or modelling error.

## License

Code: MIT (see `LICENSE`). Reference data: CC BY 4.0.
