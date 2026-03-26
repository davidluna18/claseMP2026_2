from schemas.diabetes_schemas import DiabetesPatientData, PatientData
import pickle
import numpy as np


with open("RFDiabetesv132.pkl","rb") as file:
    model = pickle.load(file)

labels = ["Sano", "Enfermo"]

def diabetes_prediction(data:DiabetesPatientData):

    xin = np.array([
        data.pregnancies,
        data.glucose,
        data.bloodpressure,
        data.skinthickness,
        data.insulin,
        data.bmi,
        data.diabetespedigreefunction,
        data.age
    ]).reshape(1,8)

    prediction = model.predict(xin)
    print("xin shape ",xin.shape)
    print("prediction ", prediction[0])
    print("prediction label ", labels[prediction[0]])
    # prediction = "sano"

    return labels[prediction[0]]