from fastapi import APIRouter

from schemas.diabetes_schemas import DiabetesPatientData, DiabetesPatientOutput, PatientData
from services.diabetes_service import diabetes_prediction

router = APIRouter()

@router.post("/predict")
async def patient_predict(data: DiabetesPatientData):
    print("patient data ", data.first_name)
    # prediction = "sano"
    
    prediction = diabetes_prediction(data)

    result = DiabetesPatientOutput(
        prediction = prediction,
        first_name = data.first_name,
        last_name = data.last_name
        )
    
    return result