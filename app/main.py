from fastapi import FastAPI

from app.routers.customers import router as customers_router

app = FastAPI(
    title="AI FastAPI CI/Security Demo",
    version="1.0.0",
    description=(
        "A small FastAPI project that demonstrates CI (tests/lint) and security gates "
        "(secret + dependency + static security scanning)."
    ),
)


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok"}


app.include_router(customers_router)
