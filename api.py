from fastapi import FastAPI
from menu import list_parts
app = FastAPI()
@app.get("/")

def First_API():
    
    return {"message" : "ok"}


# @app.get("/parts")
# def items():
#     return list_parts()




@app.get("/parts")
def record():
    rows = list_parts()
    result = []
    for row in rows:
        result.append({"supplier": row[0], "part": row[1], "quantity": row[2] })
    return result