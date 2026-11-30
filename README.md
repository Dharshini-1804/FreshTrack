
# 🥗 FreshTrack
### AI-Powered Food Inventory and Waste Reduction System

FreshTrack is an AI-powered food inventory management application designed to help users track food items, monitor expiry dates, reduce food waste, and make better food consumption decisions.

## ✨ Features

- **Food Inventory Management:** Add, view, and delete food items.
- **Expiry Tracking:** Automatically calculate remaining shelf life.
- **Expiry Notifications:** Display alerts for expired and soon-to-expire food.
- **Notification History:** Store previous expiry alerts.
- **AI Food Waste Prediction:** Estimate food-waste risk using a machine learning model.
- **Smart Consumption Recommendations:** Suggest which food items should be used first.
- **Colorful Dashboard:** Display inventory summaries and expiry status.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- SQLite
- Plotly
- Joblib

## 🤖 Machine Learning

FreshTrack uses a Random Forest Classifier trained on a food-related dataset.

The model predicts three dataset-defined risk categories:

- Low Risk
- Medium Risk
- High Risk

**Note:** Predictions are experimental estimates based on the training dataset. They are not guarantees of actual household food waste.

## 📁 Project Structure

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
│   └── freshtrack_model.pkl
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

### 2. Open the project folder

```bash
cd FreshTrack
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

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

## 🎯 Project Objective

The main objective of FreshTrack is to help users manage food inventory efficiently, identify items approaching expiry, and reduce avoidable food waste through data-driven recommendations.

## 🔮 Future Improvements

- Mobile application support
- Background push notifications
- Barcode-based food entry
- Personalized consumption recommendations
- Improved real-world food waste prediction

## 👩‍💻 Developer

**Dharshini P J**

B.Tech Artificial Intelligence and Data Science

GitHub: https://github.com/Dharshini-1804

---

⭐ If you find this project interesting, consider giving it a star!
