class aerodynamics:

    def __init__(self, area, Cd):
        self.area = float(area)
        self.Cd = float(Cd)

    # Air density from the ISA model
    def air_density(self, h):
        T = 288.15 - 0.0065 * h
        return 1.225 * (T / 288.15) ** 4.2559

    def drag(self, v, h):
        rho = self.air_density(h)
        return 0.5 * rho * self.Cd * self.area * v * abs(v)