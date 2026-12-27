"""Command-line interface: python -m hvac_field_toolkit <command> [options]."""

import argparse

from . import calculators as calc


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="hvac-toolkit",
        description="Transparent HVAC field calculators. "
                    "Targets come from manufacturer documentation, not this tool.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("superheat", help="suction line temp - saturation temp")
    p.add_argument("--line-temp", type=float, required=True)
    p.add_argument("--sat-temp", type=float, required=True)

    p = sub.add_parser("subcooling", help="saturation temp - liquid line temp")
    p.add_argument("--sat-temp", type=float, required=True)
    p.add_argument("--line-temp", type=float, required=True)

    p = sub.add_parser("split", help="return air temp - supply air temp")
    p.add_argument("--return-temp", type=float, required=True)
    p.add_argument("--supply-temp", type=float, required=True)

    p = sub.add_parser("ohms", help="Ohm's law from any two values")
    p.add_argument("--volts", type=float)
    p.add_argument("--amps", type=float)
    p.add_argument("--ohms", type=float)
    p.add_argument("--watts", type=float)

    p = sub.add_parser("sensible", help="1.08 x CFM x delta-T (BTU/hr)")
    p.add_argument("--cfm", type=float, required=True)
    p.add_argument("--delta-t", type=float, required=True)

    p = sub.add_parser("total", help="4.5 x CFM x delta-enthalpy (BTU/hr)")
    p.add_argument("--cfm", type=float, required=True)
    p.add_argument("--delta-h", type=float, required=True)

    args = parser.parse_args(argv)

    if args.command == "superheat":
        result = calc.superheat(args.line_temp, args.sat_temp)
        print(f"Superheat = {args.line_temp} - {args.sat_temp} = {result:.1f} °F")
    elif args.command == "subcooling":
        result = calc.subcooling(args.sat_temp, args.line_temp)
        print(f"Subcooling = {args.sat_temp} - {args.line_temp} = {result:.1f} °F")
    elif args.command == "split":
        result = calc.temperature_split(args.return_temp, args.supply_temp)
        print(f"Temperature split = {args.return_temp} - {args.supply_temp} "
              f"= {result:.1f} °F")
    elif args.command == "ohms":
        r = calc.ohms_law(volts=args.volts, amps=args.amps,
                          ohms=args.ohms, watts=args.watts)
        print(f"Volts = {r['volts']:.2f} V, Amps = {r['amps']:.2f} A, "
              f"Resistance = {r['ohms']:.2f} Ω, Power = {r['watts']:.1f} W")
    elif args.command == "sensible":
        result = calc.sensible_heat(args.cfm, args.delta_t)
        print(f"Sensible heat = 1.08 x {args.cfm} x {args.delta_t} "
              f"= {result:,.0f} BTU/hr")
    elif args.command == "total":
        result = calc.total_heat(args.cfm, args.delta_h)
        print(f"Total heat = 4.5 x {args.cfm} x {args.delta_h} "
              f"= {result:,.0f} BTU/hr")


if __name__ == "__main__":
    main()
