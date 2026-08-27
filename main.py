from fastapi import FastAPI
app = FastAPI()

patients = ["Rahul", "Sneha", "Arjun", "Priya", "Kiran"]

ages = [25, 32, 40, 28, 35]

rooms = [101, 102, 103, 104, 105]

#GET - DISPLAY ALL DETAILS
@app.get("/patients")
def display_details():
    result = []
    for i in range(len(patients)):
        result.append({
            "patient" : patients[i],
            "age" : ages[i],
            "room no" : rooms[i]
        })
    return result

#GET - SEARCH PATIENT
@app.get("/patients/{patient_name}")
def search_patient(patient_name:str ):
    if patient_name in patients:
        index = patients.index(patient_name)
        return {
            "patient" : patients[index],
            "age" : ages[index],
            "room no" : rooms[index]
        }
    return {"message" : "Patient not found"}

#PUT - UPDATE ROOM
@app.put("/patients/{patient_name}/room")
def update_room(patient_name: str , new_room: int):
    if patient_name in patients:
        index = patients.index(patient_name)
        rooms[index] = new_room
        return {
            "patient" : patients[index],
            "age" : ages[index],
            "room no" : rooms[index]
        }
    return {"message" : "Patient not found"}


#PUT - UPDATE AGE
@app.put("/patients/{patient_name}/age")
def update_age(patient_name:str , new_age:int ):
    if patient_name in patients:
        index = patients.index(patient_name)
        ages[index] = new_age
        return {
            "patient" : patients[index],
            "age" : ages[index],
            "room no" : rooms[index]
        }
    return {"message" : "Patient not found"}

#DELETE PATIENT
@app.delete("/patients/{patient_name}")
def delete_patient(patient_name:str):
    if patient_name in patients:
        index = patients.index(patient_name)
        deleted_patient = patients.pop(index)
        deleted_age = ages.pop(index)
        deleted_room = rooms.pop(index)
        return {
            "message" : f"{patient_name} deleted succesfully",
             "patient" : deleted_patient,
            "age" : deleted_age,
            "room no" : deleted_room
        }
    return {"message" : "Patient name not found!"}
            
            
            
            