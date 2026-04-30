day=int(input("enter any nummber :"))
match day:
    case 1:
        print("MONDAY")
    case 2:
        print("TUESDAY")
    case 3:
        print("WEDNESDAY")
    case 4:
        print("THURSDAY")
    case 5:
        print("FRIDAY")
    case 6:
        print("SATURDAY")
    case 7:
        print("SUNDAY")
    case _:
        print("INVALID DAY")

day=int(input("enter day number :"))
switch ={
    1: "MONDAY",
    2: "TUESDAY",
    3: "WEDNESDAY",
    4: "THURSADY",
    5: "FRIDAY",
    6: "SATRUDAY",
    7: "SUNDAY",
    }
print(switch.get(day,"invalid day"))    
