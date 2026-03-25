from fastapi import FastAPI
import uvicorn


from routers.commandes import router as commandes_router

app = FastAPI(title="Exercice FastAPI",version="1.0.0",description="Validation FASTAPI")


app.include_router(commandes_router)

if __name__ == "__main__":
    uvicorn.run("main:app",port=8000,reload=True)