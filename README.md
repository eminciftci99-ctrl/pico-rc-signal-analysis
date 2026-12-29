# Raspberry Pi Pico - RC Circuit Signal Analysis

A hardware-software mini project to measure and visualize the step response of a first-order RC low-pass filter using a **Raspberry Pi Pico (RP2040)** and **MicroPython**. Built to reinforce theoretical concepts from *Signale und Systeme (Signals and Systems)* such as time constant ($\tau = RC$) and BIBO stability.

## Hardware Setup
- **Microcontroller:** Raspberry Pi Pico (RP2040)
- **Components:** 1x Resistor ($R$), 1x Electrolytic Capacitor ($C$), Breadboard, Jumper wires
- **Wiring:**
  - `GP16` $\rightarrow$ Resistor $\rightarrow$ Capacitor `(+)` / `GP26 (ADC0)`
  - Capacitor `(-)` $\rightarrow$ `GND`

## How to Run
1. Flash MicroPython firmware onto the Raspberry Pi Pico.
2. Open `step_response.py` in **Thonny IDE**.
3. Enable **View $\rightarrow$ Plotter** to observe the charging curve ($1 - e^{-t/\tau}$) in real time.
4. Run the script (`F5`).
