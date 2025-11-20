
#Dictionary
from PyDictionary import PyDictionary
dictionary = PyDictionary()

def add(a, b):
   answer = a+b
   print(str(a)+"+"+str(b)+"="+str(answer)+"\n")

def sub(a, b):
   answer = a-b
   print(str(a)+"-"+str(b)+"="+str(answer)+"\n")

def mul(a, b):
   answer = (a*b)
   print(str(a)+"*"+str(b)+"="+str(answer)+"\n")

def div(a, b):
   answer = a/b
   print(str(a)+"/"+str(b)+"="+str(answer)+"\n")

#def cal_fact(n):
  #if (n==1 or n==0):
   # return  1
 # return cal_fact(n-1) * n
#fact = (cal_fact(n))
  # print(fact)
#def fact(n):
 #  if (n==1 or n==0):
  #    return 1
   #return = (n-1)*n
   #answer=return
   #print(str(n)+"-"+"*"+str(n)+"="+str(answer))

while True:
 print("A. Addition")
 print("B. Subtraction")
 print("C. Multiplication")
 print("D. Division, Dictionary")
 print("E. Exit")
 print("F. Factorial")

 choice = input("input your choice: ")

 if choice == "a" or choice == "A":
    print("Addition")
    a = int(input("input first number:"))
    b = int(input("input second number:"))
    add(a,b)
 elif choice == "b" or choice == "B":
    print("Subtraction")
    a = int(input("input first number:"))
    b = int(input("input second number:"))
    sub(a,b)
 elif choice == "c" or choice == "C":
    print("Multiplication")
    a = int(input("input first number:"))
    b = int(input("input second number:"))
    mul(a,b)
 elif choice == "d":
    print("Division")
    a = int(input("input first number:"))
    b = int(input("input second number:"))
    div(a,b)
 elif choice == "D":
    print("Dictionary")
    word = input("Enter your word: ")
    print(dictionary.meaning(word))
 elif choice == "e" or choice == "E":
   print("program ended")
   quit()
 elif choice == "f" or choice == "F":
   print("Factorial")
   n = int(input("choose natural number:"))
   fact(n)
