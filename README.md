# ML, Computer Vision & Astronomy Workspace (`ml-astro`)

A reproducible, GPU-accelerated workspace for **Machine Learning**, **Computer Vision**, and **Astronomy / Aerospace** projects—combining daily **CampusX (100 Days of ML)** practice with end-to-end applied ML pipelines.

---

## Highlights

- **Isolated Python 3.11 Stack:** Reproducible dependencies pinned in `requirements.txt` with CUDA-enabled PyTorch (`cu128`), `scikit-learn`, `xgboost`, `opencv-python`, `ultralytics` (YOLOv8), `astropy`, and `astroquery`.
- **End-to-End Astronomy Baseline:** Leak-free classification pipeline on real **NASA Kepler Objects of Interest (KOI)** exoplanet transit data (`7,587` candidates, `13` astrophysical features).
- **Daily Learning Hub:** Automated notebook generator (`scripts/new_day.py`), progress tracker (`PROGRESS_LOG.md`), and an 8-month skills roadmap (`ROADMAP.md`).

---

## Baseline Results — NASA Kepler Exoplanet Classification

Binary classification of Kepler transit signals (`CONFIRMED` exoplanets vs. `FALSE POSITIVE`), using an 80/20 stratified split and leak-free `scikit-learn` pipelines (`SimpleImputer` + `StandardScaler` fit strictly on training data):

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| Logistic Regression | 0.8241 | 0.7386 | 0.7964 | 0.7664 |
| **Random Forest (200 trees)** | **0.9282** | **0.9061** | **0.8945** | **0.9003** |

*Reproduce via `python src/train_baseline.py` (automatically downloads the NASA Exoplanet Archive TAP CSV into `data/raw/kepler_koi.csv`).*

---

## Repository Structure

```text
ml-astro-workspace/
├── campusx_100_days/          # Daily CampusX 100 Days of ML study notebooks
├── notebooks/                 # Project EDA & modeling notebooks
│   └── 01_first_astro_model.ipynb
├── src/                       # Reusable ML pipeline modules
│   ├── data_loader.py         # NASA Kepler KOI TAP API downloader & loader
│   ├── train.py               # Leak-free preprocessing & training pipelines
│   ├── evaluate.py            # Metrics & confusion matrix reporting
│   ├── train_baseline.py      # End-to-end CLI baseline runner
│   └── verify_setup.py        # Environment, GPU & pipeline verification
├── scripts/
│   └── new_day.py             # Generates daily CampusX notebook + updates log
├── data/                      # Local datasets (gitignored)
├── models/                    # Saved model artifacts (gitignored)
├── PROGRESS_LOG.md            # Daily CampusX study tracker
├── ROADMAP.md                 # 8-month ML / CV / Astronomy internship roadmap
├── START_HERE.md              # Local quickstart & ML workflow guide
├── GIT_CHEATSHEET.md          # Daily Git workflow & mistake recovery
└── requirements.txt           # Pinned Python 3.11 dependencies
```

---

## Quick Start

### 1. Create Environment & Install Dependencies
```bash
python -m venv ml-astro
# Windows (Command Prompt)
ml-astro\Scripts\activate.bat
# Windows (PowerShell)
.\ml-astro\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 2. Verify Setup & Run the Astronomy Baseline
```bash
python src/verify_setup.py
```
This verifies core imports (`numpy`, `pandas`, `sklearn`, `cv2`, `torch`, `astropy`), checks CUDA GPU availability, downloads the NASA Kepler dataset if not present, and trains/evaluates the baseline models.

### 3. Start a New CampusX Study Day
```bash
python scripts/new_day.py 3 "Pandas DataFrames"
jupyter lab
```

---

## Documentation & Tracking

- **[ROADMAP.md](ROADMAP.md)** — Stage-by-stage checklist covering Classical ML, Deep Learning, Drone Computer Vision (YOLOv8 + Tracking), and Aerospace/Satellite DL.
- **[PROGRESS_LOG.md](PROGRESS_LOG.md)** — Daily CampusX notebook links and key takeaways.
- **[START_HERE.md](START_HERE.md)** — Local environment activation, JupyterLab launch, and standard ML workflow.
- **[GIT_CHEATSHEET.md](GIT_CHEATSHEET.md)** — 4-command daily Git routine and safe undo tips.
