import pandas as pd
import matplotlib.pyplot as plt
import os

# =====================================================
# CHECK CURRENT FOLDER
# =====================================================

print("Current Working Directory:")
print(os.getcwd())

# =====================================================
# READ FILES
# =====================================================

cqts = pd.read_csv("data/CQTS_Result.csv")
comparison = pd.read_csv("results/Performance_Comparison.csv")

print("\n==============================")
print("CQTS DATA LOADED")
print("==============================")

print("Rows :", len(cqts))
print("Columns :", list(cqts.columns))

print("\nSecurity Distribution From CSV\n")
print(cqts["SecurityMechanism"].value_counts())

# =====================================================
# GRAPH 1
# =====================================================

metrics = comparison["Metric"]
static = comparison["Static Framework"]
cqts_values = comparison["CQTS Framework"]

x = range(len(metrics))
width = 0.35

plt.figure(figsize=(8,5))

plt.bar(
    [i-width/2 for i in x],
    static,
    width,
    label="Static Framework"
)

plt.bar(
    [i+width/2 for i in x],
    cqts_values,
    width,
    label="CQTS Framework"
)

plt.xticks(x, metrics, rotation=15)
plt.ylabel("Value")
plt.title("Performance Comparison")
plt.legend()

plt.tight_layout()

plt.savefig(
    "results/Figure1_PerformanceComparison.png",
    dpi=600
)

plt.show()

# =====================================================
# GRAPH 2
# =====================================================

counts = cqts["SecurityMechanism"].value_counts()

counts = counts.reindex([
    "Lightweight PQC",
    "Standard PQC",
    "Hybrid PQC + QKD + MFA"
])

plt.figure(figsize=(7,5))

bars = plt.bar(
    counts.index,
    counts.values
)

plt.title("Security Mechanism Distribution")
plt.xlabel("Security Mechanism")
plt.ylabel("Number of Devices")

plt.xticks(rotation=10)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x()+bar.get_width()/2,
        height+3,
        str(int(height)),
        ha='center'
    )

plt.tight_layout()

plt.savefig(
    "results/Figure2_SecurityDistribution.png",
    dpi=600
)

plt.show()

# =====================================================
# GRAPH 3
# =====================================================

plt.figure(figsize=(6,5))

plt.scatter(

    cqts["TrustScore"],

    cqts["RiskScore"],

    alpha=0.7

)

plt.xlabel("Trust Score")
plt.ylabel("Risk Score")
plt.title("Trust Score vs Risk Score")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "results/Figure3_Trust_vs_Risk.png",
    dpi=600
)

plt.show()

print("\n=======================================")
print("ALL GRAPHS GENERATED SUCCESSFULLY")
print("=======================================")