#!/usr/bin/env python3
"""ERV / energy-recovery effectiveness worksheet (AHRI 1060 / ASHRAE 84).
Mode 1 - from rated effectiveness:
  python3 erv_effectiveness.py --supply-cfm 1000 --exhaust-cfm 1000 --oa-temp 95 --oa-rh 0.5 --ra-temp 75 --ra-rh 0.5 --eps-sensible 0.70 --eps-total 0.65
Mode 2 - measured effectiveness from station temperatures:
  python3 erv_effectiveness.py --measured --t1 95 --t2 81 --t3 75
"""
import argparse, math
def sat_w(tf):
    tc = (tf-32)*5/9
    p = 0.61094*math.exp(17.625*tc/(tc+243.04)) if tc >= 0 else 0.61115*math.exp(22.452*tc/(tc+272.55))
    return 0.621945*p/(101.325-p)
def enth(tf, rh): return 0.240*tf + rh*sat_w(tf)*(1061+0.444*tf)
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--measured", action="store_true")
    ap.add_argument("--t1", type=float); ap.add_argument("--t2", type=float); ap.add_argument("--t3", type=float)
    ap.add_argument("--supply-cfm", type=float, default=1000); ap.add_argument("--exhaust-cfm", type=float, default=1000)
    ap.add_argument("--oa-temp", type=float, default=95); ap.add_argument("--oa-rh", type=float, default=0.5)
    ap.add_argument("--ra-temp", type=float, default=75); ap.add_argument("--ra-rh", type=float, default=0.5)
    ap.add_argument("--eps-sensible", type=float, default=0.70); ap.add_argument("--eps-total", type=float, default=0.65)
    a = ap.parse_args()
    if a.measured:
        eps = (a.t1 - a.t2) / (a.t1 - a.t3)
        print(f"Measured sensible effectiveness (balanced-flow form): {eps:.3f} = {eps*100:.1f}%")
        print("(x2 = x1 - eps (x1 - x3); with unbalanced flow, multiply by m_min/m_s - see README.)")
        return
    vmin = min(a.supply_cfm, a.exhaust_cfm)
    ratio = vmin / a.supply_cfm
    t2 = a.oa_temp - a.eps_sensible * ratio * (a.oa_temp - a.ra_temp)
    h1, h3 = enth(a.oa_temp, a.oa_rh), enth(a.ra_temp, a.ra_rh)
    h2 = h1 - a.eps_total * ratio * (h1 - h3)
    qs = a.eps_sensible * 1.085 * vmin * abs(a.oa_temp - a.ra_temp)
    qt = a.eps_total * 4.5 * vmin * abs(h1 - h3)
    print(f"Supply leaving temperature: {t2:.1f} F (sensible effectiveness {a.eps_sensible:.2f})")
    print(f"Supply leaving enthalpy: {h2:.1f} BTU/lb (total effectiveness {a.eps_total:.2f}; OA {h1:.1f}, RA {h3:.1f})")
    print(f"Recovered sensible energy: {qs:,.0f} BTU/h | Recovered total energy: {qt:,.0f} BTU/h (at V_min = {vmin:,.0f} cfm)")
if __name__ == "__main__":
    main()
