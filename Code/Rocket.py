class rocket:
    def __init__(self, t, dt, pl_mass, airframe_mass):

        # Initial conditions
        self.t = float(t)
        self.dt = float(dt)
        self.pl_mass = float(pl_mass)
        self.airframe_mass = float(airframe_mass)

        # Initial flight conditions
        self.v = 0
        self.h = 0
        self.acceleration = 0

#   Update velocity
    def update_velocity(self, acceleration):
        self.v = self.v + acceleration * self.dt

#   Update Altitude using an average of the old and new velocity
    def update_height(self, v_old):
        self.h = self.h + ((v_old + self.v) / 2) * self.dt

#   Update Acceleration using Newton's Second law
    def update_acceleration(self, thrust, drag, mass, g):
        self.acceleration = (thrust - drag - mass * g) / mass

        # on the pad, ground stops the rocket sinking
        if self.h <= 0 and self.acceleration < 0: # if altitude is negative and accelrating towards ground (falling)
                    self.acceleration = 0 # set acceleration to be 0

#   Recalculate total rocket mass 
    def mass(self, propellant_mass):
        return self.airframe_mass + self.pl_mass + propellant_mass