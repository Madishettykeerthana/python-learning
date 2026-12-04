import statistics
marks = []
for i in range(5):
    mark = input("Enter marks: ")
    marks.append(int(mark))
print(marks)
average = statistics.mean(marks)
print("Average :", average)
median = statistics.median(marks)
print("Median : ", median)
highest = max(marks)
lowest = min(marks)
print("Highest: ",highest)
print("Lowest:" , lowest)
stdev = statistics.stdev(marks)
print("Standard Deviation:" ,stdev)