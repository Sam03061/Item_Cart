menu={
    "CHIPS":60,
    "POPCORN":120,
    "LEMONADE":30,
    "COLA":45,
    "MEAT BOX":220,
    "PIZZA":550
}
c=list(menu.keys())
d=list(menu.values())
cart=[]
ycart={
      "CHIPS":0,
    "POPCORN":0,
    "LEMONADE":0,
    "COLA":0,
    "MEAT BOX":0,
    "PIZZA":0
      
}
print("Here is the menu , Sir : ")
for i in range(len(c)):
      print(c[i],":",d[i])
print("\nWhich items you wanna add sir ? :")
while(True): 
      food=input("Enter the name of the food : ")
      uood=food.upper()
      for l in c :
            if(l==uood):
                  cart.append(uood)
                  break
            else:
                  continue 
      if uood in cart :
            print("Added to your cart")
      else:
            print("Could not add the item on the cart")
      
      reply=input("Do you want to add anything else ? then Type 'YES' :")
      Ureply=reply.upper()
      if(Ureply=="YES"):
            continue
      else: break  
print("Your cart :") 
for gyo in cart :
      for yho in c: 
        if(gyo==yho):
            ycart[yho]+=1
for goo in c:
      vol=ycart[goo]
      if(vol==0):
            del ycart[goo]
      else: continue 
for key , values in ycart.items():
    print(f"{key}-------->{values}x")
       
sum=0
for fi in cart:
      sum=sum+menu[fi]
print("\nYour Total is :",sum,"Tk")
      
input("Press Enter to exit")