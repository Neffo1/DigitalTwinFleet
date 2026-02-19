# Project Proposal & Architecture Design: Autonomous E-Mobility Fleet & Digital Twin Integration

**Autore:** CTO (E-Mobility & Digital Twin Specialist) & Business Strategist  
**Data:** 19 Febbraio 2026  
**Stato:** Draft  

---

## 1. Executive Summary
Questa proposta delinea l'estensione dell'attuale infrastruttura Digital Twin per supportare una flotta di **Veicoli Autonomi (AV) Robotaxi/NCC (Livello 5 SAE)**. Il sistema integrato trasforma i veicoli da asset passivi a "nodi mobili attivi" dell'ecosistema energetico, sfruttando l'automazione completa per ottimizzare la ricarica, massimizzare il profitto tramite V2G (Vehicle-to-Grid) e garantire la continuità del servizio di mobilità tramite routing predittivo basato su AI.

---

## 2. Concept Operativo e Workflow (Concept of Operations)

Il ciclo di vita operativo di un singolo AV nel sistema Digital Twin segue un loop continuo di monitoraggio, decisione e azione.

### Workflow Passo-Passo:

1.  **In Servizio (Active Duty)**: 
    -   Il veicolo opera per il trasporto passeggeri.
    -   Invia telemetria in tempo reale (5G/V2X) al Digital Twin: Posizione, SoC (State of Charge), SOH (State of Health), Temperatura Batteria, Prossima Destinazione.
2.  **Monitoraggio e Trigger (DT Brain)**:
    -   Il Layer Applicativo del DT monitora costantemente lo stato della flotta.
    -   **Trigger di Ricarica**: Si attiva se:
        -   `SoC < Soglia Minima (es. 20%)`
        -   `Prezzo Energia < Soglia Convenienza` (Opportunistic Charging)
        -   `Domanda Rete Elettrica > Soglia Critica` (Richiesta V2G)
        -   `Previsione Domanda Passeggeri` indica un calo imminente (pausa strategica).
3.  **Ottimizzazione e Routing (Decision Making)**:
    -   L'algoritmo di routing seleziona la **Stazione di Ricarica Ottimale** basandosi su: distanza, disponibilità colonnine, potenza erogata, prezzo energia locale.
    -   Viene inviato un comando di "Recall" al veicolo con le coordinate della stazione e lo slot prenotato.
4.  **Approccio e Docking**:
    -   Il veicolo naviga autonomamente verso la stazione.
    -   All'arrivo, il sistema di gestione locale (Local Controller) guida il veicolo nello stallo preciso (cm-level accuracy) tramite UWB (Ultra-Wideband) o SLAM visivo.
5.  **Ricarica Automatizzata (Automated Charging)**:
    -   **Handshake**: Identificazione via tracciamento ottico/RFID.
    -   **Connessione**: Il sistema robotico (ACD) o la piastra wireless si connette.
    -   **Autenticazione**: ISO 15118 Plug & Charge (PnC) scambia certificati crittografici. Nessuna azione umana / App / RFID manuale.
    -   **Sessione**: Ricarica Smart (modulazione potenza) o V2G bidirezionale come richiesto dal DT.
6.  **Ritorno in Servizio**:
    -   Al raggiungimento del Target SoC, il connettore si stacca automaticamente.
    -   Il veicolo notifica il DT di essere "Ready" e riceve la prossima missione di trasporto.

---

## 3. Estensione dell'Architettura del Digital Twin

L'architettura originale a 4 layer viene espansa per includere la complessità dei nodi mobili.

### Layer 1: Fisico (Physical Layer + Mobile Nodes)
-   **Veicolo Autonomo**: Dotato di sensori LiDAR/Radar/Camere, ECU per guida autonoma, BMS avanzato.
-   **Interfaccia di Ricarica**: 
    -   Lato Infrastruttura: Braccio Robotico o Piastra Induttiva.
    -   Lato Veicolo: Presa CCS2 automatizzata o Receiver Pad.
-   **Edge Computing**: On-board Unit (OBU) per elaborazione locale dei dati critici (sicurezza, navigazione).

### Layer 2: Rete e Connettività (Network Layer)
-   **V2N (Vehicle-to-Network)**: Utilizzo di **5G Network Slicing** per garantire una banda dedicata a bassa latenza (URLLC) per i comandi critici di flotta e telemetria ad alta frequenza.
-   **Protocolli**: 
    -   MQTT o AMQP per la telemetria verso il Cloud DT.
    -   DDS (Data Distribution Service) per la comunicazione real-time tra veicoli (V2V) e infrastruttura locale (V2I).

### Layer 3: Digitale (Digital Layer)
-   **Modello dei Dati Esteso**:
    -   Nuova Entità: `ActiveMobileNode`.
    -   Proprietà: ID, Modello Batteria, Curva di Ricarica, Posizione (Lat/Long/Alt), Velocità, Degradazione Batteria.
    -   Relazioni: `ActiveMobileNode` --*is_charging_at*--> `ChargingStationNode`.
