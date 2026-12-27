
# Rocket Flight Monte Carlo Simulation

## Overview

A self-directed Python project developed to simulate rocket flight performance using numerical modelling and Monte Carlo methods.

The objective was to estimate the probability of achieving a target apogee of 2,000 ft (UKSEDS National Rocketry Championship).

## Methodology

- Developed a numerical flight model using Newton's second law.
- Incorporated thrust, changing vehicle mass, gravitational acceleration and aerodynamic drag.
- Implemented Monte Carlo simulations to investigate the effects of varying flight parameters.
- Analysed the resulting apogee distributions to estimate the probability of reaching the target altitude.

## Results

### Apogee Distribution

![Apogee Distribution](Results/apogee_distribution.png)

### Flight Trajectories

![Flight Trajectories](Results/flight_trajectories.png)

### Success Probability

Mean: 675.4m or 2215.9ft
Below 610 m (2000 ft): 4.9%
Above 700 m (2300 ft): 26.6%
68.5% within range

## Technologies

- Python
- NumPy
- Matplotlib
- Random

## Future Development

- Refine the aerodynamic model.
- Investigate sensitivity to individual flight parameters.
- Improve atmospheric modelling and flight performance predictions.
