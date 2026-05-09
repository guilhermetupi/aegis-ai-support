from app.api.v1.router import router_v1
from app.core.middleware import add_process_time_header, add_request_id_header

from fastapi import FastAPI

app = FastAPI()

app.middleware("http")(add_request_id_header)
app.middleware("http")(add_process_time_header)

app.include_router(router_v1)
