import sys
PLANETS = ["Mars","Jupiter","Saturn","Neptune"]
DISTANCES= [0.5, 4.2, 9.5, 29.8]
WEIGHT = int(input("Please enter the weight of the parcel: "))
BaseCost = WEIGHT*10
DESTINATION = input("Please enter the destination planet: ")
x = 0
y = 0
Found = False
while x < (len(PLANETS)):
    if DESTINATION == PLANETS[x]:
        Found = True
        y=x
    x = x+1
if Found == True:
    TargDistance = DISTANCES[y]
    print(f"The distance to the destination is {TargDistance} AU")
    print(f"The base shipping cost is {BaseCost}")
else:
    sys.exit("Please enter a valid destination.")
CostMultiplier = 1
if TargDistance < 5:
    CostMultiplier = 1.2
elif 5<= TargDistance <= 10:
    CostMultiplier = 1.5
elif TargDistance > 10:
    CostMultiplier = 2
RealCost = CostMultiplier * BaseCost
def CalculateFinalCost(Base_Cost,CostMult,TarDistance):
    surcharge = TarDistance * 5
    FinalCost = (Base_Cost * CostMult)+surcharge
    return FinalCost
for count in range (len(PLANETS)):
    DistanceValues = DISTANCES[count]
    FinalCosts = [CalculateFinalCost(BaseCost,CostMultiplier,DistanceValues)]
    smallest_cost = 1000000000000000
    CurrentCost = FinalCosts[0]
    if CurrentCost< smallest_cost:
        smallest_cost = CurrentCost
        print(f"The cheapest cost of transportation is {smallest_cost} and is to planet {PLANETS[count]}")
        break
# print(f"The final cost is of {CalculateFinalCost(BaseCost,CostMultiplier,TargDistance)}")

        
















 # print(x)
    # else: x = x+1
    # print(x)
    # # if Found == True:
    # #     print(f"The destination {PLANETS[y]} has been confirmed")
    # # else: print("Please enter a valid destination.")
    # # break



# PLANETS = ["Mars","Jupiter","Saturn","Neptune"]
# DISTANCES= [0.5, 4.2, 9.5, 29.8]
# WEIGHT = int(input("Please enter the weight of the parcel: "))
# BaseCost = WEIGHT*10
# DESTINATION = input("Please enter the destination planet: ")
# x = 0
# y = 0
# Found = False
# while x < (len(PLANETS)):
#     if DESTINATION == PLANETS[x]:
#         Found = True
#         y=x
#     x = x+1
# if Found == True:
#     TargDistance = DISTANCES[y]
#     print(f"The distance to the destination is {TargDistance} AU")
#     print(f"The base shipping cost is {BaseCost}")
# else:
#     print("Please enter a valid destination.")
# CostMultiplier = 1
# if TargDistance < 5:
#     CostMultiplier = 1.2
# elif 5<= TargDistance <= 10:
#     CostMultiplier = 1.5
# elif TargDistance > 10:
#     CostMultiplier = 2
# RealCost = CostMultiplier * BaseCost
# def CalculateFinalCost(Base_Cost,CostMult,TarDistance):
#     surcharge = TarDistance * 5
#     FinalCost = (Base_Cost * CostMult)+surcharge
#     return FinalCost
# print(CalculateFinalCost(BaseCost,CostMultiplier,TargDistance))