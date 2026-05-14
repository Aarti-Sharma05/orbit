from fastapi import FastAPI,HTTPException
from fastapi.middleware import cors
from fastapi.responses import Response
from app.routes import auth,organization,project,milestone,work_item,history
from app.core.exceptions import http_exception,validation_exception,exception
from fastapi.exceptions import ValidationException


app = FastAPI(
    title= "Orbit Project Management System",
    version="1.0.0"
)

app.add_middleware(
    cors.CORSMiddleware
)

# Global Exception Handler
app.add_exception_handler(HTTPException,http_exception)
app.add_exception_handler(ValidationException,validation_exception)
app.add_exception_handler(Exception,exception)


# Routes 
app.include_router(auth.router)
app.include_router(organization.router)
app.include_router(project.router)
app.include_router(milestone.router)
app.include_router(work_item.router)
app.include_router(history.router)


@app.get("/")
def health_check():
    return Response("Backend routes working",status_code=200)