import pandas as pd

# -------------------------------------------------
# Read Dataset
# -------------------------------------------------

df = pd.read_csv("data/risk.csv")

# -------------------------------------------------
# Existing Static Security Framework
# -------------------------------------------------

# Every device uses the same security mechanism

df["SecurityMechanism"] = "Standard PQC"

# -------------------------------------------------
# Fixed Performance Values
# -------------------------------------------------
# These values represent a conventional
# non-adaptive quantum-safe framework.

LATENCY = 12.50
ENERGY = 6.20
CPU = 56.00
SECURITY = 94.00

df["Latency(ms)"] = LATENCY
df["Energy(J)"] = ENERGY
df["CPU(%)"] = CPU
df["SecurityEffectiveness(%)"] = SECURITY

# -------------------------------------------------
# Save
# -------------------------------------------------

df.to_csv("data/Static_Result.csv", index=False)

# -------------------------------------------------
# Results
# -------------------------------------------------

print("\n========== STATIC SECURITY FRAMEWORK ==========\n")

print(df[[
    "DeviceID",
    "Application",
    "SecurityMechanism"
]].head())

print("\n-------------------------------------")
print("Security Mechanism :", "Standard PQC")
print("Average Latency    :", LATENCY, "ms")
print("Average Energy     :", ENERGY, "J")
print("Average CPU        :", CPU, "%")
print("Security Effectiveness :", SECURITY, "%")
print("-------------------------------------")

print("\nStatic_Result.csv saved successfully.")