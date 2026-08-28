import pandas as pd

# -------------------------------------------------
# Read Risk Dataset
# -------------------------------------------------

df = pd.read_csv("data/risk.csv")

# -------------------------------------------------
# Context Score Calculation
#
# CS = (Trust Score + (1 - Risk Score)) / 2
# -------------------------------------------------

df["ContextScore"] = (
    df["TrustScore"] + (1 - df["RiskScore"])
) / 2

df["ContextScore"] = df["ContextScore"].round(3)

# -------------------------------------------------
# Context-Aware Decision Engine
# -------------------------------------------------

security = []

latency = []
energy = []
cpu = []
security_success = []

for _, row in df.iterrows():

    trust = row["TrustScore"]
    risk = row["RiskScore"]
    context = row["ContextScore"]

    # --------------------------------------------
    # Decision Rule
    # --------------------------------------------

    if risk >= 0.70:

        mechanism = "Hybrid PQC + QKD + MFA"

        l = 12 + (5 * risk) + (2 * (1 - trust))
        e = 6 + (2.5 * risk)
        c = 50 + (20 * risk)
        s = 95 + (5 * trust) - (2 * risk)

    elif context >= 0.72:

        mechanism = "Lightweight PQC"

        l = 5 + (3 * risk) + (1 - trust)
        e = 2 + (1.5 * risk)
        c = 20 + (15 * risk)
        s = 90 + (8 * trust) - (4 * risk)

    else:

        mechanism = "Standard PQC"

        l = 8 + (4 * risk) + (1.5 * (1 - trust))
        e = 4 + (2 * risk)
        c = 35 + (18 * risk)
        s = 92 + (7 * trust) - (3 * risk)

    security.append(mechanism)

    latency.append(round(l,2))
    energy.append(round(e,2))
    cpu.append(round(c,2))
    security_success.append(round(min(s,100),2))

# -------------------------------------------------
# Store Results
# -------------------------------------------------

df["SecurityMechanism"] = security
df["Latency(ms)"] = latency
df["Energy(J)"] = energy
df["CPU(%)"] = cpu
df["SecuritySuccess(%)"] = security_success

# -------------------------------------------------
# Save Results
# -------------------------------------------------

df.to_csv("data/CQTS_Result.csv", index=False)

# -------------------------------------------------
# Display Results
# -------------------------------------------------

print("\n========== CQTS COMPLETED ==========\n")

print(df[[
    "DeviceID",
    "Application",
    "TrustScore",
    "RiskScore",
    "ContextScore",
    "SecurityMechanism"
]].head())

print("\n-------------------------------------")
print("Average Trust Score   :", round(df["TrustScore"].mean(),3))
print("Average Risk Score    :", round(df["RiskScore"].mean(),3))
print("Average Context Score :", round(df["ContextScore"].mean(),3))
print("-------------------------------------")

print("\nSecurity Mechanism Distribution\n")
print(df["SecurityMechanism"].value_counts())

print("\n-------------------------------------")
print("Average Latency (ms) :", round(df["Latency(ms)"].mean(),2))
print("Average Energy (J)   :", round(df["Energy(J)"].mean(),2))
print("Average CPU (%)      :", round(df["CPU(%)"].mean(),2))
print("Average Security (%) :", round(df["SecuritySuccess(%)"].mean(),2))
print("-------------------------------------")

print("\nCQTS_Result.csv saved successfully.")