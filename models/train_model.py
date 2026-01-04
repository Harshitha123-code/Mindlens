import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

print("Loading dataset...")
df = pd.read_csv("../student_data.csv")

X = df[['SleepHours','ScreenTime','Attendance','AssignmentDelay',
        'StressLevel','MoodRating','FocusHours']]
y = df['BurnoutLevel']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, "burnout_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Model & scaler saved successfully!")
