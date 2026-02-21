# 💳 Credit Card Fraud Detection System

An end-to-end Machine Learning project to detect fraudulent credit card transactions using supervised learning techniques and deployed using Streamlit.

---

## 🚀 Project Overview

This project builds a fraud detection model using the highly imbalanced credit card transaction dataset. Multiple models were trained and evaluated, and the best-performing model was deployed as a web application.

---

## 📊 Dataset

- PCA-transformed features (V1–V28)
- Time and Amount features
- Highly imbalanced dataset (Fraud < 1%)

---

## 🧠 Models Used

- Logistic Regression (Baseline)
- Logistic Regression (Balanced)
- Random Forest Classifier (Final Model)

---

## 📈 Evaluation Metrics

Due to class imbalance, accuracy alone was not used.

- Precision
- Recall
- F1-Score
- ROC-AUC
- Cross-Validation (5-Fold)

Final Model Performance (Random Forest):

- Cross-Validated ROC-AUC: **0.97**
- High fraud recall with strong precision balance

---

## 🌳 Feature Importance

Top important features:

- V12
- V17
- V14
- V9
- V10

---

## 🖥 Deployment

The trained model was serialized using Pickle and deployed using Streamlit.

### Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py