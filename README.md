# ERV Effectiveness & Energy Recovery Calculator (AHRI 1060 / ASHRAE 84)

An energy-recovery ventilator worksheet built on the standard definitions: given supply and exhaust flows, outdoor and return air conditions, and sensible/total effectiveness, it returns the leaving supply conditions and the recovered energy — correctly based on the minimum flow, which is where catalogue-based estimates usually go wrong. A second mode computes measured effectiveness from station temperatures.

**Live web tool:** https://dust2engineering.github.io/ontario-erv-effectiveness-calculator/web/

## How it works

- Effectiveness follows AHRI 1060: ε = [ṁ_s (x₁ − x₂)] / [ṁ_min (x₁ − x₃)], with x = temperature for sensible, humidity ratio for latent, enthalpy for total effectiveness.
- Recovered energy: sensible Q = ε_s × 1.085 × V_min × (T₁ − T₃); total Q = ε_t × 4.5 × V_min × (h₁ − h₃), with enthalpies computed psychrometrically from temperature and RH.
- Leaving condition: x₂ = x₁ − ε × (ṁ_min/ṁ_s) × (x₁ − x₃) — the flow-ratio correction is applied, so unbalanced systems are handled honestly.
- Measured mode: ε = (T₁ − T₂)/(T₁ − T₃) in balanced-flow form, with the unbalanced correction explained.

## Data in this repository

- `erv-effectiveness-data.json` — the definitions, station numbering, formulas and the unbalanced-flow notes as machine-readable JSON.
- Definitions and formulas verified from Trane's published air-to-air energy recovery engineering material reproducing AHRI 1060 / ASHRAE 84, and ASHRAE training material on applying ERVs.

## Command line

```bash
python3 erv_effectiveness.py --supply-cfm 1000 --exhaust-cfm 1000 --oa-temp 95 --ra-temp 75 --eps-sensible 0.70 --eps-total 0.65
```

## Worked examples

- [example-summer-design.txt](examples/example-summer-design.txt)
- [example-measured.txt](examples/example-measured.txt)

## Scope and limits

Preliminary design aid only. It does not replace the current Ontario Building Code, the Canadian Electrical Code or CSA B149.1, or the judgement of the designer of record. Verify all values against the Code in force for your project before submitting drawings for permit.

## About

Maintained by **Dust 2 Engineering Inc.** (Mississauga, Ontario) — building permit drawings
(architectural, HVAC, plumbing, sprinkler, electrical) for restaurants and small commercial
projects across the Greater Toronto Area, stamped by an Ontario P.Eng. Flat rate $3,500–$5,000.

Category: HVAC / mechanical. More free Ontario code tools: see the full index at
https://github.com/dust2engineering
