import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Generate synthetic data
np.random.seed(42)
n_samples = 1000

data = {
    'user_age': np.random.randint(18, 65, n_samples),
    'user_gender': np.random.choice(['Male', 'Female'], n_samples),
    'ad_topic': np.random.choice(['Technology', 'Fashion', 'Sports', 'Finance'], n_samples),
    'website_category': np.random.choice(['News', 'Blog', 'Shopping', 'Social Media'], n_samples),
    'ad_relevance_score': np.random.rand(n_samples),
    'time_of_day': np.random.randint(0, 24, n_samples), # Hour of the day
    'clicked': np.random.choice([0, 1], n_samples, p=[0.7, 0.3]) # 0: Not Clicked, 1: Clicked
}

df = pd.DataFrame(data)

# Convert categorical features to numerical using one-hot encoding
df = pd.get_dummies(df, columns=['user_gender', 'ad_topic', 'website_category'])

# Prepare data for model training
X = df.drop('clicked', axis=1)
y = df['clicked']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

print("Classification Report:")
print(classification_report(y_test, y_pred))

# Feature Importance (example)
feature_importances = model.feature_importances_
feature_names = X.columns
importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': feature_importances})
importance_df = importance_df.sort_values('Importance', ascending=False)

print("\nFeature Importances:")
print(importance_df)