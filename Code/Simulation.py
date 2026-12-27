from Motor import motor
from Rocket import rocket
from Aerodynamics import aerodynamics
import matplotlib.pyplot as plt

g = 9.81

def simulate(k_prop=1.0, k_thrust=1.0, k_cd=1.0, k_rho=1.0):
    # created inside, so every flight starts fresh on the pad
    # Uses the k multipliers found using a normal distribution to find the propellant mass, thrust, coefficient of drag and air density
    my_motor = motor(propellant_mass=0.0597 * k_prop,
                     mdot=0.0433 * k_thrust,
                     thrust=70 * k_thrust)
    aero = aerodynamics(area=0.0032, Cd=0.4)
    my_rocket = rocket(0, 0.001, 0.075, 0.262)

    times = []
    heights = []

    while True:
        m = my_rocket.mass(my_motor.remaining_mass(my_rocket.t))
        thrust = my_motor.thrust_at(my_rocket.t)
        drag = aero.drag(my_rocket.v, my_rocket.h) * k_cd * k_rho

        my_rocket.update_acceleration(thrust, drag, m, g)
        v_old = my_rocket.v
        my_rocket.update_velocity(my_rocket.acceleration)
        my_rocket.update_height(v_old)
        my_rocket.t += my_rocket.dt

        times.append(my_rocket.t)
        heights.append(my_rocket.h)

        if my_rocket.v < 0:    # past apogee
            break

        if my_rocket.t > 300:  # safety stop so it can never loop forever
            print("Stopped early: t =", my_rocket.t, "h =", my_rocket.h)
            break

    return max(heights), times, heights

# only runs if this file is run directly
if __name__ == "__main__":
    apogee, times, heights = simulate()
    print(f"Apogee at: {apogee:.2f}m or around {3.28084 * apogee:.2f}ft")

    plt.plot(times, heights)
    plt.xlabel("Time (s)")
    plt.ylabel("Altitude (m)")
    plt.title("Project Icarus Sim")
    plt.show()