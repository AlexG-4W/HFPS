# Minimalist Hardware Overlay (NVIDIA)

A high-contrast, lightweight performance overlay for Windows, specifically optimized for NVIDIA laptops and desktops. It provides real-time monitoring of GPU metrics with a sleek, industrial-style interface that stays on top of your games.

![scr1](https://github.com/user-attachments/assets/58718de4-ea52-442e-b361-a981cc57653f)

## Features
- **GPU Utilization:** Real-time load percentage.
- **Temperature Monitoring:** Current and peak (MAX) temperature tracking.
- **VRAM Usage:** Detailed "Used / Total" memory display.
- **High-Contrast Design:** Matrix-green and Industrial-orange on a solid black background for maximum legibility.
- **Zero Distraction:** Runs silently in the background with no console windows popping up.
- **Customizable:** Drag and drop the overlay anywhere on your screen. Settings are persistent.

## Requirements
- **OS:** Windows 10 or 11.
- **Hardware:** NVIDIA GPU with latest drivers installed.
- **Software:** Python 3.10+ installed.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   cd YOUR_REPO_NAME
   ```

2. **Install dependencies:**
   ```bash
   pip install psutil gputil
   ```
   *Note: Ensure `nvidia-smi` is accessible in your system PATH (included with standard NVIDIA drivers).*

3. **Run the application:**
   - Double-click `Run_Monitor.bat` 
   - OR run manually: `python fps_monitor/monitor.py`

## Usage
- **Move:** Left-click and drag the overlay.
- **Close:** Right-click anywhere on the overlay to exit.
- **Game Mode:** For best results, run your games in **Borderless Windowed** mode.

## Technical Details
This tool uses `nvidia-smi` queries for the most reliable data capture on modern Windows DCH drivers, bypassing common NVML shared library issues found on laptops.

## License
MIT License. Free for personal and commercial use.
