import numpy as np
import pandas as pd

np.random.seed(0)
t = np.linspace(0, 15, 1500)
ax = 0.1 * np.sin(2 * np.pi * 2 * t) + np.random.normal(0, 0.05, 1500)
az = 1.0 + 0.1 * np.sin(2 * np.pi * t) + np.random.normal(0, 0.04, 1500)
ay = np.random.normal(0, 0.06, 1500)

label = np.zeros(1500)

for fi in [300, 800, 1200]:

    ax[fi:fi+5] = np.random.normal(0.05, 0.1, 5)

    az[fi:fi+5] = np.random.normal(0.05, 0.1, 5)

    ax[fi+5:fi+10] = np.random.normal(2.8, 0.3, 5)

    az[fi+5:fi+10] = np.random.normal(3.5, 0.4, 5)

    label[fi:fi+12] = 1

df = pd.DataFrame({
    't': t,
    'ax': ax,
    'ay': ay,
    'az': az,
    'fall': label
})

df.to_csv("imu.csv", index=False)

print("IMU dataset created")

df['magnitude'] = np.sqrt(
    df['ax']**2 +
    df['ay']**2 +
    df['az']**2
)

df['rolling_mean'] = df['magnitude'].rolling(window=10).mean()

df['rolling_std'] = df['magnitude'].rolling(window=10).std()

df['delta_magnitude'] = df['magnitude'].diff()

df = df.dropna()

print("\nFeature engineering completed")
print(df.head())

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

features = [
    'magnitude',
    'rolling_mean',
    'rolling_std',
    'delta_magnitude'
]

X = df[features]

y = df['fall']

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(random_state=42)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

precision = precision_score(y_test, y_pred)

recall = recall_score(y_test, y_pred)

f1 = f1_score(y_test, y_pred)

cm = confusion_matrix(y_test, y_pred)

print("\n RANDOM FOREST RESULT")

print(f"Precision: {precision:.2f}")

print(f"Recall: {recall:.2f}")

print(f"F1 Score: {f1:.2f}")

print("\nConfusion Matrix:")

print(cm)

import matplotlib.pyplot as plt

plt.figure(figsize=(5, 5))

plt.imshow(cm)

plt.title("Confusion Matrix")

plt.colorbar()

plt.xticks([0, 1], ['No Fall', 'Fall'])

plt.yticks([0, 1], ['No Fall', 'Fall'])

plt.xlabel("Predicted")

plt.ylabel("Actual")

for i in range(2):
    for j in range(2):
        plt.text(j, i, str(cm[i, j]),
                 ha='center',
                 va='center')

plt.savefig("confusion_matrix.png")

plt.show()

threshold = 2.5

rule_predictions = (
    df['magnitude'] > threshold
).astype(int)

rule_f1 = f1_score(
    df['fall'],
    rule_predictions
)

print("\n RULE-BASED RESULT")

print(f"Rule-Based F1 Score: {rule_f1:.2f}")

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.plot(
    df['t'],
    df['magnitude'],
    label='Magnitude'
)

fall_points = df[df['fall'] == 1]

plt.scatter(
    fall_points['t'],
    fall_points['magnitude'],
    label='Fall Event'
)

plt.xlabel("Time")

plt.ylabel("Magnitude")

plt.title("Magnitude vs Time")

plt.legend()

plt.grid(True)

plt.savefig("magnitude_plot.png")

plt.show()