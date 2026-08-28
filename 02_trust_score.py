import pandas as pd

# -------------------------------------------------
# Read Dataset
# -------------------------------------------------

df = pd.read_csv("data/devices.csv")

# -------------------------------------------------
# Trust Score Formula
#
# T = 0.25DR + 0.20B + 0.20HI + 0.20SI + 0.15R
# -------------------------------------------------

w1 = 0.25
w2 = 0.20
w3 = 0.20
w4 = 0.20
w5 = 0.15

df["TrustScore"] = (

    w1*df["DeviceReputation"]

    + w2*df["Behaviour"]

    + w3*df["HistoricalInteraction"]

    + w4*df["SoftwareIntegrity"]

    + w5*df["Reliability"]

)

df["TrustScore"] = df["TrustScore"].round(3)

# -------------------------------------------------
# Trust Level
# -------------------------------------------------

levels=[]

for score in df["TrustScore"]:

    if score>=0.85:
        levels.append("High")

    elif score>=0.70:
        levels.append("Medium")

    else:
        levels.append("Low")

df["TrustLevel"]=levels

# -------------------------------------------------
# Save
# -------------------------------------------------

df.to_csv("data/trust.csv",index=False)

# -------------------------------------------------
# Results
# -------------------------------------------------

print("\n========== TRUST SCORE GENERATED ==========\n")

print(df[[
"DeviceID",
"Application",
"TrustScore",
"TrustLevel"
]].head())

print("\n-------------------------------------")
print("Average Trust :",round(df["TrustScore"].mean(),3))
print("Maximum Trust :",round(df["TrustScore"].max(),3))
print("Minimum Trust :",round(df["TrustScore"].min(),3))
print("-------------------------------------")

print("\nTrust Level Distribution\n")

print(df["TrustLevel"].value_counts())

print("\ntrust.csv saved successfully.")