# 🏙️ Digital Twin — Autonomous Fleet Simulation

<div align="center">

![Version](https://img.shields.io/badge/version-7.1-blue?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
![HTML5](https://img.shields.io/badge/HTML5-Canvas-orange?style=for-the-badge&logo=html5)
![Python](https://img.shields.io/badge/Python-3.10+-yellow?style=for-the-badge&logo=python)
![AI](https://img.shields.io/badge/AI-A*_Pathfinding-purple?style=for-the-badge)

**A real-time 2D city simulation of an autonomous electric taxi fleet, powered by A\* pathfinding and smart energy routing.**

[Features](#-features) · [Demo](#-demo) · [Quick Start](#-quick-start) · [Architecture](#-architecture) · [Documentation](#-documentation)

</div>

---

## 🎯 Overview

This project simulates a **Digital Twin** control system for a fleet of **12 autonomous electric taxis** operating in a procedurally generated 2D city. The system demonstrates:

- **Intelligent Routing** — Vehicles use A\* pathfinding to navigate the road network
- **Smart Energy Management** — AI selects the cheapest charging station based on distance + price
- **Passenger Simulation** — Animated customers appear, wait, board, and travel across the city
- **Real-Time Monitoring** — Live dashboard with fleet statistics, battery levels, and event logs

> 📚 Built as a technical demonstration for the **Autonomous E-Mobility Fleet & Digital Twin Integration** research proposal.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🏗️ **Procedural City** | 20×14 grid with buildings (residential, commercial, parks), roads, and intersections |
| 🚗 **12 Autonomous Taxis** | Rotating car sprites with headlights and taillights |
| 🧭 **A\* Pathfinding** | Vehicles follow roads precisely, making turns at intersections |
| 🔋 **Battery Monitoring** | Real-time SoC% displayed above each vehicle (Green ≥45%, Yellow ≥20%, Red <20%) |
| ⚡ **6 Charging Stations** | Competitive pricing (€0.30–€0.34) with smart cost-based selection |
| 🚶 **Animated Passengers** | Stick figures appear at pickup points, wave, and board taxis |
| ✈️ **Custom POI Graphics** | Airport with runway & tower, Stadium with oval arena |
| 📊 **Live Dashboard** | Sidebar with avg battery, trip counter, charging count, and event log |

---

## 🎬 Demo

Open `dashboard.html` in any modern browser to see the simulation in action:

- **Black taxis** ⚫ = Free/Available
- **White taxis** ⚪ = Occupied (carrying passenger)
- **Orange taxis** 🟠 = Recall mode (heading to charger)
- **Red taxis** 🔴 = Charging

---

## 🚀 Quick Start

### Browser Simulation (No Dependencies)

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/DigitalTwinFleet.git

# Open the dashboard
open dashboard.html
# or on Linux:
xdg-open dashboard.html
```

### Python Backend Simulation

```bash
# Run the terminal-based simulation
python3 digital_twin_simulation.py
```

> **Requirements:** Python 3.10+ (standard library only, no external dependencies)

---

## 🏛️ Architecture

```
┌─────────────────────────────────────────────────┐
│                  APPLICATION LAYER               │
│  Fleet Orchestrator · Energy Trading · Routing   │
├─────────────────────────────────────────────────┤
│                   DIGITAL LAYER                  │
│  Vehicle Shadows · Station Twins · A* Engine     │
├─────────────────────────────────────────────────┤
│                   NETWORK LAYER                  │
│  5G/V2X · MQTT Telemetry · DDS Real-Time         │
├─────────────────────────────────────────────────┤
│                  PHYSICAL LAYER                  │
│  AVs · Charging Stations · Sensors · Robotics    │
└─────────────────────────────────────────────────┘
```

### Decision Flow

```mermaid
graph LR
    A[Vehicle SoC < 19%] --> B{Has Passenger?}
    B -- Yes --> C[Finish Trip First]
    B -- No --> D[Calculate Station Scores]
    D --> E[Score = Distance × 0.5 + EnergyCost × 2.0]
    E --> F[Route to Cheapest Station via A*]
    F --> G[Charge to 98%]
    G --> H[Resume Service]
```

---

## 📂 Project Structure

```
DigitalTwinFleet/
├── dashboard.html              # 🏙️ Interactive 2D simulation (open in browser)
├── digital_twin_simulation.py  # 🐍 Python backend simulation
├── project_proposal.md         # 📄 Full research proposal
├── technical_design.md         # 🔧 Architecture & sequence diagrams
├── map.png                     # 🗺️ Reference map image
├── LICENSE                     # ⚖️ MIT License
└── README.md                   # 📖 This file
```

---

## 📄 Documentation

| Document | Content |
|----------|---------|
| [Project Proposal](project_proposal.md) | Executive summary, operational concept, AI strategies, business model |
| [Technical Design](technical_design.md) | Sequence diagrams, class design, protocol specifications |

---

## 🔧 Key Technologies

- **Frontend:** Vanilla HTML5 Canvas + JavaScript (zero dependencies)
- **Backend:** Python 3.10+ (standard library)
- **Pathfinding:** A\* (A-Star) weighted graph search
- **Optimization:** Multi-factor cost function (distance + energy price + station availability)
- **Protocols:** ISO 15118 (Plug & Charge), SAE J2954 (Wireless), 5G Network Slicing

---

## 📈 Simulation Parameters

| Parameter | Value |
|-----------|-------|
| Grid Size | 20 × 14 cells |
| Fleet Size | 12 vehicles |
| Charging Stations | 6 |
| Price Range | €0.30 – €0.34/kWh |
| Recall Threshold | 19% SoC |
| Charge Target | 98% SoC |
| Charge Speed | 0.5% per frame |

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## ⚖️ License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ❤️ for the future of autonomous mobility**

</div>
