from fastapi import FastAPI

from router import diabetes_router
from schemas.diabetes_schemas import PatientData
# from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.include_router(diabetes_router.router)
# class PatientData(BaseModel):
#     first_name:str
#     last_name:str


origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           # quién puede hacer peticiones
    allow_credentials=True,
    allow_methods=["*"],             # permite todos los métodos: GET, POST, PUT, DELETE
    allow_headers=["*"],             # permite todas las cabeceras
)

@app.get("/")
async def root():
    return {"mensaje":"hola mundo"}

@app.post("/patient")
async def patient(data: PatientData):
    print("patient data init "+data.first_name)
    name_patient = data.first_name
    return {"patient": name_patient}