SmartPlacement AI
📌 Overview

SmartPlacement AI is an end-to-end Machine Learning web application designed to predict a student's expected salary package based on academic performance, technical skills, and extracurricular achievements.

The system uses a trained regression model and provides real-time predictions through an interactive Streamlit web interface.

This project demonstrates a complete ML pipeline including data preprocessing, feature engineering, model training, evaluation, and deployment.

🎯 Problem Statement

Students often lack clarity about their expected placement outcomes. SmartPlacement AI aims to provide data-driven insights by estimating salary packages based on measurable academic and skill-based parameters.

✨ Key Features
📊 Predicts student salary package using ML model
🧠 Data-driven decision making based on multiple features
🌐 Interactive web interface using Streamlit
⚡ Real-time predictions
🔁 End-to-end ML workflow implementation
📥 Input Features

The model considers the following parameters:

Age
Gender
CGPA
Branch
College Tier
Internships Completed
Projects Count
Certifications Count
Coding Skill Score
Aptitude Score
Communication Skill Score
🛠️ Tech Stack
Python
Pandas, NumPy
Scikit-learn
Joblib
Streamlit
🧠 Machine Learning Workflow
Data Collection (student_placement.csv)
Data Cleaning & Preprocessing
Feature Engineering
Model Training (Regression Model)
Model Evaluation (R² Score, MAE)
Model Serialization using Joblib
Web App Development using Streamlit
📁 Project Structure
SmartPlacement-AI/
│
├── app.py
├── models/
│   └── salary_predictor.pkl
├── notebooks/
├── src/
├── student_placement.csv
├── requirements.txt
├── README.md
🚀 How to Run This Project
1. Clone the repository
git clone https://github.com/your-username/SmartPlacement-AI.git
cd SmartPlacement-AI
2. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3. Install dependencies
pip install -r requirements.txt
4. Run the application
streamlit run app.py
📊 Model Performance
Model Type: Regression
Evaluation Metrics: R² Score, Mean Absolute Error (MAE)
Objective: Minimize prediction error in salary estimation
📸 Demo

(Add screenshots of your Streamlit app here)

Example:

Home Page
Input Form
Prediction Result
🔮 Future Improvements
Placement probability prediction model
Resume analysis using NLP
Skill gap analysis & recommendations
Interview preparation assistant
Cloud deployment (AWS / Streamlit Cloud)
👨‍💻 Author

Priya Chauhan
B.Tech CSE (AI/ML Enthusiast)

📌 Note

This project is built for learning and demonstration purposes and is not intended for real-world salary prediction accuracy.

⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!