# crop_field
# Crop Yield Prediction Using Machine Learning

## Project Overview
This project predicts crop yield based on agricultural factors using Machine Learning. It helps estimate crop production by considering factors such as crop type, season, state, area, annual rainfall, fertilizer and pesticide usage.

A Random Forest Regression algorithm is used to train the model and predict crop yield.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Gradio
- Jupyter Notebook

## Machine Learning Algorithm
- Random Forest Regressor

## Dataset
The dataset used for this project is `crop_yield.csv`.

It contains agricultural information such as:
- Crop
- Season
- State
- Area
- Annual Rainfall
- Fertilizer
- Pesticide
- Yield
- Production

## Project Files

- `crop_yield.csv` – Dataset used for model training.
- `model_train.ipynb` – Jupyter Notebook containing data preprocessing and model training.
- `crop_pield.py` – Python file containing the Gradio application.
- `README.md` – Project documentation.
- `crop_yield_model.pkl` – Trained machine learning model.

## Model Training
The dataset is loaded and preprocessed using Pandas and Scikit-learn.

Categorical features are converted using OneHotEncoder. A Random Forest Regressor model is trained using the processed dataset.

The trained model is saved as a Pickle file for future predictions.

## Prediction Application
A Gradio interface is developed to allow users to enter agricultural details and predict crop yield.

Users can provide input values such as crop, season, state, area, rainfall, fertilizer and pesticide usage.

The application displays the predicted crop yield and variety information.

