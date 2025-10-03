from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import health, jobs, tasks, integrations_graph, test
from app.scheduler import start_scheduler
from app.db.base import Base
from app.db.session import engine

app = FastAPI(title="Proje Asistanı")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(jobs.router)
app.include_router(tasks.router)
app.include_router(integrations_graph.router)
app.include_router(test.router)

@app.on_event("startup")
def on_startup():
    # Veritabanı tablolarını oluştur
    Base.metadata.create_all(bind=engine)
    # Zamanlayıcıyı başlat
    start_scheduler()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

