from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()

@app.get("/")
def greet():
    return {"message": "hello"}

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data

@app.get('/view')
def view():
    data = load_data()

    return data

# 🧠 What is Path in FastAPI?

# Path is used to:

# 👉 Add validation, constraints, and metadata to path parameters

# 🟢 Basic Example (without Path)
# @app.get("/items/{item_id}")
# def get_item(item_id: int):
#     return {"item_id": item_id}

# Here:

# item_id is a path parameter
# FastAPI automatically converts it to int
# 🔥 With Path (Advanced Control)
# from fastapi import FastAPI, Path

# app = FastAPI()

# @app.get("/items/{item_id}")
# def get_item(
#     item_id: int = Path(..., title="Item ID", ge=1, le=100)
# ):
#     return {"item_id": item_id}
# 🔍 What does this mean?
#       item_id: int = Path(..., ge=1, le=100)
#       Breakdown:
#           ... → Required field
#           ge=1 → Greater than or equal to 1
#           le=100 → Less than or equal to 100
#           title="Item ID" → Adds description in Swagger UI


#get patient by id
@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', examples='P001')):
    # load all the patients             ... = required
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='Patient not found')


    

#sort data by height/weight/bmi
@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='Sort on the basis of height, weight or bmi'), order: str = Query('asc', description='sort in asc or desc order')):

    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order select between asc and desc')
    
    data = load_data()

    sort_order = True if order=='desc' else False

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data