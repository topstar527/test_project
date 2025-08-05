from fastapi import FastAPI
from app.routers import user_router
from app.routers import application_router
from app.routers import company_router
from app.routers import role_router
from fastapi.middleware.cors import CORSMiddleware

# Add the CORS middleware
app = FastAPI(title="User Provisioning API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(user_router)
app.include_router(role_router)
app.include_router(company_router)
app.include_router(application_router)
