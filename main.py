from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, AWS CI/CD BEANSTALK!"}


@app.get("/health")
def health():
    return {"status": "ok"}
