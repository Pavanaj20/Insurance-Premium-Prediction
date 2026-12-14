from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.prediction_response import PredictionResponse
from model.predict import predict_output, model
from schema.user_input import User

#Make an object of FastAPI
app = FastAPI()

@app.get('/')
def home():
    return {"message" : "Insurance Premium Prediction API"}

@app.get('/health')
def health():
    return{
        'status': 'ok',
        'version': '1.0.0',
        'model_loaded': model is not None
    }

@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: User):

    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'Income_LPA': data.Income_LPA,
        'Occupation': data.Occupation
    }

    try:
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content={'response': prediction})

    except Exception as e:
        return JSONResponse(status_code=500, content={'message': str(e)})

