# Model Rocket Flight Simulator

Simulates a model rocket from launch to landing. Every 0.01 seconds, the program adds up thrust, gravity and air drag, then updates the rocket's speed and height. It plots height and speed over the whole flight.

![Simulated flight of a model rocket](rocket_flight.png)

## Results with the default settings
- Highest point: 193.5 m at 6.7 s
- Top speed: 62.7 m/s
- Landing speed: 3.9 m/s
- Total flight time: 56.8 s

## How it works
1. **Forces.** Thrust pushes up while the motor burns. Gravity pulls down. Drag pushes against the motion: drag = 0.5 × air density × drag coefficient × area × speed².
2. **Newton's second law.** Acceleration = total force ÷ mass. The mass drops as the propellant burns.
3. **Euler integration.** The program uses the acceleration to update the speed, then uses the speed to update the height, one small step at a time.
4. **Parachute.** It opens at the highest point. Its large area raises drag, so the rocket falls at a slow, steady speed (terminal velocity).

## Default rocket
- Mass: 100 g without propellant, plus 12 g of propellant
- Motor: 5.5 N for 1.6 s (8.8 N·s total, a C-class motor)
- Body diameter: 25 mm
- Parachute diameter: 30 cm

## How to run it
1. Open [Google Colab](https://colab.research.google.com) and create a new notebook
2. Paste the code from `rocket_sim.py` into a cell
3. Press Run
4. Change the settings at the top of the code to test other rockets

## Limitations
- Thrust is constant. Real motors have a thrust curve that spikes at ignition.
- The rocket flies straight up, with no wind.
- Air density is fixed at its sea-level value.
- The parachute opens instantly at the top.

## Next steps
- Use a real motor's thrust curve
- Add wind and a launch angle
- Compare different motors on one chart
