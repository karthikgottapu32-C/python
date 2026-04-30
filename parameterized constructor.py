
NEON_ORANGE = "\033[38;5;208"
GREEN = "\033[38;5;46m"
NEON_GREEN = "\033[38;5;46;48;5;0m"
NEON_BLUE = "\033[38;5;39;48;5;0m"
NEON_PINK= "\033[38;5;201;48;5;0m"
NEON_PURPLE = "\033[38;5;129;48;5;0m"
NEON_YELLOW = "\033[38;5;226;48;5;0m"
RESET = "\033[0m"

class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(NEON_GREEN + "Name:" + RESET, NEON_PINK + self.name + RESET)
        print(NEON_GREEN + "Age:" + RESET, NEON_PURPLE + self.age + RESET)
p1 = person(NEON_ORANGE + "CHARMI" + RESET, GREEN + "24" + RESET)
p1.display()
class numdisplay:
    def __init__(self,num):
        self.x=num
    def display(self):
        y=30
        print(NEON_BLUE + " NORMAL  VARIABLE :" + RESET, NEON_YELLOW +str(y)+ RESET)
        print(NEON_GREEN + "INSTANCE VARIABLE :" + RESET, NEON_YELLOW + str(self.x) + RESET)
N1=numdisplay(int(input(NEON_PURPLE +"ENTER A NUMBER:"+ RESET)))
N1.display()
print(NEON_PINK + "OUTSIDE INSTANCE VARIABLE IS :" + RESET, NEON_YELLOW + str(N1.x) + RESET)
