# PMSM Field Oriented Control (FOC) in Simulink

## Project Overview
This repository contains a MATLAB/Simulink implementation of a Field Oriented Control (FOC) strategy for a Permanent Magnet Synchronous Motor (PMSM). The primary objective of this model is to achieve precise closed-loop speed regulation, allowing the motor to accurately track dynamic reference speeds. 

## Control Architecture
The simulation utilizes a standard cascaded control structure typical in electric vehicle and industrial motor drives:
*   **Outer Loop (Speed Control):** A Proportional-Integral (PI) controller that processes the speed error and generates the reference torque/quadrature-axis current ($I_q^*$).
*   **Inner Loop (Current Control):** Two PI controllers for regulating the direct-axis ($I_d$) and quadrature-axis ($I_q$) currents. For Maximum Torque Per Ampere (MTPA) operation in a surface-mounted PMSM, $I_d^*$ is typically set to zero.
*   **Transformations:** Clarke and Park transformations are implemented to convert three-phase stationary reference frame variables into the rotating $d-q$ synchronous frame, simplifying the AC control problem to a DC-like system.
*   **Modulation:** Space Vector Pulse Width Modulation (SVPWM) is used to generate the necessary gating signals for the three-phase inverter.

## Prerequisites
*   MATLAB (Specify your version, e.g., R2023a or newer)
*   Simulink
*   Simscape / Motor Control Blockset (if you used specific toolboxes)

## How to Run the Simulation
1. Clone this repository to your local machine.
2. Open MATLAB and navigate to the repository folder.
3. Open the `FOCPMSM_Model.slx` file.
4. Open and import all data from `FOCPMSM_Workspace.mat` to load motor parameters and sample time into the workspace.
5. Click **Run** in Simulink to execute the simulation.
6. Open the Scopes to observe the rotor speed tracking, three-phase stator currents, and electromagnetic torque.

## Key Results
The simulation demonstrates accurate closed-loop speed regulation. The control system successfully tracks a dynamic reference speed profile, smoothly transitioning from 0 RPM, accelerating to 1000 RPM, and executing a full reversal to -1000 RPM.
<img width="1916" height="987" alt="Screenshot 2026-07-06 155932" src="https://github.com/user-attachments/assets/4d38121b-9b9e-437c-a1e1-cd1ee7728417" />

