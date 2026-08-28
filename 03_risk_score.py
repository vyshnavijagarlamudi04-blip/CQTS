import pandas as pd

# -------------------------------------------------
# Read Trust Dataset
# -------------------------------------------------

df = pd.read_csv("data/trust.csv")

# -------------------------------------------------
# Risk Score Formula
#
# R = 0.25AS + 0.20TP + 0.20VL + 0.15NTL + 0.20QAR
# -------------------------------------------------

alpha = 0.25
beta = 0.20
gamma = 0.20
delta = 0.15
epsilon = 0.20

df["RiskScore"] = (

    alpha * df["ApplicationSensitivity"]

    + beta * df["ThreatProbability"]

    + gamma * df["VulnerabilityLevel"]

    + delta * df["NetworkThreatLevel"]

    + epsilon * df["QuantumAttackRisk"]

)

df["RiskScore"] = df["RiskScore"].round(3)

# -------------------------------------------------
# Risk Level
# -------------------------------------------------

risk_levels = []

for score in df["RiskScore"]:

    if score >= 0.70:
        risk_levels.append("High")

    elif score >= 0.45:
        risk_levels.append("Medium")

    else:
        risk_levels.append("Low")

df["RiskLevel"] = risk_levels

# -------------------------------------------------
# Save Dataset
# -------------------------------------------------

df.to_csv("data/risk.csv", index=False)

# -------------------------------------------------
# Results
# -------------------------------------------------

print("\n========== RISK SCORE GENERATED ==========\n")

print(df[[
    "DeviceID",
    "Application",
    "RiskScore",
    "RiskLevel"
]].head())

print("\n-------------------------------------")
print("Average Risk :", round(df["RiskScore"].mean(), 3))
print("Maximum Risk :", round(df["RiskScore"].max(), 3))
print("Minimum Risk :", round(df["RiskScore"].min(), 3))
print("-------------------------------------")

print("\nRisk Level Distribution\n")

print(df["RiskLevel"].value_counts())

print("\nrisk.csv saved successfully.")