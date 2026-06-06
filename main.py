from fastapi import FastAPI
from routers.analyze import router as analyze_router

app = FastAPI(title='Support Ops Intelligence', version='1.0.0')
app.include_router(analyze_router)

@app.get('/')
async def root():
    return {'status':'healthy'}
