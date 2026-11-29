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

def extract_vth_and_ss(vgs, id_vals):
    id_abs = np.abs(id_vals)
    # V_TH via tangent at peak transconductance (linear extrapolation to Id = 0)
    gm = np.gradient(id_abs, vgs)
    idx_max = np.argmax(gm)
    vth = vgs[idx_max] - id_abs[idx_max] / gm[idx_max]

    # Subthreshold slope (mV/dec) in the steepest region below V_TH
    mask = (vgs < vth) & (id_abs > 1e-13) & (id_abs < 1e-6)
    if np.sum(mask) >= 3:
        log_id = np.log10(id_abs[mask])
        dlog_dv = np.gradient(log_id, vgs[mask])
        ss_mv_dec = (1.0 / np.max(dlog_dv)) * 1000.0
    else:
        ss_mv_dec = np.nan
    return vth, ss_mv_dec

files = {
    "0.05 V": "ieda_lab_11/images/q5/csvs/0.05volt.csv",
    "0.4 V":  "ieda_lab_11/images/q5/csvs/0.4volt.csv",
}

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

for label, path in files.items():
    vgs, id_vals = load_xy(path)
    vth, ss = extract_vth_and_ss(vgs, id_vals)
    print(f"[E5] V_DS = {label:6s} | V_TH = {vth:.4f} V | Subthreshold Slope = {ss:.2f} mV/dec")

    ax[0].plot(vgs, np.abs(id_vals), linewidth=2, label=f"$V_{{DS}}$ = {label} ($V_{{TH}}$={vth:.3f} V)")
    ax[1].semilogy(vgs, np.abs(id_vals), linewidth=2, label=f"$V_{{DS}}$ = {label} (SS={ss:.1f} mV/dec)")

ax[0].set_title("Transfer Characteristics (Linear Scale)", fontweight="bold")
ax[0].set_xlabel("Gate-to-Source Voltage, $V_{GS}$ (V)")
ax[0].set_ylabel("Drain Current, $I_D$ (A/$\\mu$m)")

ax[1].set_title("Transfer Characteristics (Log Scale)", fontweight="bold")
ax[1].set_xlabel("Gate-to-Source Voltage, $V_{GS}$ (V)")
ax[1].set_ylabel("Drain Current, $|I_D|$ (A/$\\mu$m)")

for a in ax:
    a.grid(True, which="both", linestyle="--", alpha=0.6)
    a.legend()

plt.tight_layout()
plt.savefig("plots/e5_transfer_characteristics.png", dpi=300)
plt.close()
print("Saved plots/e5_transfer_characteristics.png")