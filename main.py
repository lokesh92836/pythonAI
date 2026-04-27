from fastapi import FastAPI, HTTPException
from pydantic import BaseModel,Field
from typing import Optional,List

app=FastAPI()
class Stupdate(BaseModel):
    name: str=Field(min_length=2,max_length=100)
    age: int= Field(gt=5,lt=151)
    city:str=Field(default="unknown",max_length=50)

class Response(BaseModel):
    name:str
    city:str

stds=[{"id": 1, "name": "lokesh", "age":18, "city": "chinnagopanapalii"},
      {"id": 2, "name": "nikil", "age":34, "city":"kuppam"},
      {"id": 3, "name":"palani", "age":45, "city":"gudupalli"},
      {"id": 4, "name":"rajesh", "age":56, "city":"mallamur"}
      ]
@app.get("/")
def home():
    return{ "message":"Hello this is my server"}

@app.get("/stds",response_model=List[Response])
def get_all_stds():
    return stds

@app.get("/stds/{st_id}",response_model=Response)
def get_st(st_id: int):
    for student in stds:
        if student["id"]== st_id:
            return student
    raise HTTPException(status_code=404, detail=f"Student with id {st_id} not found")

@app.put("/stds/{st_id}")
def update_st(st_id:int, st: Stupdate):
    for i,student in enumerate(stds):
        if student["id"] == st_id:
            stds[i]={
                "id":st_id,
                "name":st.name,
                "age":st.age,
                "city":st.city
            }
            return stds[i]
    raise HTTPException(status_code=404, detail=f"Student with id {st_id} not found")  

@app.delete("/stds/{st_id}")
def delete_st(st_id:int):
    for i,student in enumerate(stds):
        if student["id"]== st_id:
            deleted = stds.pop(i)  
            return{"error": "404 not found"}
    raise HTTPException(status_code=404, detail=f"Student with id {st_id} not found")  

@app.get("/stds")
def get_stds(city: Optional[str] = None, limit: int = 10):
    result = stds

    if city:
        result = [s for s in result if s["city"] == city]

    return result[:limit]


    

     




 
