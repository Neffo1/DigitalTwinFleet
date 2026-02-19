# Technical Design: Autonomous Fleet & Digital Twin Integration

## 1. Sequence Diagram: "Recall & Charge" Workflow

Questo diagramma illustra il flusso di interazione tra il Veicolo Autonomo (AV), il Digital Twin (DT) Brain e la Stazione di Ricarica (CS).

```mermaid
sequenceDiagram
    autonumber
    participant AV as Autonomous Vehicle (Physical)
    participant V_Twin as AV Digital Twin (Shadow)
    participant DT_Brain as DT Orchestrator (AI)
    participant CS_Twin as Charging Station Twin
    participant CS as Charging Station (Physical)

    Note over AV, DT_Brain: Phase 1: Monitoring
    AV->>V_Twin: Telemetry (SoC=18%, Lat/Long) [5G/MQTT]
    V_Twin->>DT_Brain: Update State (SoC Alert < 20%)
    
    Note over DT_Brain: Phase 2: Decision Making
    DT_Brain->>DT_Brain: Trigger: Critical SoC
    DT_Brain->>CS_Twin: Query Available Slots & Energy Price
    CS_Twin-->>DT_Brain: List: [St_A: Free, 0.15€/kWh], [St_B: Busy]
    DT_Brain->>DT_Brain: Execute Optimization Algorithm
    DT_Brain->>V_Twin: Assign Mission: Charge at St_A
    
    Note over DT_Brain, AV: Phase 3: Action & Negotiation
    V_Twin->>AV: Command: Navigate to St_A (Recall)
    DT_Brain->>CS_Twin: Reserve Slot #3 for AV_123
    CS_Twin->>CS: Lock Slot #3 (Prepare Robotics)
    
    Note over AV, CS: Phase 4: Docking & Charging
    AV->>CS: Arrive & Align (UWB/Visual)
    CS->>AV: Handshake (ISO 15118 PnC)
    CS->>CS: Deploy Robotic Arm / Activate Wireless Pad
    CS->>AV: Start Energy Transfer
    
    loop During Charging
        CS->>CS_Twin: Real-time Power Data
        AV->>V_Twin: Real-time SoC Update
    end
    
    Note over AV, DT_Brain: Phase 5: Return to Service
    AV->>CS: Target SoC Reached (80%)
    CS->>CS: Retract Arm / Stop Wireless
    CS->>DT_Brain: Session Complete (Cost Calculated)
    DT_Brain->>V_Twin: Update Status: READY
    V_Twin->>AV: New Mission: Pickup Passenger @ Zone B
```

## 2. Python Simulation Logic (`digital_twin_simulation.py`)

Lo script di simulazione implementerà le seguenti classi logiche:

-   **`AutonomousVehicle`**: Simula il movimento e il consumo della batteria.
-   **`ChargingStation`**: Gestisce gli slot di ricarica e il prezzo dinamico dell'energia.
-   **`calcola_distanza`**: Funzione di utilità (formula di Haversine semplificata o Euclidea).
-   **`DigitalTwinBrain`**:
    -   Monitora l'intera flotta.
    -   Quando un veicolo scende sotto la soglia di SoC, calcola uno **Score** per ogni stazione: `Score = w1 * Distanza + w2 * Prezzo + w3 * Attesa`.
    -   Assegna il veicolo alla stazione con lo Score migliore (più basso).
