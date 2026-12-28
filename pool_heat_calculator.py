"""Open pool-heating and turnover calculator.

Physics baseline only: heating 1 m3 of water by 1 K requires
1000 kg * 4.186 kJ/(kg*K) / 3600 = 1.1628 kWh of thermal energy.
Heat losses, climate and equipment part-load behaviour are excluded;
see the method note in the companion dataset.

Published by the iGarden team at Fairland Group (https://www.igarden.ai).
MIT License.
"""

KWH_PER_M3_K = 1000 * 4.186 / 3600  # 1.1628


def thermal_kwh(volume_m3: float, delta_t_k: float) -> float:
    """Thermal energy to raise pool temperature, before losses."""
    if volume_m3 <= 0 or delta_t_k < 0:
        raise ValueError("volume must be > 0 and delta_t >= 0")
    return volume_m3 * KWH_PER_M3_K * delta_t_k


def electricity_kwh(volume_m3: float, delta_t_k: float, cop: float) -> float:
    """Electricity for a heat pump at the given COP (scenario input)."""
    if cop <= 0:
        raise ValueError("COP must be > 0")
    return thermal_kwh(volume_m3, delta_t_k) / cop


def turnover_flow_m3h(volume_m3: float, hours: float) -> float:
    """Flow rate needed to circulate one pool volume in `hours`."""
    if volume_m3 <= 0 or hours <= 0:
        raise ValueError("volume and hours must be > 0")
    return volume_m3 / hours


if __name__ == "__main__":
    v, dt = 50, 5
    print(f"{v} m3, +{dt} K: thermal {thermal_kwh(v, dt):.1f} kWh")
    for cop in (3, 5, 8):
        print(f"  COP {cop}: electricity {electricity_kwh(v, dt, cop):.1f} kWh")
    print(f"6 h turnover flow for {v} m3: {turnover_flow_m3h(v, 6):.2f} m3/h")
