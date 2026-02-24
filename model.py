import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score
import joblib


# ---- Load Dataset ---- 

df = pd.read_csv("dataset/live_traffic_1.csv")

# ---- Basic Info ---- 

print(df.head())
print(df.info())
print(df.describe())

# ---- BASIC EDA ----

print("---- Class Distribution ----")
print(df['label'].value_counts()) # to check how many attack

# ---- Correlation Heatmap ( to sea feature intraction)

plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Feature Correlation")
plt.show()

# ---- PREPARE DATA ----

x = df.drop('label', axis=1)
y = df['label']

X_train, X_test, Y_train, Y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# ---- XGBOOST TRAINING ----
print("\n[INFO] Training XGBoost Model")

model = XGBClassifier(n_estimators=100,
                      learning_rate=0.1,
                      max_depth=5,
                      use_label_encoder=False,
                      eval_matrix='logloss',
                      scale_pos_weight=3.25  # (13538 / 4167) ka calculation)
)
model.fit(X_train, Y_train)

# ---- EVALUATION ----

y_pred = model.predict(X_test)
print("\n=== XGBoost performance ===")
print(confusion_matrix(Y_test, y_pred))

acc = accuracy_score(Y_test, y_pred)
f1 = f1_score(Y_test, y_pred)
print(f"\n[RESULTS] Accuracy: {acc * 100:.2f}%")
print(f"[RESULTS] F1-Score: {f1 * 100:.2f}%")

print(classification_report(Y_test, y_pred))

# ---- FEATURE IMPORTANCE ----

importance = pd.Series(model.feature_importances_, index=x.columns)
importance.nlargest(5).plot(kind='barh')
plt.title("Top 5 Important Features for Detection")
plt.show()

# ---- save model ----

joblib.dump(model, "model.pkl")
print("\n[SUCCESS] XGBoost 'model.pkl' ready!")