import requests

url = "http://127.0.0.1:5000/predict"

# Sample students
students = [
    {   # PASS case
        "School Name": "School A",
        "Class": "10",
        "Years": "2022-2021",
        "Religion": "Islam",
        "Kurdish": 80,
        "Arabic": 70,
        "English": 90,
        "Math": 85,
        "Physic": 75,
        "Chemistry": 80,
        "Biology": 70,
        "Computer": 95,
        "History": 60,
        "Geography": 70,
        "Economics": 65,
        "Sociology": 75,
        "philosophy": 80,
        "Science": 85
    },
    {   # FAIL case
        "School Name": "School B",
        "Class": "10",
        "Years": "2022-2021",
        "Religion": "Islam",
        "Kurdish": 20,
        "Arabic": 30,
        "English": 25,
        "Math": 15,
        "Physic": 10,
        "Chemistry": 20,
        "Biology": 30,
        "Computer": 25,
        "History": 20,
        "Geography": 15,
        "Economics": 10,
        "Sociology": 20,
        "philosophy": 15,
        "Science": 25
    }
]

for i, student in enumerate(students, 1):
    response = requests.post(url, json=student)
    result = response.json()
    if "prediction" in result:
        print(f"Student {i} Prediction: {result['prediction']} | Probability: {result['probability']}%")
    else:
        print(f"Student {i} Error: {result.get('error')}")
