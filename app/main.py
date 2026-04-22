from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import bills

app = FastAPI(title="Billing System API")

# Enable CORS so frontend can communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include billing routes
app.include_router(bills.router, prefix="/api", tags=["Bills"])
