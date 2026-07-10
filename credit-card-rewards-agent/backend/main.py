from fastapi import FastAPI

from backend.api_routes import router


app = FastAPI(

    title="Credit Card Rewards Agent",

    version="1.0.0"
)


app.include_router(

    router,

    prefix="/api"
)


@app.get("/")
def health():

    return {

        "status": "healthy",

        "service": "credit-card-rewards-agent"
    }