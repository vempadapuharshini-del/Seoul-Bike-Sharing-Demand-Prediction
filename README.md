# Seoul-Bike-Sharing-Demand-Prediction
Machine learning-based hourly bike-sharing demand prediction using weather and calendar features.
# Weather-Aware Urban Mobility: Predicting Bike-Sharing Demand Using Machine Learning

## Project Overview

This project develops a machine learning system to predict hourly bike-sharing demand using weather conditions and calendar-related features.

The objective is to understand how environmental and temporal factors influence bicycle rental demand and build a predictive model that can support urban mobility planning and bike-sharing resource management.

## Dataset

**Dataset:** Seoul Bike Sharing Demand

**Source:** UCI Machine Learning Repository

**Dataset URL:** https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand

The dataset contains hourly bike rental records along with weather conditions, seasons, holidays and functioning-day information.

**Target variable:** `Rented Bike Count`

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Google Colab

## Project Structure

```text
Seoul-Bike-Sharing-Demand-Prediction/
│
├── models/
│   └── (trained model stored externally)
│
├── notebooks/
│   └── bike_predication.ipynb
│
├── reports/
│   └── (project report and figures)
│
├── src/
│   └── app.py
│
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Methodology

1. Dataset collection and exploration.
2. Data quality assessment and preprocessing.
3. Feature engineering using date and time information.
4. Exploratory data analysis and visualisation.
5. Chronological training and testing split.
6. Baseline model development.
7. Random Forest regression model training.
8. Model evaluation and feature importance analysis.
9. Interactive prediction application development using Streamlit.

## Model Performance

The Random Forest model achieved the following results on the chronological test dataset:

| Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 229.11 |
| Root Mean Squared Error (RMSE) | 328.15 |
| R² Score | 0.70 |

The model performed better than the mean-based baseline model.

## Interactive Application

A Streamlit application allows users to enter weather and calendar conditions and obtain an estimated hourly bike rental demand.

## Installation

Clone the repository:

```bash
git clone https://github.com/vempadapuharshini-del/Seoul-Bike-Sharing-Demand-Prediction.git
cd Seoul-Bike-Sharing-Demand-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

The trained model file is stored externally because it exceeds GitHub's browser upload limit.

Download `bike_demand_model.pkl` from the project Google Drive link (to be added), and place it in the `models/` folder.

Then run:

```bash
streamlit run src/app.py
```

## Future Improvements

- Integrate real-time weather information.
- Explore additional machine learning algorithms.
- Evaluate the model on data from other cities.
- Investigate time-series forecasting methods.

## Author

**Harshini Vempadapu**

M516 – Business Project  
Big Data and Artificial Intelligence
