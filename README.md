# HVAC Field Toolkit

Open-source field calculators and diagnostic intake templates for HVAC service
technicians, built by a working residential/light-commercial tech.

The goal is simple: fast, transparent math and structured notes in the field —
no black boxes. Every calculator shows its formula, takes readings *you*
measure, and never invents manufacturer specifications. Always follow the
equipment manufacturer's instructions and local codes; this toolkit does not
replace them.

## Calculators

| Tool | Formula | Inputs you measure |
| --- | --- | --- |
| Superheat | suction line temp − saturation temp | line temp, saturation temp from your gauges/PT chart |
| Subcooling | saturation temp − liquid line temp | saturation temp, liquid line temp |
| Temperature split | return air temp − supply air temp | return/supply dry-bulb temps |
| Ohm's law | V = I × R, P = V × I | any two of volts, amps, ohms, watts |
| Sensible heat | Q = 1.08 × CFM × ΔT | airflow, temperature difference |
| Total heat | Q = 4.5 × CFM × Δh | airflow, enthalpy difference |

## Quick start

No dependencies. Python 3.9+.

```bash
python -m hvac_field_toolkit superheat --line-temp 58 --sat-temp 45
# Superheat = 58.0 - 45.0 = 13.0 °F

python -m hvac_field_toolkit subcooling --sat-temp 105 --line-temp 95
# Subcooling = 105.0 - 95.0 = 10.0 °F

python -m hvac_field_toolkit ohms --volts 240 --amps 10
# Resistance = 24.0 Ω, Power = 2400.0 W
```

Run from the `src/` directory, or install in editable mode:

```bash
pip install -e .
hvac-toolkit split --return-temp 75 --supply-temp 55
```

## Templates

- [`templates/diagnostic-intake.md`](templates/diagnostic-intake.md) — a
  structured intake sheet: equipment, complaint, readings, findings.
- [`templates/startup-checklist.md`](templates/startup-checklist.md) — a
  generic startup/commissioning checklist to adapt per manufacturer.

## Design principles

1. **Source-backed, not invented.** Formulas are standard physics/industry
   math. Target values (superheat/subcooling targets, charge, airflow) come
   from the manufacturer documentation for the specific unit — never from
   this toolkit.
2. **Field-first.** Works offline, no accounts, no tracking, prints cleanly.
3. **Transparent.** Every result prints the arithmetic so it can be checked
   on paper.

## Contributing

Issues and pull requests welcome — especially field-tested templates and
calculator requests. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).

## Maintainer

Tanner Bouknight — HVAC service technician / lead installer, Pelion, South
Carolina.
