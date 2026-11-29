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

def extract_vth(vgs, id_vals):
    id_abs = np.abs(id_vals)
    gm = np.gradient(id_abs, vgs)
    idx = np.argmax(gm)
    return vgs[idx] - id_abs[idx] / gm[idx]

def value_at_v(v, i, target_v):
    return float(np.interp(target_v, v, np.abs(i)))

def extract_vbd(vds, id_vals, threshold=1e-6):
    id_abs = np.abs(id_vals)
    idx = np.where(id_abs >= threshold)[0]
    return float(vds[idx[0]]) if len(idx) > 0 else np.nan

def plot_pair(vgs_default, vgs_mod, vds_default, vds_mod, labels, prefix, title_tag):
    # 1) Superimposed ID-VGS (Linear + Log)
    x1, y1 = load_xy(vgs_default)
    x2, y2 = load_xy(vgs_mod)
    vth1, vth2 = extract_vth(x1, y1), extract_vth(x2, y2)

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    ax[0].plot(x1, np.abs(y1), linewidth=2, label=f"{labels[0]} ($V_{{TH}}$={vth1:.3f} V)")
    ax[0].plot(x2, np.abs(y2), linewidth=2, linestyle="--", label=f"{labels[1]} ($V_{{TH}}$={vth2:.3f} V)")
    ax[1].semilogy(x1, np.abs(y1), linewidth=2, label=labels[0])
    ax[1].semilogy(x2, np.abs(y2), linewidth=2, linestyle="--", label=labels[1])

    ax[0].set_title(f"{title_tag}: $I_D$ vs $V_{{GS}}$ (Linear)", fontweight="bold")
    ax[1].set_title(f"{title_tag}: $I_D$ vs $V_{{GS}}$ (Log)", fontweight="bold")
    for a in ax:
        a.set_xlabel("$V_{GS}$ (V)")
        a.set_ylabel("$I_D$ (A/$\\mu$m)")
        a.grid(True, which="both", linestyle="--", alpha=0.6)
        a.legend()
    fig.tight_layout()
    fig.savefig(f"plots/{prefix}_id_vgs.png", dpi=300)
    plt.close(fig)

    # 2) Superimposed ID-VDS (at V_GS = 1.5 V)
    xd1, yd1 = load_xy(vds_default)
    xd2, yd2 = load_xy(vds_mod)

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(xd1, np.abs(yd1), linewidth=2, label=labels[0])
    ax.plot(xd2, np.abs(yd2), linewidth=2, linestyle="--", label=labels[1])
    ax.set_title(f"{title_tag}: $I_D$ vs $V_{{DS}}$ ($V_{{GS}} = 1.5$ V)", fontweight="bold")
    ax.set_xlabel("Drain-to-Source Voltage, $V_{DS}$ (V)")
    ax.set_ylabel("Drain Current, $I_D$ (A/$\\mu$m)")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()
    fig.tight_layout()
    fig.savefig(f"plots/{prefix}_id_vds.png", dpi=300)
    plt.close(fig)
    return vth1, vth2

# --- Part 10(a): Gate Oxide Thickness (t_ox) ---
vth_5nm, vth_rnm = plot_pair(
    "ieda_lab_11/images/q10/a/Vth/5nm.csv",
    "ieda_lab_11/images/q10/a/Vth/rnm.csv",
    "ieda_lab_11/images/q10/a/Id_on/5nm_Vg_1.5.csv",
    "ieda_lab_11/images/q10/a/Id_on/rnm_Vg_1.5.csv",
    ["Default ($t_{ox}$ = 5 nm)", "Modified $t_{ox}$"],
    "e10a_tox",
    "Gate Oxide Thickness Variation"
)

ion_5nm  = value_at_v(*load_xy("ieda_lab_11/images/q10/a/Id_on/5nm_Vg_1.5.csv"), 0.4)
ion_rnm  = value_at_v(*load_xy("ieda_lab_11/images/q10/a/Id_on/rnm_Vg_1.5.csv"), 0.4)
ioff_5nm = value_at_v(*load_xy("ieda_lab_11/images/q10/a/Id_Off/5nm_Vg_0.csv"), 0.4)
ioff_rnm = value_at_v(*load_xy("ieda_lab_11/images/q10/a/Id_Off/rnm_Vg_0.csv"), 0.4)
vbd_5nm  = extract_vbd(*load_xy("ieda_lab_11/images/q10/a/V_brkdwn/5nm.csv"))
vbd_rnm  = extract_vbd(*load_xy("ieda_lab_11/images/q10/a/V_brkdwn/rnm.csv"))

print("\n[E10(a) t_ox Summary]")
print(f"  Default (5 nm) : I_Don={ion_5nm:.3e}, I_Doff={ioff_5nm:.3e}, V_TH={vth_5nm:.4f} V, V_bd={vbd_5nm:.3f} V")
print(f"  Modified t_ox  : I_Don={ion_rnm:.3e}, I_Doff={ioff_rnm:.3e}, V_TH={vth_rnm:.4f} V, V_bd={vbd_rnm:.3f} V")

# --- Part 10(b): Fixed Oxide Charge (Q_f) ---
vth_qf0, vth_qfr = plot_pair(
    "ieda_lab_11/images/q10/b/Vth/qf_0.csv",
    "ieda_lab_11/images/q10/b/Vth/qf_r.csv",
    "ieda_lab_11/images/q10/b/Id_on/qf_0.csv",
    "ieda_lab_11/images/q10/b/Id_on/qf_r.csv",
    ["Default ($Q_f$ = 0)", "Modified $Q_f$"],
    "e10b_qf",
    "Fixed Oxide Charge Variation"
)

ion_qf0  = value_at_v(*load_xy("ieda_lab_11/images/q10/b/Id_on/qf_0.csv"), 0.4)
ion_qfr  = value_at_v(*load_xy("ieda_lab_11/images/q10/b/Id_on/qf_r.csv"), 0.4)
ioff_qf0 = value_at_v(*load_xy("ieda_lab_11/images/q10/b/Id_Off/qf_0.csv"), 0.4)
ioff_qfr = value_at_v(*load_xy("ieda_lab_11/images/q10/b/Id_Off/qf_r.csv"), 0.4)
vbd_qf0  = extract_vbd(*load_xy("ieda_lab_11/images/q10/b/V_brkdwn/qf_0.csv"))
vbd_qfr  = extract_vbd(*load_xy("ieda_lab_11/images/q10/b/V_brkdwn/qf_r.csv"))

print("\n[E10(b) Q_f Summary]")
print(f"  Default (Q_f=0): I_Don={ion_qf0:.3e}, I_Doff={ioff_qf0:.3e}, V_TH={vth_qf0:.4f} V, V_bd={vbd_qf0:.3f} V")
print(f"  Modified Q_f   : I_Don={ion_qfr:.3e}, I_Doff={ioff_qfr:.3e}, V_TH={vth_qfr:.4f} V, V_bd={vbd_qfr:.3f} V")
print("\nSaved plots/e10a_tox_id_vgs.png, e10a_tox_id_vds.png, e10b_qf_id_vgs.png, e10b_qf_id_vds.png")