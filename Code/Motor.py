# Define the motor class and its methods - propellant mass, mdot (mass flow rate) and thr thrust the motor produces
# also define the methods to return the remaining mass of propellant and thrust

class motor:
    def __init__(self, propellant_mass, mdot, thrust):
        self.propellant_mass = float(propellant_mass)
        self.mdot = float(mdot)
        self.thrust = float(thrust)

    def remaining_mass(self, t):
        return max(0, self.propellant_mass - self.mdot * t) # This does not allow propellant mass to go below 0

    def thrust_at(self, t):
        if self.remaining_mass(t) > 0:
            return self.thrust
        return 0