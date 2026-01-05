user_inpt = float(input("The number of Fibonacci sequence terms you want to see: "))
import math
start = 1
gldn_ratio = 1.6180339887
while start <= user_inpt:
    b = ((gldn_ratio**start)-(1-gldn_ratio)**start)/math.sqrt(5)
    e = math.ceil(b)
    print(f"{start}. {e}")
    start = start + 1
 
       