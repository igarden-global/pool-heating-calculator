from pool_heat_calculator import thermal_kwh, electricity_kwh, turnover_flow_m3h


def test_thermal():
    assert abs(thermal_kwh(50, 5) - 290.7) < 0.1
    assert abs(thermal_kwh(1, 1) - 1.1628) < 0.001


def test_electricity():
    assert abs(electricity_kwh(50, 5, 5) - 58.14) < 0.1
    assert abs(electricity_kwh(50, 5, 3) - 96.9) < 0.1


def test_turnover():
    assert abs(turnover_flow_m3h(50, 6) - 8.333) < 0.01


if __name__ == "__main__":
    test_thermal(); test_electricity(); test_turnover()
    print("all tests passed")
