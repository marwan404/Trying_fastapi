import io
from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
import qrcode
import uvicorn


app = FastAPI()

origins = [
    "https://trying-fastapi.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get(
    "/get_qr",
    responses={200: {"content": {"image/png": {}}}},
    response_class=Response
)
def get_qr(text: str):
    qr = qrcode.make(text)
    buf = io.BytesIO()
    qr.save(buf, format="PNG")
    return Response(content=buf.getvalue(), media_type="image/png")
