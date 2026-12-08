# 8-Month Skills Roadmap — CampusX 100 Days of ML to 5th-Semester Internships

**Target:** 5th-semester internships at the intersection of **Machine Learning, Computer Vision, and Astronomy / Aerospace**.

Tick off each checkbox (`- [x]`) as you build real intuition and code for it.

---

## Stage 1 (Weeks 1–4): Data Foundations & Classical ML
**CampusX Focus:** Python for DS, NumPy, Pandas, EDA, Preprocessing, Classical ML & Validation.

- [x] Isolated Python 3.11 + CUDA PyTorch workspace (`ml-astro`) configured
- [ ] Vectorized NumPy array operations & broadcasting (zero Python loops for numeric math)
- [ ] Pandas data wrangling: filtering, `groupby`, merges, handling missing values (`NaN`)
- [ ] Exploratory Data Analysis (EDA): distributions, outliers, log-scaling skewed astronomical features
- [ ] Feature scaling (`StandardScaler`, `RobustScaler`) and categorical encoding (`OneHotEncoder`)
- [ ] Train/test splitting, Stratified K-Fold CV, and preventing **data leakage**
- [ ] Linear & Logistic Regression (math intuition, gradient descent, regularization L1/L2)
- [ ] Decision Trees, Random Forests, and Gradient Boosting (`XGBoost`)
- [x] **Milestone 1: Astronomy Tabular Baseline** — NASA Kepler Exoplanet (`CONFIRMED` vs `FALSE POSITIVE`) leak-free pipeline (`src/train_baseline.py`, Random Forest F1 = 0.9003)

---

## Stage 2 (Weeks 5–10): Evaluation Mastery, Pipelines & Intro to Deep Learning
**CampusX Focus:** Imbalanced metrics, Feature Engineering, Scikit-Learn Pipelines, Neural Networks & PyTorch.

- [ ] Classification metrics deep dive: Precision, Recall, F1, ROC-AUC, **PR-AUC**, threshold tuning
- [ ] Handling class imbalance (class weights, stratified sampling, focal/weighted losses)
- [ ] Feature engineering & domain-driven ratios (e.g., transit depth vs. stellar radius in Kepler/SDSS)
- [ ] End-to-end `sklearn.compose.ColumnTransformer` + `Pipeline` + hyperparameter tuning (`Optuna` / `RandomizedSearchCV`)
- [ ] Neural network fundamentals: backprop, activation functions, batch norm, dropout, AdamW
- [ ] PyTorch core workflow on RTX 4050 GPU: `Dataset`, `DataLoader`, training loop, checkpointing, mixed precision (`AMP`)
- [ ] **Milestone 2: Polished Astronomy ML Repo** — Clean GitHub repo with reproducible EDA, feature engineering, XGBoost + PyTorch tabular comparison, PR-AUC curves, and clear README

---

## Stage 3 (Weeks 11–18): Computer Vision & Drone Perception
**Domain Focus:** OpenCV, CNNs, YOLOv8 (`ultralytics`), Object Tracking & Real-Time Deployment.

- [ ] OpenCV image fundamentals: color spaces, transforms, morphological ops, video I/O
- [ ] Convolutional Neural Networks (CNNs) & transfer learning (`torchvision` ResNet/ConvNeXt)
- [ ] Data augmentation for aerial/nadir imagery (rotations, mosaic, lighting, scale jitter)
- [ ] Object detection with **YOLOv8** (`ultralytics`): custom dataset formatting, training, mAP@50 & mAP@50-95
- [ ] Multi-object tracking (ByteTrack / BoT-SORT) on aerial video streams
- [ ] Latency & FPS benchmarking on RTX 4050 (PyTorch vs. ONNX / FP16 inference)
- [ ] **Milestone 3: Drone Aerial Human Detection & Tracking Pipeline** — End-to-end detection + tracking demo with FPS/latency benchmarks and error analysis

---

## Stage 4 (Summer): Aerospace / Satellite DL & Internship Prep
**Domain Focus:** Flagship Deep Learning project + Interview Readiness.

- [ ] Satellite / astronomical image segmentation or classification (e.g., galaxy morphology, crater/cloud/ship detection from satellite imagery)
- [ ] Experiment tracking, reproducible configs, and clean model cards / error analysis plots
- [ ] Probability, statistics, and linear algebra revision (Bayes' theorem, distributions, hypothesis testing, SVD/PCA)
- [ ] Core ML interview prep: bias-variance tradeoff, regularization, trees vs. neural nets, metric selection, debugging overfitting/leakage
- [ ] **Milestone 4: Flagship Aerospace/Satellite Deep Learning Project + Internship Applications**
