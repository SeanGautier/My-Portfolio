# Mushroom Edibility Classifier (ML)

Course project. A supervised machine learning model that classifies mushrooms as edible or poisonous from their physical attributes, written up as a business report.

![Random Forest confusion matrix on the test set](images/confusion_matrix.png)
*Random Forest confusion matrix on the test set*

![Top 10 most important features](images/feature_importance.png)
*Top 10 most important features*

**What I did**
- One-hot encoded the categorical features and split the data 70% train / 30% test.
- Trained and compared four classifiers: Random Forest, Gradient Boosting, Logistic Regression and Support Vector Machine.
- Evaluated each with accuracy, precision, recall, F1-score and a confusion matrix.
- Dataset: 61,069 specimens, 21 attributes (`Mushroom_data.csv`).

**Result (from the report):** Random Forest made one error on the 18,321-specimen test set (an edible mushroom predicted as poisonous).

**Tools:** Python, pandas, NumPy, scikit-learn, matplotlib, seaborn, Google Colab

**Open first:** `Report_ Automated Mushroom Edibility Classification System.docx`, then `Project_1_Sean_Gautier.ipynb`.

| File | What it is |
|---|---|
| `Report_ Automated Mushroom Edibility Classification System.docx` | Business report with methods, results and recommendation |
| `Project_1_Sean_Gautier.ipynb` | Colab notebook with the full analysis |
| `project_1_sean_gautier.py` | Same code exported as a Python script |
| `Mushroom_data.csv` | Dataset |
