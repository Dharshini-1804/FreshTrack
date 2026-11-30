
# 🥗 FreshTrack
### AI-Powered Food Inventory and Waste Reduction System

<p align="center">
  An intelligent food inventory management application designed to reduce food waste through expiry tracking, smart recommendations, and machine learning.
</p>

<p align="center">
  🚀 <a href="https://freshtrack-ttlgvgsp2vefc8wjbbsjeh.streamlit.app/">Live Demo</a> |
  💻 <a href="https://github.com/Dharshini-1804/FreshTrack">GitHub Repository</a>
</p>

---

## 📌 About the Project

FreshTrack is an AI-powered food inventory management system that helps users manage food items, monitor expiry dates, identify items that need immediate attention, and make better consumption decisions.

The application combines inventory management, automated expiry alerts, and machine learning-based food waste risk estimation in one platform.

## ✨ Key Features

- **Food Inventory Management:** Add, view, and delete food items.
- **Expiry Date Tracking:** Automatically calculate the remaining days before expiry.
- **Expiry Notifications:** Display alerts for expired and soon-to-expire food items.
- **Notification History:** Maintain a record of previous expiry alerts.
- **AI Food Waste Prediction:** Estimate food waste risk using a trained machine learning model.
- **Smart Consumption Recommendations:** Identify food items that should be consumed first.
- **Interactive Dashboard:** Display inventory summaries and food expiry status.

## 🖥️ Application Preview

Visit the live application:

https://freshtrack-ttlgvgsp2vefc8wjbbsjeh.streamlit.app/

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| SQLite | Inventory and notification storage |
| Matplotlib | Data visualization |
| Plotly | Interactive visualization |
| Joblib | Model serialization |

## 🤖 Machine Learning

FreshTrack uses a **Random Forest Classifier** to estimate food waste risk.

### Risk Categories

- 🟢 Low Risk
- 🟡 Medium Risk
- 🔴 High Risk

### Model Development

1. Dataset collection
2. Data cleaning and preprocessing
3. Feature selection
4. Model training
5. Model evaluation
6. Model serialization using Joblib
7. Integration with the Streamlit application

**Note:** The model estimates dataset-defined risk categories. These predictions are experimental and should not be interpreted as verified predictions of actual household food waste.

## 📂 Project Structure

```text
FreshTrack/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── .gitkeep
│
├── models/
│   └── freshtrack_model.joblib
│
└── src/
    ├── database.py
    ├── notifications.py
    ├── prediction.py
    ├── prepare_data.py
    └── train_model.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Dharshini-1804/FreshTrack.git
```

### 2. Navigate to the project folder

```bash
cd FreshTrack
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎯 Project Objectives

- Improve food inventory management.
- Reduce avoidable food waste.
- Help users identify food items approaching expiry.
- Provide data-driven food waste risk estimates.
- Encourage better food consumption decisions.

## 🔮 Future Improvements

- Mobile application support.
- Background push notifications.
- Barcode-based food entry.
- Personalized consumption recommendations.
- Improved real-world food waste prediction.

## 👩‍💻 Developer

**Dharshini P J**

B.Tech Artificial Intelligence and Data Science

GitHub: https://github.com/Dharshini-1804

---

⭐ If you find this project interesting, consider giving the repository a star!

