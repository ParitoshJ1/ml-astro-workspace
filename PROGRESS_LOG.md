# ML & Computer Vision Journey — Progress Log

Track daily study, Kaggle exercises, and ML/CV/Astronomy project milestones. *(For numbered CampusX days, you can still generate a template with `python scripts/new_day.py <day> "<topic>"`.)*

| Milestone / Day | Date | Topic | Notebook Link | Key Takeaway | Git Pushed? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Day 01 | 2026-12-08 | Workspace and First Notes | [day_01_workspace_and_first_notes.ipynb](campusx_100_days/day_01_workspace_and_first_notes.ipynb) | _TODO: Add 1-line takeaway_ | Yes |
| Day 02 | 2026-12-08 | trying out the setup once again | [day_02_trying_out_the_setup_once_again.ipynb](campusx_100_days/day_02_trying_out_the_setup_once_again.ipynb) | Verified full ml-astro stack (RTX 4050 CUDA, vectorized NumPy speedup, Kepler Pandas groupby, leak-free Pipeline, Astropy units, and OpenCV Canny edges). | Yes |
| Kaggle Intro | 2026-12-11 | Kaggle Intro to ML Exercises (First Model, Validation, Overfitting, Random Forests) | [first-model](kaggle_intro/exercise-your-first-machine-learning-model.ipynb), [validation](kaggle_intro/exercise-model-validation.ipynb), [underfitting-overfitting](kaggle_intro/exercise-underfitting-and-overfitting.ipynb), [random-forests](kaggle_intro/exercise-random-forests.ipynb) | Practiced DecisionTreeRegressor, MAE model validation, max_leaf_nodes tuning for bias-variance tradeoff, and RandomForestRegressor baseline. | Yes |
| Kaggle Intermediate (1–2) | 2026-12-12 | Kaggle Intermediate ML: Introduction & Missing Values | [introduction](kaggle_intro/exercise-introduction.ipynb), [missing-values](kaggle_intro/exercise-missing-values.ipynb) | Benchmarked RandomForestRegressor configs via MAE, inspected missingness, and compared dropping missing columns vs. SimpleImputer (fit on train, transform on valid). | Yes |
| Kaggle Intermediate (3) | 2026-12-14 | Kaggle Intermediate ML: Categorical Variables | [categorical-variables](kaggle_intro/exercise-categorical-variables.ipynb) | Compared dropping object columns, OrdinalEncoder (handling unseen validation categories), and OneHotEncoder on low-cardinality (<10 unique) features via MAE. | Yes (notebook) |
