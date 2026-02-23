from fastapi import FastAPI
from database import engine, Base
import models
from routers import departments, tokens

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(departments.router, prefix="/departments", tags=["Departments"])
app.include_router(tokens.router, prefix="/tokens", tags=["Tokens"])