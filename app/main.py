from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.responses import RedirectResponse

from app.core.exceptions import (
    http_exception_handler,
    validation_exception_handler,
    general_exception_handler
)
from app.core.config import settings
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Routers
from app.routers.users import router as users_router, dashboard_router
from app.routers.auth import router as auth_router
from app.routers.books import router as books_router
from app.routers.categories import router as categories_router
from app.routers.bookings import router as bookings_router
from app.routers.borrow import router as borrow_router
from app.routers.reviews import router as reviews_router
from app.routers.donations import router as donation_router
from app.routers.featured import router as featured_router
from app.routers.settings import router as settings_router
from app.routers.notifications import router as notification_router

# ===== FastAPI app instance =====
app = FastAPI(title="📚 LMSBS-Fastapi")

# ===== Exception Handlers =====
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

# ===== CORS Middleware =====
origins = [
    "http://localhost:3000",  
    "http://localhost:5173",  
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== Include Routers =====
app.include_router(auth_router, prefix="/api/v1/auth")
app.include_router(users_router) # Prefix /api/v1/users is inside the router
app.include_router(dashboard_router) # Prefix /api/v1/dashboard is inside the router
app.include_router(books_router, prefix="/api/v1/book")
app.include_router(categories_router, prefix="/api/v1/categories")
app.include_router(bookings_router, prefix="/api/v1/bookings")
app.include_router(borrow_router, prefix="/api/v1/borrow")
app.include_router(reviews_router, prefix="/api/v1/reviews")
app.include_router(donation_router, prefix="/api/v1/donations")
app.include_router(featured_router) # Prefix handling might vary
app.include_router(settings_router, prefix="/api/v1/admin-settings")
app.include_router(notification_router, prefix="/api/v1/notifications")

# ===== Serve Media Files =====
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) 
MEDIA_DIR = os.path.join(BASE_DIR, "media")  
app.mount("/media", StaticFiles(directory=MEDIA_DIR), name="media")

# ===== Root endpoint redirects to Swagger =====
@app.get("/", include_in_schema=False)
async def root_redirect():
    return RedirectResponse(url="/docs")

# ===== Custom OpenAPI with JWT security =====
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="📚 LMSBS-Fastapi",
        version="1.0.0",
        description="LMS API with JWT Bearer Auth",
        routes=app.routes,
    )

    if "components" not in openapi_schema:
        openapi_schema["components"] = {}

    # JWT security scheme
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "Paste JWT token here with **Bearer** prefix"
        }
    }

    # Apply security to all endpoints
    for path in openapi_schema["paths"]:
        for method in openapi_schema["paths"][path]:
            openapi_schema["paths"][path][method]["security"] = [{"BearerAuth": []}]

    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi
