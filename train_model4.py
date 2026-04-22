import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv(
    "Paris 2024 Olympics Medals and Sports by Country.csv",
    encoding="latin1"
)

# Create Medal Category
def category(total):
    if total == 0:
        return "No Medal"
    elif total <= 3:
        return "Low Medal"
    elif total <= 10:
        return "Medium Medal"
    else:
        return "High Medal"

df["Category"] = df["Total"].apply(category)

# Features
X = df[["Gold", "Silver", "Bronze"]]

# Target
y = df["Category"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Accuracy
pred = model.predict(X_test)
acc = accuracy_score(y_test, pred)

print("Model Accuracy:", round(acc * 100, 2), "%")

# Save model
pickle.dump(model, open("model4.pkl", "wb"))

print("Model4 Trained Successfully")