# Network Intrusion Detection System Using Machine Learning

This project detects whether network traffic is normal or an attack using machine learning models.

## 📊 Dataset
The dataset contains approximately 22,500 records and 42 features representing network traffic.

## ⚙️ Preprocessing
- Removed duplicate records  
- Converted multi-class labels into binary (normal vs attack)  
- Applied one-hot encoding on categorical features  

## 🤖 Models Used
- Logistic Regression  
- Decision Tree  
- Random Forest  
- Gradient Boosting  
- KNN  

## 🏆 Final Model
Random Forest Classifier achieved the best performance with:
- Accuracy ≈ 98.9%  
- Precision ≈ 99.1%  
- Recall ≈ 98.8%  
- F1 Score ≈ 98.9%  

## 🚀 Web Application
A Streamlit app was built to detect whether a given network input is normal or malicious.

## 🛠️ Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Streamlit, VS Code

## ▶️ How to Run
```bash
pip install -r requirements.txt
streamlit run app.py

📌 Conclusion

This project demonstrates how machine learning can be effectively used for cybersecurity and intrusion detection.