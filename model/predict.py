import pickle
import pandas as pd

#First we will import our ML model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

#Get class labels from model (important for matching probabilities to class names)
class_labels = model.classes_.tolist()   #Predict classes have been removed here: High, Medium, Low

def predict_output(user_input: dict):

    df = pd.DataFrame([user_input])

    # Predict the class: Low, Medium or High
    predicted_class = model.predict(df)[0]

    #Get probabilities for all classes
    probability = model.predict_proba(df)[0]
    confidence = max(probability)

    #Create mapping: {class_name: probability}
    class_probs = dict(zip(class_labels, map(lambda p: round(p, 4),  probability)))

    return {
        "predicted_category" : predicted_class,
        "confidence" : round(confidence, 4),
        "class_probabilities" : class_probs
    }





