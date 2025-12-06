def p():
    total=0
    a=int(input("Which size of pizza do you want?(Single-1,180rs)/(Family-2,210rs) "))
    if a==1:
        size="Single"
        total+=180
    elif a==2:
        size="Family"
        total+=210
    else:
        print("Invalid input")
    b=int(input("Which sauce you prefer ?(Marinara-1,50rs)/(Garlic cream-2,80rs) "))
    if b==1:
        sauce="Marinara"
        total+=50
    elif b==2:
        sauce="Garlic cream"
        total+=80
    else:
        print("Invalid input")
    c=int(input("Preferable cheese type ?(Extra cheese-1,50rs)/(No cheese-2,0rs) "))
    if c==1:
        cheese="Extra"
        total+=50
    elif c==2:
        cheese="No cheese"
        total+=0
    else:
        print("Invalid input")
    d=int(input("Preferable toppings ?(No toppings-1,0rs)/(Pepperoni-2,25rs)/(Mushroom-3,35rs) "))
    if d==1:
        t="No toppings"
        total+=0
    elif d==2:
        t="Pepperoni"
        total+=25
    elif d==3:
        t="Mushroom"
        total+=35
    else:
        print("invalid input")
    f=int(input("Do you want to continue with this order or have some changes?(Continue-1/Change-2) "))
    if (f==1):
        print("Your order summary is:")
        print(f"You ordered a {size} pizza with {sauce} sauce, {cheese} cheese and {t} toppings")
        print("Total bill is: ",total)
    else:
        print("Restarting order")
        return p()
p()
