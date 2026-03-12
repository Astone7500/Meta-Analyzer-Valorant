from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.overview import router as overview_router
from app.api.maps import router as maps_router
from app.api.comps import router as comps_router

app = FastAPI(title="Valorant Meta Analyzer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(overview_router)
app.include_router(maps_router)
app.include_router(comps_router)


@app.get("/")
def root():
    return {"message": "Valorant Meta Analyzer API is running"}


@app.get("/api/health")
def health():
    return {"status": "ok"}