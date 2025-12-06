import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../code/results_parallel.csv")
df = df.sort_values(["n", "processes"])

df["speedup"] = df.groupby("n")["time_sec"].transform(lambda x: x.iloc[0] / x)
df["efficiency"] = df["speedup"] / df["processes"]

plt.figure(figsize=(8, 6))
for n in sorted(df["n"].unique()):
    data = df[df["n"] == n]
    plt.plot(
        data["processes"],
        data["time_per_run_sec"],
        marker="o",
        label=f"n = {n}",
    )

plt.title("Parallel Matrix Multiplication – Time per Run vs Processes")
plt.xlabel("Number of Processes")
plt.ylabel("Time per Run (s)")
plt.xticks(sorted(df["processes"].unique()))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("parallel_time_vs_processes.png", dpi=300)
plt.close()


plt.figure(figsize=(8, 6))

memory_by_size = df.groupby("n")["memory_mb"].mean()

plt.plot(
    memory_by_size.index,
    memory_by_size.values,
    marker="o",
    linestyle="-",
    color="blue"
)

plt.title("Parallel Matrix Multiplication – Memory Usage vs Matrix Size")
plt.xlabel("Matrix Size n (n × n)")
plt.ylabel("Memory Used (MB)")
plt.grid(True)
plt.tight_layout()
plt.savefig("parallel_memory_vs_size.png", dpi=300)
plt.close()


plt.figure(figsize=(8, 6))
for n in sorted(df["n"].unique()):
    data = df[df["n"] == n]
    plt.plot(
        data["processes"],
        data["speedup"],
        marker="^",
        label=f"n = {n}",
    )

max_p = df["processes"].max()
plt.plot(range(1, max_p+1), range(1, max_p+1), "k--", label="Linear Speedup")

plt.title("Parallel Matrix Multiplication – Speedup vs Processes")
plt.xlabel("Number of Processes")
plt.ylabel("Speedup")
plt.xticks(sorted(df["processes"].unique()))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("parallel_speedup.png", dpi=300)
plt.close()


plt.figure(figsize=(8, 6))
for n in sorted(df["n"].unique()):
    data = df[df["n"] == n]
    plt.plot(
        data["processes"],
        data["efficiency"],
        marker="d",
        label=f"n = {n}",
    )

plt.title("Parallel Matrix Multiplication – Efficiency vs Processes")
plt.xlabel("Number of Processes")
plt.ylabel("Efficiency = Speedup / Processes")
plt.xticks(sorted(df["processes"].unique()))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("parallel_efficiency.png", dpi=300)
plt.close()
