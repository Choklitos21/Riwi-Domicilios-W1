stores = ({"name": "dominos",
          "products": ["pizza", "soda", "cinnamon rolls"],
          "status": True},
          {"name": "mcdonald",
          "products": ["happy meal", "soda", "mcflurry"],
          "status": True},
          {"name": "frisby",
          "products": ["chicken", "juice", "salad"],
          "status": False})

personal_info = {
    "name": "",
    "address": "",
    "phone": 0
}

order = {
    "order_info": stores,
    "delivery_info": personal_info
}

def selectStore():
    print("\nStores")
    for i in stores:
        print(f"*{i["name"].capitalize()}")
    try:
        store = str(input("Please select a store:").strip().lower())
        for j in stores:
            print(j)
            if j["name"] == store:
                return j
        print("Store not valid, please choose one of the above")
        selectStore()
    except ValueError:
        print("Option not valid, try again")
        selectStore()

def callStore(store:dict):
    if store["status"]:
        return store
    else:
        option = str(input(print("Store closed, do you want to choose another store? y/yes to start again, any other option to finish: ")))
        if option == "y" or option == "yes":
            return "again"
        return False

def makeOrder(store):
    print(f"{store["name"].capitalize()} has this menu:\n")
    for i in store["products"]:
        print(i)

    while True:
        try:
            option = str(input(print("\nDo you want to order this menu? y/n: ")).strip().lower())
            if option == "y" or option == "yes":
                return store
            elif option == "n" or option == "no":
                while True:
                    option = str("Do you want to order from other store?: y/n").strip().lower()
                    if option == "y" or option == "yes":
                        return True
                    elif option == "n" or option == "no":
                        return False
                    else:
                        print("Option invalid, use y/yes or n/no only")
            else:
                print("Option invalid, use y/yes or n/no only")
        except ValueError:
            print("Option invalid, use y/yes or n/no only")

def requestPersonalInfo():
    while True:
        try:
            personal_info["name"] = str(input("What's the name for the order?: "))
            if not personal_info["name"].isalpha():
                print("It can't contain numbers, try again")
            else:
                break
        except ValueError:
            print("Entry not valid, try again with only letter")

    while True:
        try:
            personal_info["address"] = str(input("What's the address of delivery?: "))
            break
        except ValueError:
            print("Entry not valid, try again with only letter")

    while True:
        try:
            personal_info["phone"] = int(input("What's your phone number?: "))
            if not personal_info["phone"].is_integer():
                print("It cant contain letters, try again")
            else:
                break
        except ValueError:
            print("Entry not valid, try again with only letter")

def startOrder():
    store = callStore(selectStore())
    if store and store != "again":
        bill_food = makeOrder(store)
        if bill_food:
            order["order_info"] = bill_food
            requestPersonalInfo()
            order["delivery_info"] = personal_info
            print(f"Your order from {order["order_info"]["name"].capitalize()} has been made, it will be send to {order["delivery_info"]["address"]}")
        elif bill_food == False:
            print("Thanks for using our service")
    elif store == "again":
            startOrder()
    elif not store:
        print("Thanks for using our service")

startOrder()
