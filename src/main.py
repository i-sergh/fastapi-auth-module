from fastapi import FastAPI
from auth.endpoints.auth import router as auth_router

app = FastAPI(
    title="CHATS"
)


app.include_router(auth_router)

@app.get("/ping")
def ping():
    return {"result": "pong"}



if __name__ == "__main__":
    import uvicorn
    from sys import argv

    flag = ''
    if len(argv) > 1 and argv[1] == 'docker':
        uvicorn.run("main:app", host="0.0.0.0", port=80, reload=True)
    else:
        uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)