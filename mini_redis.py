store={}
while True:
    a=input("enter what you want to do: ")
    b=a.split()
    if not b:
        continue
    
    if b[0].upper()=="SET":
        if(len(b)!=3):
            print("invalid")
            continue

        store[b[1]]=b[2]
        print("stored the value")
    elif b[0].upper()=="DEL":
        if(len(b)!=2):
            print("invalid")
            continue
        if b[1] in store: 
            print("deleted succesfully")
            del store[b[1]]
        else:
            print("key isnt there")
    elif b[0].upper()=="GET":
        if(len(b)!=2):
                print("invalid")
                continue
        
        if b[1] in store:
            print(f" {store[b[1]]}")
        else:
            print("not in the dictionary")
    elif b[0].upper()=="EXIT":
        print("exiting from the program")
        break
    elif b[0].upper()=="EXISTS":
        if(len(b)!=2):
            print("invalid")
            continue
        if b[1] in store:
            print("yes it exists")   
        else:
            print("key isnt there in the dictionary")     
    else:
        print("invalid input Type correctly")
        continue
    