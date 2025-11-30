import uvicorn
from fastapi import FastAPI
from server.auth.routes import router as auth_router
from server.docs.routes import router as docs_router
from server.chat.routes import  router as chat_router

app=FastAPI(debug=True)

app.include_router(auth_router)
app.include_router(docs_router)
app.include_router(chat_router)

@app.get("/health")
def health_check():
    return {"message":"OK"}
