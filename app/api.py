from fastapi import FastAPI # importing FastApi Class
from routers import metrics ,aws

app = FastAPI(
    tittle="Internal Devops Utility API",
    description="This is an Internal API Utitlities App for Monitoring metrics, AWS Usage, Log Analysis, etc",
    version="1.0.0", #cementic versioning
    doc_url="/docs",
    redoc_url="/redoc"
)

@app.get("/")
def hello():
    """
    This is Hello API
    """
    return{"Message":"Hello World, This is Dhiraj Borawat"}

app.include_router(metrics.router)
app.include_router(aws.router, prefix="/aws")