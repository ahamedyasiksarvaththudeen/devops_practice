from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to DevOps practice with FastAPI!"}

@app.get("/about")
def about():
    return {"message": "About the git and github"}

@app.get("/contact")
def contact():
    return {"message": "Contact Page"}