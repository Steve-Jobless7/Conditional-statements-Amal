cp= int(input("Enter the cost"))
sp= int(input("Enter the selling price"))
if cp>sp:
    print("you lost",cp-sp)
elif cp<sp:
    print("You made a profit of",sp-cp)
else:
  print("No profit, No loss")