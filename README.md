# Seoul Bike Sharing Demand Prediction

### Weather-Aware Urban Mobility: Predicting Bike-Sharing Demand Using Machine Learning

Machine learning-based hourly bike-sharing demand prediction using weather and calendar features.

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
│   └── bike_demand_model.pkl
│
├── notebooks/
│   └── bike_predication.ipynb
│
├── reports/
│   └── project report and figures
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

## Interactive Streamlit Application

The project includes an interactive Streamlit application that allows users to enter weather and calendar conditions and obtain an estimated hourly bike rental demand.

### Application Preview and Usage

1. Open the application in your browser.
2. Enter the required weather and calendar information.
3. Click the prediction button.
4. View the estimated hourly bike rental demand.

## Installation and Setup

### Step 1: Clone the Repository

Open Command Prompt or a terminal and run:

```bash
git clone https://github.com/vempadapuharshini-del/Seoul-Bike-Sharing-Demand-Prediction.git
```

Navigate into the project folder:

```bash
cd Seoul-Bike-Sharing-Demand-Prediction
```

### Step 2: Install Dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

### Step 3: Download the Trained Model

The trained Random Forest regression model is available as a GitHub Release asset.

**Model file:** `bike_demand_model.pkl`

[Download Trained Model (37.9 MB)](https://github.com/vempadapuharshini-del/Seoul-Bike-Sharing-Demand-Prediction/releases/download/v1.0.0/bike_demand_model.pkl)

After downloading, place the model file inside the `models/` directory.

Make sure the following file exists:

```text
models/bike_demand_model.pkl
```

### Step 4: Run the Streamlit Application

From the main project directory, run:

```bash
python -m streamlit run src/app.py
```

The application should open automatically in your browser.

If it does not open automatically, copy the local URL shown in the terminal (usually `http://localhost:8501`) and paste it into your browser.

## Common Errors and Troubleshooting

### 1. Python or `py` Command Not Recognised

**Error:**

```text
'py' is not recognized as an internal or external command
```

**Solution:**

Use `python` instead:

```bash
python --version
```

If Python is also not recognised, install Python and enable the option to add Python to PATH during installation.

### 2. Streamlit Command Not Recognised

**Error:**

```text
'streamlit' is not recognized as an internal or external command
```

**Solution:**

Instead of using `streamlit run src/app.py`, run:

```bash
python -m streamlit run src/app.py
```

### 3. Missing Python Libraries

**Error:**

```text
ModuleNotFoundError: No module named '...'
```

**Solution:**

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

### 4. Scikit-learn Model Compatibility Error

**Error:**

```text
AttributeError: Can't get attribute '_RemainderColsList'
```

**Possible cause:**

The saved machine learning model may have been created using a different Scikit-learn version.

**Solution:**

Install the compatible version used for this project:

```bash
python -m pip install scikit-learn==1.6.1
```

Restart the application:

```bash
python -m streamlit run src/app.py
```

### 5. Trained Model File Not Found

**Error:**

```text
FileNotFoundError: bike_demand_model.pkl
```

**Solution:**

1. Download `bike_demand_model.pkl` from the GitHub Release.
2. Create the `models` directory if it does not exist.
3. Place the downloaded model inside `models/`.
4. Check that the filename is exactly `bike_demand_model.pkl`.
5. Restart the application.

### 6. Application Does Not Open

**Solution:**

1. Make sure you are inside the main project directory.
2. Check that `src/app.py` exists.
3. Check that the trained model is inside the `models` folder.
4. Read any error message displayed in Command Prompt.
5. Stop an existing Streamlit process by pressing `Ctrl + C`.
6. Start the application again:

```bash
python -m streamlit run src/app.py
```

### 7. Application Does Not Respond to Changed Inputs

**Solution:**

1. Change the input values.
2. Click the prediction button again.
3. Make sure you are running the latest version of `app.py`.
4. If the application does not update, stop it using `Ctrl + C` and restart it.

**Note:** Different input values may sometimes produce the same prediction because a Random Forest model can assign different inputs to the same prediction region.

## Future Improvements

- Integrate real-time weather information.
- Explore additional machine learning algorithms.
- Evaluate the model on data from other cities.
- Investigate time-series forecasting methods.
- Improve the interactive application and user experience.

## Author

**Harshini Vempadapu**

MSc Data Science, AI and Digital Business

GISMA University of Applied Sciences
