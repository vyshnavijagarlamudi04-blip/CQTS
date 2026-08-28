import pandas as pd

# -------------------------------------------------
# Read Results
# -------------------------------------------------

cqts = pd.read_csv("data/CQTS_Result.csv")
static = pd.read_csv("data/Static_Result.csv")

# -------------------------------------------------
# Calculate Average Values
# -------------------------------------------------

cqts_latency = cqts["Latency(ms)"].mean()
cqts_energy = cqts["Energy(J)"].mean()
cqts_cpu = cqts["CPU(%)"].mean()
cqts_security = cqts["SecuritySuccess(%)"].mean()

static_latency = static["Latency(ms)"].mean()
static_energy = static["Energy(J)"].mean()
static_cpu = static["CPU(%)"].mean()
static_security = static["SecurityEffectiveness(%)"].mean()

# -------------------------------------------------
# Percentage Improvement
# -------------------------------------------------

latency_improvement = ((static_latency - cqts_latency) / static_latency) * 100
energy_improvement = ((static_energy - cqts_energy) / static_energy) * 100
cpu_improvement = ((static_cpu - cqts_cpu) / static_cpu) * 100
security_improvement = ((cqts_security - static_security) / static_security) * 100

# -------------------------------------------------
# Create Comparison Table
# -------------------------------------------------

comparison = pd.DataFrame({

    "Metric":[
        "Latency (ms)",
        "Energy (J)",
        "CPU Utilization (%)",
        "Security Effectiveness (%)"
    ],

    "Static Framework":[
        round(static_latency,2),
        round(static_energy,2),
        round(static_cpu,2),
        round(static_security,2)
    ],

    "CQTS Framework":[
        round(cqts_latency,2),
        round(cqts_energy,2),
        round(cqts_cpu,2),
        round(cqts_security,2)
    ],

    "Improvement (%)":[
        round(latency_improvement,2),
        round(energy_improvement,2),
        round(cpu_improvement,2),
        round(security_improvement,2)
    ]

})

# -------------------------------------------------
# Save
# -------------------------------------------------

comparison.to_csv("results/Performance_Comparison.csv", index=False)

# -------------------------------------------------
# Display
# -------------------------------------------------

print("\n========== PERFORMANCE COMPARISON ==========\n")

print(comparison)

print("\nPerformance_Comparison.csv saved successfully.")