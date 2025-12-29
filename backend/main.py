import io
from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
import qrcode
import uvicorn


app = FastAPI()

origins = [
    "http://localhost:3000",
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


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)