from fastapi import FastAPI
app=FastAPI(title="calci")

@app.get("/")
def home():
    return{"welcome to calci app"}
@app.get("/add")
def add(a:int,b:int):
    return{"addition":a+b}
@app.get("/sub")
def sub(a:int,b:int):
    return{"result":a-b}
@app.get("/mul")
def mul(a:int,b:int):
    return{"result":a*b}
