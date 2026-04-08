# Interactive Physics Simulations

## Overview

This repository contains two computational demonstrations of fundamental physical phenomena: the polarization of electromagnetic waves through Malus's Law, and the dynamic equilibrium in magnetic levitation systems. These simulations provide interactive visualizations that illustrate the mathematical relationships governing these classical physics principles.

## Malus's Law: Polarization of Light

### Theoretical Foundation

Malus's Law, formulated by Étienne-Louis Malus in 1809, describes the intensity of linearly polarized light passing through a polarizing filter. When polarized light encounters an analyzer oriented at an angle θ relative to the polarization direction, the transmitted intensity follows the relationship:

**I = I₀ cos²(θ)**

where I₀ represents the incident light intensity and θ is the angle between the transmission axes of the polarizer and analyzer.

### Physical Significance

This phenomenon demonstrates the transverse nature of electromagnetic waves and the vector properties of light. The cos²(θ) dependence arises from the projection of the electric field vector onto the analyzer's transmission axis. At θ = 0°, maximum transmission occurs (I = I₀), while at θ = 90°, complete extinction is observed (I = 0), a condition known as crossed polarizers.

### Simulation Features

The `malus_simulation.py` implementation provides an interactive environment where the analyzer angle can be continuously varied. The visualization includes a graphical representation of intensity as a function of angle, demonstrating the characteristic cosine-squared relationship across the full angular range from 0° to 180°.

## Magnetic Levitation: Force Equilibrium Dynamics

### Theoretical Foundation

Magnetic levitation represents a dynamic equilibrium between magnetic repulsion and gravitational attraction. The system is governed by the balance of forces:

**F_magnetic - F_gravity = ma**

The magnetic force exhibits an inverse-square relationship with distance:

**F_magnetic ∝ k/z²**

where k represents the magnetic field strength and z is the vertical displacement from the magnetic source. The gravitational force follows Newton's law:

**F_gravity = mg**

where m is the object's mass and g is the gravitational acceleration (9.81 m/s²).

### Physical Significance

At equilibrium, when the net force equals zero, the object achieves stable levitation at a height where magnetic repulsion precisely counterbalances gravitational attraction. Perturbations from this equilibrium position result in restoring forces that demonstrate the system's stability characteristics. The inverse-square dependence of magnetic force creates a nonlinear system with rich dynamical behavior.

### Simulation Features

The `maglev_simulation.py` implementation employs numerical integration to solve the equations of motion in real time. The simulation allows parametric variation of both magnetic field strength and object mass, enabling observation of how these parameters influence equilibrium height and system dynamics. The temporal evolution demonstrates concepts of mechanical equilibrium, oscillatory motion, and energy dissipation.

## Mathematical Implementation

Both simulations utilize numerical methods implemented through Python's scientific computing libraries. The Malus simulation employs direct evaluation of the analytical expression, while the magnetic levitation simulation uses finite-difference time-stepping (Euler method) with a temporal resolution of 0.02 seconds to integrate the equations of motion. The visualizations are rendered using Matplotlib's interactive capabilities, providing real-time graphical feedback as parameters are adjusted.
