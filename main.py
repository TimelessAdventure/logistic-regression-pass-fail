import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

data = {'hour_studied': [5, 2, 8, 1, 6, 3],
    'attendance_percentage': [80, 50, 90, 40, 85, 60],
    'revou_score': [70, 30, 85, 25, 80, 55],
    'pass': [1, 0, 1, 0, 1, 0]}
df = pd.DataFrame(data)
X = df[['hour_studied', 'attendance_percentage', 'revou_score']]
y = df['pass']
model = LogisticRegression()
model.fit(X, y)
predictions = model.predict(X)
df['predicted_pass'] = predictions

hours=int(input("Enter the number of hours studied: "))
att=int(input("Enter the percentage of hours: "))
rev=int(input("Enter the revou score: "))

new_student_data = pd.DataFrame({
    'hour_studied': [hours], 
    'attendance_percentage': [att], 
    'revou_score': [rev]
})

new_prediction = model.predict(new_student_data)
result = "Pass" if new_prediction[0] == 1 else "Fail"

print("Prediction for a new student:", result)
