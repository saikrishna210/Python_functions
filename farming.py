Budget=75000
def Soil_Cultivation(acres,amount):
    global Budget
    cost_per_acer=4000
    total_cost=acres*cost_per_acer
    if amount==total_cost and Budget>=total_cost:
        Budget-=total_cost
        return f"cultivation completed for {acres} acre(s).Remaining Budget={Budget}"
    else:
        return "Amount was not sufficient for cultivate"
def Planting_Plants(acres,amount):
    global Budget
    cost_per_acer=3200
    total_cost=acres*cost_per_acer
    if amount==total_cost and Budget>=total_cost:
        Budget-=total_cost
        return f"planting done successfully for {acres} acre(s). Remaining Budget={Budget}"
    else:
        return "amount was not sufficient for planting" 
def Pesticides(acres,amount):
    global Budget
    cost_per_acer=2500
    total_cost=acres*cost_per_acer
    if amount==total_cost and Budget>=total_cost:
        Budget-=total_cost
        return f"Pesticides done successfully for {acres} acre(s). Remaining Budget={Budget}"
    else:
        return f"amount was not sufficient for pesticides"
def Harvetsing(acres,amount):
    global Budget
    cost_per_acre=3500
    total_cost=acres*cost_per_acre
    if amount==total_cost and Budget>=total_cost:
        Budget-=total_cost
        return f"Harvesting  done successfully for {acres} acre(s). Remaining Budget={Budget}"
    else:
        return f"amount was not sufficient for Harvesting"
def Selling(bags,amount):
    global Budget
    cost_per_bag=1750
    total_cost=bags*cost_per_bag
    if amount==total_cost:
        Budget+=total_cost
        return f"sold {bags} bag(s) successfully. ${total_cost} credited. New Budget={Budget}"
    else:
        return "entered amount does not match selling price"
print("1:Soil_Cultivation")
print("2:Planting_Plants")
print("3:Pesticides")
print("4:Harvetsing")
print("5:Selling paddy_bags")
print("6:complete")
while True:
    ch=int(input("enter your chocie:"))
    if ch==1:
        acers=int(input("Enter how many acers for Cultivation: "))
        amount=int(input("enter an amount:"))
        print(Soil_Cultivation(acers,amount))
    elif ch==2:
        acres=int(input("Enter how many acers for planting"))
        amount=int(input("enter an amount:"))
        print(Planting_Plants(acres,amount))
    elif ch==3:
        acres=int(input("enter how many acers for Pesticides: "))
        amount=int(input("enter an amount: "))
        print(Pesticides(acres,amount))
    elif ch==4:
        acres=int(input("enter how many acers for Harvesting: "))
        amount=int(input("enter an amount: "))
        print(Harvetsing(acres,amount))
    elif ch==5:
        bags=int(input("enter how many bags for sold"))
        amount=int(input("enter an amount:"))
        print(Selling(bags,amount))
    elif ch==6:
        print("completed. final budget =",Budget)
        break
    else:
        print("Invalid choice! Try again")
