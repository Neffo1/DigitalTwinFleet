import random
import time
import math

# --- Configuration ---
FLEET_SIZE = 5
STATION_COUNT = 3
SOC_THRESHOLD = 25.0  # % Increased slightly to be safe
SIMULATION_STEPS = 30
SLEEP_DELAY = 1  # Seconds between steps

# --- Utility Functions ---
def calculate_distance(pos1, pos2):
    """Euclidean distance for simplicity."""
    return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)

# --- Classes ---

class ChargingStation:
    def __init__(self, id, x, y, price_kwh, total_slots):
        self.id = id
        self.position = (x, y)
        self.price_kwh = price_kwh
        self.total_slots = total_slots
        self.occupied_slots = 0
        self.reserved_slots = 0

    @property
    def available_slots(self):
        return self.total_slots - self.occupied_slots - self.reserved_slots

    def reserve_slot(self):
        if self.available_slots > 0:
            self.reserved_slots += 1
            return True
        return False

    def occupy_slot(self):
        if self.reserved_slots > 0:
            self.reserved_slots -= 1
            self.occupied_slots += 1
        elif self.available_slots > 0:
            self.occupied_slots += 1

    def release_slot(self):
        if self.occupied_slots > 0:
            self.occupied_slots -= 1

    def __repr__(self):
        return f"[Station {self.id} | Pos: {self.position} | Price: {self.price_kwh}€ | Free: {self.available_slots}/{self.total_slots}]"


class AutonomousVehicle:
    def __init__(self, id):
        self.id = id
        self.position = (random.randint(0, 100), random.randint(0, 100))
        self.soc = random.uniform(20.0, 80.0)  # Varied start
        self.status = "IDLE"  # IDLE, MOVING_WITH_PAX, MOVING_EMPTY, CHARGING_ROUTED, CHARGING
        self.target_station = None
        self.has_passenger = False
        self.pax_destination = None

    def consume_energy(self):
        if "MOVING" in self.status:
            consumption = random.uniform(1.5, 3.5) # Heavier consumption when moving
            self.soc -= consumption
        elif self.status == "IDLE":
             self.soc -= 0.1 # Standby drain
        elif self.status == "CHARGING_ROUTED":
             self.soc -= 1.0 # Optimal driving to charger

    def charge(self):
        if self.status == "CHARGING":
            charge_rate = random.uniform(5.0, 10.0)
            self.soc += charge_rate
            if self.soc >= 95: # Charge to 95%
                self.soc = 95
                return True # Charged
        return False

    def move(self):
        # 1. Simulate Passenger Pickup/Dropoff
        if self.status == "IDLE" and self.soc > SOC_THRESHOLD:
            # Chance to pick up passenger
            if random.random() < 0.3:
                self.has_passenger = True
                self.status = "MOVING_WITH_PAX"
                self.pax_destination = (random.randint(0, 100), random.randint(0, 100))
                # print(f"🚖 Vehicle {self.id} picked up a passenger.")

        # 2. Move Logic
        if self.status == "MOVING_WITH_PAX":
            # Move towards destination
            self._move_towards(self.pax_destination)
            if calculate_distance(self.position, self.pax_destination) < 5:
                # Arrived
                self.has_passenger = False
                self.pax_destination = None
                self.status = "IDLE"
                # print(f"👋 Vehicle {self.id} dropped off passenger.")
        
        elif self.status == "MOVING_EMPTY":
            # Wandering waiting for request
             self.position = (
                self.position[0] + random.randint(-5, 5),
                self.position[1] + random.randint(-5, 5)
            )

        elif self.status == "CHARGING_ROUTED" and self.target_station:
            # Move towards station
            self._move_towards(self.target_station.position)
            if calculate_distance(self.position, self.target_station.position) < 5:
                self.position = self.target_station.position
                self.status = "ARRIVED_AT_CHARGER"

    def _move_towards(self, target_pos):
        dx = target_pos[0] - self.position[0]
        dy = target_pos[1] - self.position[1]
        dist = math.sqrt(dx*dx + dy*dy)
        if dist > 0:
            step = 6 # Speed
            self.position = (
                self.position[0] + (dx/dist)*step,
                self.position[1] + (dy/dist)*step
            )

    def __repr__(self):
        pax_icon = "👤" if self.has_passenger else "⬜"
        return f"[Veh {self.id} {pax_icon}| SoC:{self.soc:.0f}% | {self.status}]"


