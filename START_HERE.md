# START HERE — Your Local ML, CV & Astronomy Workspace

Welcome! Everything is pre-configured inside `D:\ml-astro-workspace` using an isolated **Python 3.11** environment (`ml-astro`) with **RTX 4050 GPU acceleration** for PyTorch and YOLO (`ultralytics`), plus the full CampusX ML and Astropy stack.

---

## 1. Activate Your Environment

Open **PowerShell** and run:

```powershell
cd D:\ml-astro-workspace
.\ml-astro\Scripts\Activate.ps1
```

You should see `(ml-astro)` at the start of your terminal prompt.

> **Tip**: If PowerShell says running scripts is disabled on your system, run this once for your user account:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
> Or run Python directly without activating: `.\ml-astro\Scripts\python.exe ...`

---

## 2. Launch JupyterLab (for CampusX Practice & EDA)

With `(ml-astro)` active:

```powershell
jupyter lab
```

1. Open `notebooks/01_first_astro_model.ipynb`.
2. In the top-right kernel picker, confirm **Python 3.11 (ml-astro)** is selected.
3. Run cells with `Shift + Enter`.

---

## 3. Run Python Scripts from the Terminal

- **Verify your full setup (imports + GPU + baseline pipeline)**:
  ```powershell
  python src\verify_setup.py
  ```
- **Train & evaluate the NASA Kepler Exoplanet baseline**:
  ```powershell
  python src\train_baseline.py
  ```
- **Download/refresh the NASA Kepler dataset only**:
  ```powershell
  python src\data_loader.py
  ```

---

## 4. Standard ML Workflow (Raw CSV -> Evaluated Model)

Follow this clean pattern for every new project (CampusX datasets, drone CV, or astronomy catalogs):

1. **Raw Data (`data/raw/`)**: Drop your original CSV/FITS/image files here and **never overwrite them**.
2. **Explore (`notebooks/`)**: Start a numbered notebook (`01_eda.ipynb`, `02_experiments.ipynb`) to inspect distributions, missing values, and class balance.
3. **Split Before Preprocessing**: Always call `train_test_split(..., stratify=y)` **before** imputing, scaling, or encoding to avoid data leakage. Wrap preprocessing + model inside a scikit-learn `Pipeline`.
4. **Promote to Scripts (`src/`)**: Move clean, reusable loading (`data_loader.py`), training (`train.py`), and evaluation (`evaluate.py`) code into `src/`.
5. **Save Artifacts (`models/`)**: Save trained models (`.joblib`, `.pt`) to `models/` and track evaluation metrics (Accuracy, Precision, Recall, F1, Confusion Matrix) on the held-out test set.

---

## 5. Folder Map

| Folder / File | Purpose |
| :--- | :--- |
| `data/raw/` | Original, untouched datasets (`kepler_koi.csv`) |
| `data/processed/` | Cleaned train/test splits |
| `notebooks/` | Interactive Jupyter notebooks (`01_first_astro_model.ipynb`) |
| `src/` | Reusable Python modules & runnable scripts |
| `models/` | Saved trained model artifacts (`kepler_baseline_best.joblib`) |
| `requirements.txt` | Pinned package versions for reproducibility |
| `AGENTS.md` | Machine-readable environment reference for AI sessions |
