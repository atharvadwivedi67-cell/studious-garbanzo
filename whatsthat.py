import numpy as np

your_score = int(input("Enter your score: "))
exam_result = [ your_score, ('James', 85), ('Nail', 90), ('Paul', 78), ('Pit', 92), ('Smith', 88)]
data_type = [('name', 'S15'), ('score', int)]
your_score = int(input("Enter your score: "))

james_score = exam_result[1][1]
nail_score = exam_result[2][1]
paul_score = exam_result[3][1]

if your_score >= james_score:
    print("Congratulations! You have beaten James' score.")
if your_score >= nail_score:
    print("Congratulations! You have beaten Nail's score.")
if your_score >= paul_score:
    print("Congratulations! You have beaten Paul's score.")

print("Original Array:")
exam_result = np.array(exam_result, dtype=data_type)
print(exam_result['score'])
print("Sorted array (by score):")
print(np.sort(exam_result, order='score'))
