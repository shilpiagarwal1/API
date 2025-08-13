from fastapi import FastAPI

app=FastAPI()

@app.get("/shilpi")
def add(a:int,b:int):
    return a+b


print(add(3,4))



