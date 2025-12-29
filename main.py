#Our App Entry Point
# service will have logic
#routers folder create routes in our api

# Application Entry Point
from app.api import app
import uvicorn

if __name__ == "__main__":
    # ASGI Web Server
    uvicorn.run(
        "app.api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )