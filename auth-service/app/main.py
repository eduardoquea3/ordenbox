from fastapi import FastAPI

import utils.transport
import utils.session
app = FastAPI(title="auth-service")


@app.get("/")
def health() -> dict[str, str]:
    return {"service": "auth-service", "status": "ok"}
