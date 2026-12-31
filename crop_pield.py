
import pandas as pd
import pickle
import gradio as gr

with open("crop_yield_model.pkl", "rb") as file:
    saved_data = pickle.load(file)

model = saved_data["model"]

crops = saved_data["crops"]
seasons = saved_data["seasons"]
states = saved_data["states"]

def predict_yield(crop, year, season, state,
                  area, rainfall, fertilizer, pesticide):

    input_data = pd.DataFrame({
        "Crop": [crop],
        "Crop_Year": [int(year)],
        "Season": [season],
        "State": [state],
        "Area": [area],
        "Annual_Rainfall": [rainfall],
        "Fertilizer": [fertilizer],
        "Pesticide": [pesticide]
    })

    prediction = model.predict(input_data)

    return f"Predicted Crop Yield: {prediction[0]:.4f}"

demo = gr.Interface(

    fn=predict_yield,

    inputs=[
        gr.Dropdown(choices=crops, label="Select Crop"),

        gr.Number(label="Crop Year", value=2020),

        gr.Dropdown(choices=seasons, label="Select Season"),

        gr.Dropdown(choices=states, label="Select State"),

        gr.Number(label="Area"),

        gr.Number(label="Annual Rainfall"),

        gr.Number(label="Fertilizer"),

        gr.Number(label="Pesticide")
    ],

    outputs=gr.Textbox(label="Prediction Result"),

    title="Crop Yield Prediction System",

    description="Predict crop yield using Machine Learning - Random Forest Regression."
)

if __name__ == "__main__":
    demo.launch()
