from fastapi import FastAPI
from .routers import router
from .settings import settings

app = FastAPI(debug=False)
app.include_router(router=router)
