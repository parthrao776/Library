print("welcome user")
def run():
  print("press 1 to continue")
  print("press 2 to exit")
  choose = int(input("enter your choose :"))
  if choose == 1:
    print("here's  continue")
  if choose == 2:
    print("thanks for visiting ")
    exit()
    
  return True
run()

book_no = ["english","java","python"]
book = input("Which book do you want to access : ")
if book == "3":
        print("here's your english book ")
if book == "4":
        print("here's your java book ")

if book == "5":
        print("here's your python book ")
if book == "3":
        print("English is a global language that originated in early medieval England.")
        
elif book == "4":
        print("JavaScript is a high-level, interpreted programming language widely used for creating dynamic and interactive content on the web")
        
elif book == "5":
        print("Python is a versatile, high-level, and interpreted programming language known for its simple syntax, which emphasizes code readability and is beginner-friendly.")
        

run()       

