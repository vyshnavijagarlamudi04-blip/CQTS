import pandas as pd
import random

random.seed(42)

# -----------------------------
# Number of Devices
# -----------------------------
NUM_DEVICES = 500

applications = [
    "Healthcare",
    "Banking",
    "Navigation",
    "Surveillance",
    "Smart Factory",
    "Video Streaming"
]

device_types = [
    "Smartphone",
    "Smart Watch",
    "Industrial IoT",
    "Vehicle",
    "Drone",
    "Medical Sensor"
]

data = []

for i in range(NUM_DEVICES):

    app = random.choice(applications)
    device = random.choice(device_types)

    # -------------------------------------------------
    # Generate realistic values based on application
    # -------------------------------------------------

    if app == "Healthcare":

        reputation = round(random.uniform(0.88,0.97),2)
        behaviour = round(random.uniform(0.80,0.95),2)
        history = round(random.uniform(0.85,0.98),2)
        integrity = round(random.uniform(0.90,1.00),2)
        reliability = round(random.uniform(0.90,1.00),2)

        app_sensitivity = round(random.uniform(0.85,1.00),2)
        threat_probability = round(random.uniform(0.45,0.70),2)
        vulnerability = round(random.uniform(0.30,0.55),2)
        network_threat = round(random.uniform(0.40,0.65),2)
        quantum_risk = round(random.uniform(0.55,0.75),2)

    elif app == "Banking":

        reputation = round(random.uniform(0.90,0.98),2)
        behaviour = round(random.uniform(0.80,0.95),2)
        history = round(random.uniform(0.85,0.98),2)
        integrity = round(random.uniform(0.95,1.00),2)
        reliability = round(random.uniform(0.88,0.98),2)

        app_sensitivity = round(random.uniform(0.90,1.00),2)
        threat_probability = round(random.uniform(0.55,0.80),2)
        vulnerability = round(random.uniform(0.35,0.60),2)
        network_threat = round(random.uniform(0.45,0.70),2)
        quantum_risk = round(random.uniform(0.60,0.85),2)

    elif app == "Navigation":

        reputation = round(random.uniform(0.70,0.90),2)
        behaviour = round(random.uniform(0.70,0.90),2)
        history = round(random.uniform(0.70,0.90),2)
        integrity = round(random.uniform(0.70,0.90),2)
        reliability = round(random.uniform(0.75,0.92),2)

        app_sensitivity = round(random.uniform(0.45,0.70),2)
        threat_probability = round(random.uniform(0.35,0.60),2)
        vulnerability = round(random.uniform(0.30,0.55),2)
        network_threat = round(random.uniform(0.30,0.55),2)
        quantum_risk = round(random.uniform(0.40,0.65),2)

    elif app == "Surveillance":

        reputation = round(random.uniform(0.75,0.92),2)
        behaviour = round(random.uniform(0.70,0.90),2)
        history = round(random.uniform(0.75,0.92),2)
        integrity = round(random.uniform(0.75,0.95),2)
        reliability = round(random.uniform(0.80,0.95),2)

        app_sensitivity = round(random.uniform(0.65,0.90),2)
        threat_probability = round(random.uniform(0.45,0.75),2)
        vulnerability = round(random.uniform(0.35,0.65),2)
        network_threat = round(random.uniform(0.40,0.70),2)
        quantum_risk = round(random.uniform(0.50,0.75),2)

    elif app == "Smart Factory":

        reputation = round(random.uniform(0.80,0.95),2)
        behaviour = round(random.uniform(0.75,0.92),2)
        history = round(random.uniform(0.80,0.95),2)
        integrity = round(random.uniform(0.80,0.96),2)
        reliability = round(random.uniform(0.85,0.98),2)

        app_sensitivity = round(random.uniform(0.70,0.90),2)
        threat_probability = round(random.uniform(0.45,0.70),2)
        vulnerability = round(random.uniform(0.35,0.60),2)
        network_threat = round(random.uniform(0.40,0.65),2)
        quantum_risk = round(random.uniform(0.45,0.70),2)

    else:   # Video Streaming

        reputation = round(random.uniform(0.60,0.85),2)
        behaviour = round(random.uniform(0.65,0.85),2)
        history = round(random.uniform(0.65,0.85),2)
        integrity = round(random.uniform(0.60,0.85),2)
        reliability = round(random.uniform(0.65,0.85),2)

        app_sensitivity = round(random.uniform(0.20,0.45),2)
        threat_probability = round(random.uniform(0.20,0.45),2)
        vulnerability = round(random.uniform(0.20,0.40),2)
        network_threat = round(random.uniform(0.20,0.40),2)
        quantum_risk = round(random.uniform(0.20,0.45),2)

    data.append([

        f"D{i+1:03d}",
        device,
        app,

        reputation,
        behaviour,
        history,
        integrity,
        reliability,

        app_sensitivity,
        threat_probability,
        vulnerability,
        network_threat,
        quantum_risk

    ])

columns=[

"DeviceID",
"DeviceType",
"Application",

"DeviceReputation",
"Behaviour",
"HistoricalInteraction",
"SoftwareIntegrity",
"Reliability",

"ApplicationSensitivity",
"ThreatProbability",
"VulnerabilityLevel",
"NetworkThreatLevel",
"QuantumAttackRisk"

]

df=pd.DataFrame(data,columns=columns)

df.to_csv("data/devices.csv",index=False)

print("\n========== DATASET GENERATED ==========\n")

print(df.head())

print("\n-----------------------------------")
print("Total Devices :",len(df))
print("-----------------------------------")

print("\nApplication Distribution\n")

print(df["Application"].value_counts())

print("\ndevices.csv saved successfully.")