class DigitalTwinBrain:
    def __init__(self, stations, vehicles):
        self.stations = stations
        self.vehicles = vehicles

    def calculate_score(self, vehicle, station):
        # Optimization Function: COST PRIORITY
        dist = calculate_distance(vehicle.position, station.position)
        
        # New Weights based on User Request
        W_DIST = 1.0   # Distance matters less
        W_PRICE = 100.0 # Price matters A LOT (User: "al fornitore meno caro")
        
        # Price is 0.20 - 0.60. 
        # 0.20 * 100 = 20 score
        # 0.60 * 100 = 60 score. 40 points difference.
        # Distance: 100 units * 1 = 100 points.
        # If very far, distance might still outweigh price. Let's boost price weight more? 
        # Actually, let's normalize. 
        # Let's say we are willing to travel 50 units (half city) to save 0.20€.
        
        score = (dist * W_DIST) + (station.price_kwh * W_PRICE)
        
        if station.available_slots <= 0:
            score += 9999 # Penalty for full stations
            
        return score

    def orchestrate(self):
        print("\n--- Digital Twin Orchestration Cycle ---")
        for v in self.vehicles:
            
            # --- LOGIC UPDATE: CHECK PASSENGER FIRST ---
            if v.has_passenger:
                 if v.soc < SOC_THRESHOLD:
                     print(f"⚠️  DELAY RECALL: Vehicle {v.id} Low SoC ({v.soc:.0f}%) but has passenger. Finishing trip.")
                 continue # Skip routing logic if passenger on board

            # 1. Check SoC Alerts (Only if NO Passenger)
            if v.soc < SOC_THRESHOLD and v.status not in ["CHARGING_ROUTED", "CHARGING", "ARRIVED_AT_CHARGER"]:
                print(f"🚨 ALERT: Vehicle {v.id} Low SoC ({v.soc:.1f}%) & Empty. Suspending Service & Recalling...")
                
                # 2. Find Best Station (Cheapest)
                best_station = None
                best_score = float('inf')
                
                for s in self.stations:
                    score = self.calculate_score(v, s)
                    if score < best_score:
                        best_score = score
                        best_station = s
                
                # 3. Assign & Route
                if best_station and best_station.reserve_slot():
                    v.status = "CHARGING_ROUTED"
                    v.target_station = best_station
                    print(f"✅  ROUTING: Vehicle {v.id} -> Station {best_station.id} (Price: {best_station.price_kwh}€ | Dist: {calculate_distance(v.position, best_station.position):.0f})")
                else:
                    print(f"❌  CRITICAL: No stations available for Vehicle {v.id}!")

            # Handle Arrival & Charging (Same as before)
            if v.status == "ARRIVED_AT_CHARGER":
                print(f"🔌  DOCKING: Vehicle {v.id} connected at {v.target_station.id}.")
                v.target_station.occupy_slot()
                v.status = "CHARGING"

            if v.status == "CHARGING":
                is_full = v.charge()
                if is_full:
                    print(f"🟢  READY: Vehicle {v.id} fully charged. Resuming Service.")
                    v.target_station.release_slot()
                    v.target_station = None
                    v.status = "IDLE"

            # Simulation Physics
            v.consume_energy()
            v.move()


# --- Main Simulation Loop ---
if __name__ == "__main__":
    print("🚀 Initializing Digital Twin Simulation (v2 - Passenger Aware)...")
    
    # Initialize Infrastructure
    # Note: Solar Farm is CHEAP (0.20) but FAR (90,10) usually.
    # City Center is EXPENSIVE (0.60) but CENTRAL.
    stations = [
        ChargingStation(id="North_Hub", x=10, y=90, price_kwh=0.45, total_slots=2),
        ChargingStation(id="City_Center", x=50, y=50, price_kwh=0.60, total_slots=2),
        ChargingStation(id="Solar_Farm", x=90, y=10, price_kwh=0.20, total_slots=4) 
    ]
    
    fleet = [AutonomousVehicle(id=i) for i in range(FLEET_SIZE)]

    brain = DigitalTwinBrain(stations, fleet)

    # Force one vehicle to have low battery but a passenger to test logic
    fleet[0].soc = 15.0
    fleet[0].has_passenger = True
    fleet[0].status = "MOVING_WITH_PAX"
    fleet[0].pax_destination = (80, 80)
    print("🧪 TEST SETUP: Vehicle 0 set to 15% SoC WITH Passenger.")

    # Run Loop
    for step in range(SIMULATION_STEPS):
        print(f"\n[Time Step {step}]")
        brain.orchestrate()
        
        # for v in fleet: print(v) # Debug
            
        time.sleep(SLEEP_DELAY)

    print("\n🏁 Simulation Complete.")
