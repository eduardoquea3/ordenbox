from fastapi import FastAPI

import utils.transport
import utils.session
app = FastAPI(title="notification-service")


@app.get("/")
def health() -> dict[str, str]:
    return {"service": "notification-service", "status": "ok"}
