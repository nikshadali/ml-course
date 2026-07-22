import numpy as np

marks = np.array([50, 60, 70, 80, 90])

addFive = marks + 5

doubleMarks = marks * 2

averag = marks.mean()

belowAverage = marks[marks < averag]

aboveAverage = marks[marks > averag]

print("marks",marks)
print("Add five",addFive)
print("Double Marks",doubleMarks)
print("Average marks", averag)
print("Below Average",belowAverage)
print("Above Average",aboveAverage)