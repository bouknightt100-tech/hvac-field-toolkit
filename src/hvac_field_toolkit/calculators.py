"""Field calculators.

Every function takes readings measured by the technician and returns the
result of a standard formula. No manufacturer target values are embedded:
targets for a specific unit come from that unit's documentation.
"""


def superheat(suction_line_temp_f: float, saturation_temp_f: float) -> float:
    """Superheat (°F) = suction line temperature − saturation temperature.

    Saturation temperature comes from the suction pressure via a PT chart
    for the refrigerant in the system.
    """
    return suction_line_temp_f - saturation_temp_f


def subcooling(saturation_temp_f: float, liquid_line_temp_f: float) -> float:
    """Subcooling (°F) = saturation temperature − liquid line temperature.

    Saturation temperature comes from the liquid pressure via a PT chart
    for the refrigerant in the system.
    """
    return saturation_temp_f - liquid_line_temp_f


def temperature_split(return_air_temp_f: float, supply_air_temp_f: float) -> float:
    """Temperature split (°F) = return air temperature − supply air temperature."""
    return return_air_temp_f - supply_air_temp_f


def ohms_law(volts=None, amps=None, ohms=None, watts=None):
    """Solve Ohm's law / power from any two known values.

    Returns a dict with all four quantities: volts, amps, ohms, watts.
    Raises ValueError unless exactly two values are provided.
    """
    known = {k: v for k, v in
             {"volts": volts, "amps": amps, "ohms": ohms, "watts": watts}.items()
             if v is not None}
    if len(known) != 2:
        raise ValueError("Provide exactly two of: volts, amps, ohms, watts.")

    v, i, r, p = volts, amps, ohms, watts
    if v is not None and i is not None:
        r = v / i
        p = v * i
    elif v is not None and r is not None:
        i = v / r
        p = v * i
    elif v is not None and p is not None:
        i = p / v
        r = v / i
    elif i is not None and r is not None:
        v = i * r
        p = v * i
    elif i is not None and p is not None:
        v = p / i
        r = v / i
    elif r is not None and p is not None:
        i = (p / r) ** 0.5
        v = i * r
    return {"volts": v, "amps": i, "ohms": r, "watts": p}


def sensible_heat(cfm: float, delta_t_f: float) -> float:
    """Sensible heat (BTU/hr) = 1.08 × CFM × ΔT for standard air."""
    return 1.08 * cfm * delta_t_f


def total_heat(cfm: float, delta_enthalpy: float) -> float:
    """Total heat (BTU/hr) = 4.5 × CFM × Δh for standard air.

    Enthalpy values come from a psychrometric chart or instrument.
    """
    return 4.5 * cfm * delta_enthalpy
