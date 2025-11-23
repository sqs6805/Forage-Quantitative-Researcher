

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, brier_score_loss

df = pd.read_csv("LoanData.csv")


feature_cols = ["credit_lines_outstanding", "loan_amt_outstanding", "total_debt_outstanding", "income", "years_employed", "fico_score"] 
target_col   = "default"  

x = df[feature_cols]
y = df[target_col]

# Split into training and test data 
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=42
)

# perform logistic regression as a baseline model
log_reg = LogisticRegression(max_iter=200)
log_reg.fit(x_train, y_train)

log_prob = log_reg.predict_proba(x_test)[:, 1]

# Check the brier score to understand accuracy of probabilities 
log_auc = roc_auc_score(y_test, log_prob)
log_brier = brier_score_loss(y_test, log_prob)

print("Logistic Regression AUC:", log_auc)
print("Logistic Regression Brier Score:", log_brier)


# Random forest model 
rf = RandomForestClassifier(
    n_estimators=500,
    max_depth=None,
    min_samples_leaf=1,
    random_state=42
)
rf.fit(x_train, y_train)

rf_prob = rf.predict_proba(x_test)[:, 1]

# Check AUC score since there is strong balance between default values
rf_auc = roc_auc_score(y_test, rf_prob)
# Check the brier score to understand accuracy of probabilities 
rf_brier = brier_score_loss(y_test, rf_prob)

print("Random Forest AUC:", rf_auc)
print("Random Forest Brier Score:", rf_brier)

