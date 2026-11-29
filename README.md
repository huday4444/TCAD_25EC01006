# EC2L104: Synopsys Sentaurus TCAD — 65 nm STI n-MOSFET Lab

* **Name:** G V N Huday Chowdary
* **Roll Number:** 25EC01006
* **Course:** EC2L104 – Introduction to EDA Tools (Dr. Akshay K)
* **Department:** Electronics and Communication Engineering, IIT Bhubaneswar
* **Repository:** https://github.com/huday4444/TCAD_25EC01006

---

## Overview

This repository contains the Synopsys Sentaurus TCAD simulation setups (`.cmd` files), exported SVisual plots and CSV datasets, and Python post-processing scripts for the 65 nm node STI n-MOSFET exercises (E1–E10). Large simulator binary and log artifacts (`.tdr`, `.log`, `.out`, `.job`, `.sta`, `.sav`, and `.venv/`) are excluded via `.gitignore`.

---

## Repository Structure

```text
TCAD_25EC01006/
├── ieda_lab_11/
│   ├── mosfet(1-8)/        # Sentaurus Workbench project & .cmd files for E1–E8
│   ├── mosfet_10a/         # Sentaurus Workbench project for E10(1) (t_ox variation)
│   ├── mosfet_10b/         # Sentaurus Workbench project for E10(2) (Q_f variation)
│   └── images/
│       ├── q1/             # E1: Device structure, doping profiles, vertex count
│       ├── q2/             # E2: Horizontal (8 nm) & vertical channel cutlines
│       ├── q3/             # E3: Equilibrium carrier densities, potential, fields & mobility
│       ├── q4/             # E4: Mesh refinement study (no ref, 1 nm, 0.3 nm) & CSVs
│       ├── q5/             # E5: Transfer characteristics (V_DS = 0.05 V, 0.4 V) & CSVs
│       ├── q6/             # E6: Output characteristics (V_GS = 0.3–1.5 V) & CSVs
│       ├── q7/             # E7: Physics model check (Enormal & HighFieldSaturation) & CSVs
│       ├── q8/             # E8: Drain breakdown characteristics & CSVs
│       ├── q9/             # E9: Bulk terminal impact on breakdown & CSVs
│       └── q10/
│           ├── a/          # E10(1): Gate oxide thickness (t_ox) variation plots & CSVs
│           └── b/          # E10(2): Fixed oxide charge (Q_f) variation plots & CSVs
├── plots/                  # High-resolution Python-generated plots for E5, E6, and E10
├── *.py                    # Python analysis & plotting scripts (E5, E6, E10)
├── .gitignore              # Excludes Sentaurus binary/log files and local venv
└── README.md
```

---

## Exercises Covered

| Exercise | Topic | Key Deliverables |
| :--- | :--- | :--- |
| **E1** | Structure & Meshing | 65 nm STI n-MOSFET SDE `.cmd`, doping concentration profile, and vertex count (`q1/`) |
| **E2** | Specification Verification | Horizontal cutline (8 nm below surface) and vertical channel cutline (`q2/`) |
| **E3** | Equilibrium Analysis | eDensity, hDensity, electrostatic potential, space charge, electric field, and mobility (`q3/`) |
| **E4** | Mesh Convergence Study | Transfer curves without refinement, at 1 nm, and at 0.3 nm interface refinement (`q4/`) |
| **E5** | Transfer Characteristics | Python linear & log $I_D\text{–}V_{GS}$ plots at $V_{DS} = 0.05\text{ V}$ and $0.4\text{ V}$; $V_{TH}$ & subthreshold slope extraction |
| **E6** | Output Characteristics | Python $I_D\text{–}V_{DS}$ family ($V_{GS} = 0.3, 0.6, 0.9, 1.5\text{ V}$), $g_d = dI_D/dV_{DS}$ via `np.gradient`, and $r_o$ in $\text{k}\Omega\cdot\mu\text{m}$ |
| **E7** | Physics Models Check | Transfer curve comparison with and without `Enormal` and `HighFieldSaturation` models (`q7/`) |
| **E8** | Breakdown Analysis | Drain breakdown voltage at $I_D = 10^{-6}\text{ A}/\mu\text{m}$ and impact ionization profile (`q8/`) |
| **E9** | Bulk Contact Impact | Breakdown simulation with grounded substrate bulk electrode (`q9/`) |
| **E10** | Parameter Variation (PVT) | Variation of gate oxide thickness ($t_{ox}$) and fixed oxide charge ($Q_f$), with superimposed Python $I_D\text{–}V_{GS}$ and $I_D\text{–}V_{DS}$ plots (`q10/`, `plots/`) |

---

## Prerequisites & Running the Python Scripts

Install the required Python packages (either via `apt` on Ubuntu or inside a virtual environment):

```bash
pip install numpy pandas matplotlib openpyxl
```

From the repository root, run the Python scripts to reproduce the extracted metrics and regenerate all figures in `plots/`:

```bash
python3 e5.py
python3 e6.py
python3 e10.py
```
