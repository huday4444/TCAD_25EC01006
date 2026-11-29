import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)

def load_xy(path):
    df = pd.read_csv(path)
    x = pd.to_numeric(df.iloc[:, 0], errors="coerce")
    y = pd.to_numeric(df.iloc[:, 1], errors="coerce")
    valid = ~(x.isna() | y.isna())
    df_clean = pd.DataFrame({"x": x[valid], "y": y[valid]}).sort_values("x")
    return df_clean["x"].to_numpy(), df_clean["y"].to_numpy()

vgs_files = {
    0.3: "ieda_lab_11/images/q6/0.3.csv",
    0.6: "ieda_lab_11/images/q6/0.6.csv",
    0.9: "ieda_lab_11/images/q6/0.9.csv",
    1.5: "ieda_lab_11/images/q6/1.5.csv",
}

fig1, ax1 = plt.subplots(figsize=(9, 6))
fig2, ax2 = plt.subplots(figsize=(9, 6))

for vgs, path in vgs_files.items():
    vds, id_vals = load_xy(path)
    gd = np.gradient(id_vals, vds)

    ax1.plot(vds, id_vals, linewidth=2, marker="o", markersize=3, label=f"$V_{{GS}}$ = {vgs} V")
    ax2.plot(vds, gd, linewidth=2, linestyle="--", marker="s", markersize=3, label=f"$V_{{GS}}$ = {vgs} V")

    if vgs == 1.5:
        # Average g_d over the saturation region (upper 30% of V_DS sweep)
        sat_mask = vds >= (0.7 * np.max(vds))
        gd_sat = np.mean(gd[sat_mask])
        ro_kohm_um = (1.0 / gd_sat) / 1e3  # (V / (A/um)) -> Ohm*um -> kOhm*um
        print(f"[E6] At V_GS = 1.5 V (saturation): g_d = {gd_sat:.4e} S/um | r_o = {ro_kohm_um:.3f} kOhm*um")

ax1.set_title("MOSFET Output Characteristics ($I_D$ vs $V_{DS}$)", fontweight="bold")
ax1.set_xlabel("Drain-to-Source Voltage, $V_{DS}$ (V)")
ax1.set_ylabel("Drain Current, $I_D$ (A/$\\mu$m)")
ax1.grid(True, linestyle="--", alpha=0.6)
ax1.legend(title="Gate Voltage")
fig1.tight_layout()
fig1.savefig("plots/e6_id_vds.png", dpi=300)

ax2.set_title("Differential Output Conductance ($g_d = dI_D/dV_{DS}$)", fontweight="bold")
ax2.set_xlabel("Drain-to-Source Voltage, $V_{DS}$ (V)")
ax2.set_ylabel("Output Conductance, $g_d$ (S/$\\mu$m)")
ax2.grid(True, linestyle="--", alpha=0.6)
ax2.legend(title="Gate Voltage")
fig2.tight_layout()
fig2.savefig("plots/e6_gd_vds.png", dpi=300)

plt.close("all")
print("Saved plots/e6_id_vds.png and plots/e6_gd_vds.png")