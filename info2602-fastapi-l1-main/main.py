from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
def hello_world():
    return 'Hello, World!'

### New Function
@app.get('/students')
async def get_students():
    return data
### End of new function

@app.get('/students/{id}')
async def get_student(id):
  for student in data: 
    if student['id'] == id: # Only return the student if the ID matches
      return student
    
@app.get('/students')
async def get_students(pref=None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref: # select only the students with a given meal preference
              filtered_students.append(student) # add match student to the result
        return filtered_students
    return data

#Exercise 1
@app.get('/stats')
async def calc_stats():
   pref_chicken = 0
   pref_veg = 0
   pref_fish = 0
   cs_sp = 0
   cs_maj = 0
   it_sp = 0
   it_maj = 0
   for student in data:
      #Count meal prefences
      if student['pref'] == "Chicken":
         pref_chicken+=1
      elif student['pref'] == "Vegetable":
         pref_veg+=1
      elif student['pref'] == "Fish":
         pref_fish+=1
      
      #Count programme choices
      if student["programme"] == "Computer Science (Special)":
         cs_sp+=1
      elif student["programme"] == "Computer Science (Major)":
         cs_maj+=1
      elif student["programme"] == "Information Technology (Special)":
         it_sp+=1
      elif student["programme"] == "Information Technology (Major)":
         it_maj+=1
    
    #Display Sum
   return {
       "meal_preferences": {
        "Chicken: ": pref_chicken,
        "Vegetable: ": pref_veg,
        "Fish: ": pref_fish
       },

       "programmes": {
        "Computer Science (Special)": cs_sp,
        "Computer Science (Major)": cs_maj, 
        "Information Technology (Special)": it_sp,
        "Information Technology (Major)": it_maj
       },
    }

#Excersie 2
@app.get('/add/{a}/{b}')
async def add_num(a: float, b: float):
   result = a + b
   return{"result":result}

@app.get('/subtract/{a}/{b}')
async def sub_num(a: float, b: float):
   result = a - b
   return{"result":result}

@app.get('/multiply/{a}/{b}')
async def mul_num(a: float, b: float):
   result = a * b
   return{"result":result}

@app.get('/divide/{a}/{b}')
async def div_num(a: float, b: float):
   if b == 0:
    return{"error": "divison by zero is defined"}
   result = a / b
   return{"result":result}