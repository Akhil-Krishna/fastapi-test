from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.post("/webhook")
async def webhook(request: Request):
    payload = await request.json()
    print(payload)

    return JSONResponse(
        status_code=200,
        content={"text": "Webhook registered successfully"}
    )

@app.get("/")
def health():
    return {"status": "ok"}
