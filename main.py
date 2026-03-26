from fastapi import FastAPI

from router import diabetes_router
from schemas.diabetes_schemas import PatientData
# from pydantic import BaseModel

app = FastAPI()

app.include_router(diabetes_router.router)
# class PatientData(BaseModel):
#     first_name:str
#     last_name:str

@app.get("/")
async def root():
    return {"mensaje":"hola mundo"}

@app.post("/patient")
async def patient(data: PatientData):
    print("patient data init "+data.first_name)
    name_patient = data.first_name
    return {"patient": name_patient}