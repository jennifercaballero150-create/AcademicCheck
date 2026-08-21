from fastapi import FastAPI

app = FastAPI(title="AcademicCheck API")

@app.get("/")
def root():
    return {"application":"AcademicCheck","status":"running"}
