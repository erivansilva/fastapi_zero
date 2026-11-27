from fastapi import FastAPI

from routers import auth, users

app = FastAPI(version='1.0.0')

app.include_router(users.router)
app.include_router(auth.router)


@app.get('/')
async def read_root():
    return {'message': 'Olá mundo'}
