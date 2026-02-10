from fastapi import FastAPI, Header, HTTPException
import redis

app = FastAPI()
r = redis.Redis(host='localhost', port=6379, db=0)

@app.post("/pay")
def process_payment(idempotency_key: str = Header(None)):
    if not idempotency_key:
        raise HTTPException(status_code=400, detail="Missing Key")

    if r.exists(idempotency_key):
        return {"status": "Already Processed", "msg": "Paise phly he ja chuky han"}

    r.setex(idempotency_key, 86400, "done")
    return {"status": "SUCCESS", "msg": "Easypaisa Successfull"}
