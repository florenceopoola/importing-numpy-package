# importing numpy package
import numpy as np


In [28]:
grades = np.array([85, 90, 88, 92, 95, 80, 75, 98, 89, 83])
mean = np.mean(grades)
median = np.median(grades)
stdev = np.std(grades)
max = np.max(grades)
min = np.min(grades)
grades.sort()
highest_index = len(grades)-1
above_90 = np.sum(grades > 90)
above_90_percent = (above_90/len(grades))*100
below_75_percent = (np.sum(grades<75)/len(grades))*100
high_performers = grades[grades > 90]
passing_grades = grades[grades > 75]

print(f"Mean: {mean}")
print(f"Median: {median}")
print(f"Standard deviation: {stdev}")
print(f"Maximum Grades: {max}")
print(f"Minimum Grades: {min}")
print(f"Sorted grades (asc): {grades}")
print(f"Index of highest grade: {highest_index}")
print(f"Numbers of student that scored above 90: {above_90}")
print(f"Percentage of student that scored above 90: {above_90_percent}")
print(f"Percentage of student that scored below 75: {below_75_percent}")
print(f"Scores of high performers: {high_performers}")
print(f"List of scores that passed: {passing_grades}")


Mean: 87.5
Median: 88.5
Standard deviation: 6.591661399070799
Maximum Grades: 98
Minimum Grades: 75
Sorted grades (asc): [75 80 83 85 88 89 90 92 95 98]
Index of highest grade: 9
Numbers of student that scored above 90: 3
Percentage of student that scored above 90: 30.0
Percentage of student that scored below 75: 0.0
Scores of high performers: [92 95 98]
List of scores that passed: [80 83 85 88 89 90 92 95 98]


In [ ]:
value = [4, 5]
for item in value

