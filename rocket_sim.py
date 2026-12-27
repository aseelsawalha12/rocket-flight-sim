"""
Model Rocket Flight Simulator
Simulates a model rocket from launch to landing, one small time step at a time.
Forces: motor thrust, gravity, air drag. A parachute opens at the highest point.

Method: Euler integration (update speed and height every 0.01 seconds)
"""

import math
import matplotlib.pyplot as plt

# ---------- Step 1: rocket settings ----------
DRY_MASS = 0.100          # kg, rocket without propellant
PROPELLANT_MASS = 0.012   # kg, burned during the motor burn
THRUST = 5.5              # N, average motor thrust
BURN_TIME = 1.6           # s, how long the motor fires
# Total impulse = 5.5 N x 1.6 s = 8.8 N·s, which is a C-class motor (5 to 10 N·s)

BODY_DIAMETER = 0.025     # m
BODY_CD = 0.75            # drag coefficient of the rocket body
CHUTE_DIAMETER = 0.30     # m
CHUTE_CD = 1.5            # drag coefficient of the parachute

G = 9.81                  # m/s², gravity
AIR_DENSITY = 1.225       # kg/m³, air at sea level
DT = 0.01                 # s, time step

# ---------- Step 2: helper functions ----------
def area(diameter):
    """Cross-section area of a circle."""
    return math.pi * (diameter / 2) ** 2

def mass_at(t):
    """Mass goes down while propellant burns, then stays the same."""
    if t < BURN_TIME:
        return DRY_MASS + PROPELLANT_MASS * (1 - t / BURN_TIME)
    return DRY_MASS

def thrust_at(t):
    return THRUST if t < BURN_TIME else 0.0

def drag_force(v, cd, a):
    """Drag always pushes against the direction of motion."""
    force = 0.5 * AIR_DENSITY * cd * a * v ** 2
    return -force if v > 0 else force

# ---------- Step 3: run the simulation ----------
def simulate():
    t, h, v = 0.0, 0.0, 0.0
    chute_open = False
    times, heights, speeds = [], [], []

    while True:
        m = mass_at(t)

        # Parachute opens when the rocket stops going up
        if not chute_open and t > BURN_TIME and v <= 0:
            chute_open = True
            apogee_time, apogee_height = t, h

        if chute_open:
            drag = drag_force(v, CHUTE_CD, area(CHUTE_DIAMETER))
        else:
            drag = drag_force(v, BODY_CD, area(BODY_DIAMETER))

        # Newton's second law: a = F / m
        net_force = thrust_at(t) - m * G + drag
        a = net_force / m

        # Euler step: update speed, then height
        v = v + a * DT
        h = h + v * DT
        t = t + DT

        times.append(t)
        heights.append(h)
        speeds.append(v)

        if h <= 0 and t > BURN_TIME:   # landed
            break

    return times, heights, speeds, apogee_time, apogee_height

# ---------- Step 4: report and plot ----------
def main():
    times, heights, speeds, apogee_time, apogee_height = simulate()

    print(f"Highest point:   {apogee_height:6.1f} m at {apogee_time:.1f} s")
    print(f"Top speed:       {max(speeds):6.1f} m/s")
    print(f"Landing speed:   {abs(speeds[-1]):6.1f} m/s")
    print(f"Total flight:    {times[-1]:6.1f} s")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

    ax1.plot(times, heights)
    ax1.axvline(BURN_TIME, color="red", linestyle="--", label="Motor burns out")
    ax1.axvline(apogee_time, color="green", linestyle="--", label="Parachute opens")
    ax1.set_ylabel("Height (m)")
    ax1.set_title("Model rocket flight")
    ax1.legend()

    ax2.plot(times, speeds, color="orange")
    ax2.axhline(0, color="gray", linewidth=0.8)
    ax2.set_ylabel("Speed (m/s, up is +)")
    ax2.set_xlabel("Time (s)")

    plt.tight_layout()
    plt.savefig("rocket_flight.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    main()
