import csv
file=open(r"C:\Users\Acer\Documents\python task week1\python_task_day6\python_csv_text_files\student.csv","r")
data=csv.reader(file)
for row in data:
   print(row)