-   **Shadow State Synchronization**: Sincronizzazione bidirezionale. Il DT mantiene lo "Stato Desiderato" (es. Comando: vai a ricaricare) e il veicolo aggiorna lo "Stato Riportato" (es. Status: in movimento verso X).

### Layer 4: Applicativo (Application Layer)
-   **Fleet Orchestrator**: Modulo che gestisce l'assegnazione delle missioni e lo stato operativo.
-   **Energy Trading Agent**: Modulo che negozia con la rete elettrica (TSO/DSO) la vendita di energia dai veicoli (V2G) o l'acquisto a prezzi bassi.
-   **Integrazione Navigazione**: API dirette tra il sistema di navigazione del veicolo (es. Google Maps Platform / Mapbox / HD Maps proprietarie) e il DT per scambiare rotte e ETA.

---

## 4. Intelligenza Artificiale e Routing (Vehicle-to-DT)

Il cervello del sistema utilizza tecniche di **Reinforcement Learning (RL)** multi-agente.

### Modello di Apprendimento
-   **Agente**: Ogni veicolo (o il Fleet Manager centralizzato).
-   **Stato (Input)**:
    -   SoC attuale e autonomia residua.
    -   Posizione attuale.
    -   Heatmap della domanda passeggeri (storica e predittiva).
    -   Prezzi dell'energia zonal (LMP - Locational Marginal Pricing).
    -   Stato del traffico.
-   **Azioni**: {Continuare Servizio, Andare a Ricaricare (Fast), Andare a Ricaricare (Slow/V2G), Riposizionarsi}.
-   **Reward Function (Obiettivo)**: 
    -   Massimizzare: (Guadagno Corse + Guadagno V2G - Costo Ricarica - Costo Degradazione Batteria).
    -   Penalità: (Rimanere a terra, Tempi di attesa clienti lunghi, Distanza "a vuoto" percorsa).

### Predictive Positioning
Il DT non reagisce solo al SoC basso, ma **anticipa**:
-   *Scenario*: "Si prevede un picco di domanda in Centro alle 18:00".
-   *Azione*: Alle 16:30, il DT invia i veicoli con SoC al 60% a ricaricare parzialmente vicino al Centro (Top-up charging), in modo che alle 18:00 siano al 90% e posizionati strategicamente.

---

## 5. Hardware di Interfaccia: Ricarica Automatizzata

Poiché non c'è conducente, l'interazione fisica deve essere totalmente automatizzata. Proponiamo un approccio ibrido:

### A. Automated Connection Device (ACD) - Robotico
Per la ricarica ad alta potenza (HPC > 150kW):
-   **Soluzione**: Braccio robotico a 6 assi (o sistema cartesiano) integrato nella colonnina.
-   **Visore**: Telecamera AI per riconoscere lo sportello di ricarica e il pinout CCS2.
-   **Vantaggio**: Alta efficienza, velocità massima di ricarica. Compatibile con standard CCS2 esistenti con modifiche minime al veicolo.

### B. Wireless Power Transfer (WPT) - Induttivo
Per la ricarica opportunistica (es. nelle piazzole di attesa taxi):
-   **Soluzione**: Piastre a terra (Ground Assembly) e sotto il veicolo (Vehicle Assembly).
-   **Standard**: SAE J2954 (fino a 11kW o versioni high-power).
-   **Vantaggio**: Nessuna parte mobile, manutenzione zero, ricarica "invisibile" mentre il taxi attende il cliente.

### Protocollo Chiave: ISO 15118-20
Fondamentale per abilitare il **Plug & Charge (PnC)** e il **Bidirectional Power Transfer (BPT)**. Rimuove la necessità di carte RFID o app. L'autenticazione è basata su certificati digitali scambiati automaticamente alla connessione.

---

## 6. Modello di Business e Vantaggio Competitivo

Il vantaggio competitivo non risiede solo nel risparmio del costo del conducente, ma nella **gestione energetica attiva**.

### Tattiche di Profitto:
1.  **Arbitraggio Energetico**:
    -   Ricaricare la flotta di notte o quando c'è surplus di rinnovabili (prezzo basso/negativo).
    -   Usare l'energia immagazzinata per alimentare le corse durante i picchi di prezzo, evitando di ricaricare quando l'energia è costosa.
2.  **Servizi di Rete (V2G)**:
    -   Offrire servizi di **Regolazione di Frequenza** primaria/secondaria quando i veicoli sono fermi (es. ore notturne con bassa domanda mobilità).
    -   Il Digital Twin aggrega la capacità di batteria di 100 taxi (es. 100 * 75kWh = 7.5MWh teorici) per agire come una Centrale Elettrica Virtuale (VPP).
3.  **Massimizzazione Uptime**:
    -   L'uso di robot elimina i tempi morti umani e gli errori di connessione.
    -   La manutenzione predittiva basata sui dati del DT previene guasti bloccanti, garantendo che i veicoli siano su strada a generare fatturato per più ore all'anno.

### ROI Driver:
-   Riduzione OPEX (nessun autista, meno manutenzione reattiva).
-   Nuovi Revenue Stream (Vendita Energia V2G).
-   Efficienza Operativa (Routing ottimizzato riduce i km a vuoto "Deadhead miles").
