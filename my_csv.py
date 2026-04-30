import csv
with open("filebook.csv","w",newline="") as f:
    writer=csv.writer(f)
    writer.writerow(["Name","Age","City"])
    writer.writerow(["KARTHEEK",28,"New York"])
    writer.writerow(["CHARMI",25,"Los Angeles"])
    writer.writerow(["RAJA",35,"Chicago"])
    writer.writerow(["PAVAN",28,"Houston"])
    writer.writerow(["GURU",32,"Phoenix"])
    writer.writerow(["SWETHA",30,"Philadelphia"])