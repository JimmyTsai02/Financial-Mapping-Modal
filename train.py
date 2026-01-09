import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score


try:
    df = pd.read_csv("personal_transactions.csv")
except UnicodeDecodeError:
    df = pd.read_csv("personal_transactions.csv", encoding='latin1')

#Data Cleaning

df = df[['Description', 'Category']].dropna()


category_counts = df['Category'].value_counts()

# 找出只有出現 1 次的類別 
rare_categories = category_counts[category_counts < 2].index


if len(rare_categories) > 0:
    print(f"⚠️ 發現樣本數太少的類別 (將被移除): {list(rare_categories)}")
    # 保留出現次數 >= 2
    df = df[~df['Category'].isin(rare_categories)]



print(f" {len(df)}")
print( df['Category'].unique()[:5]) 

X = df['Description'] 
y = df['Category']


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words='english', max_features=5000)),
    ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
])



pipeline.fit(X_train, y_train)



predictions = pipeline.predict(X_test)
accuracy = accuracy_score(y_test, predictions)



print(classification_report(y_test, predictions, zero_division=0))


model_filename = "finance_classifier.joblib"
joblib.dump(pipeline, model_filename)

preds = pipeline.predict(test_inputs)

for text, pred in zip(test_inputs, preds):
    print(f"消費: '{text}'  -->  預測分類: 【{pred}】")