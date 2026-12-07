import time
store={}
expiry={}
def checkifexpire(key):
    if key in expiry and time.time()>=expiry[key]:
        if key in store:
            del store[key]
        del expiry[key]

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
        if b[1] in expiry:
            del expiry[b[1]]
        print("stored the value")
    elif b[0].upper()=="EXPIRY":
        if len(b)!=3:
            print("invalid")
            continue
        checkifexpire(b[1])
        if b[1] in store:
            expiry[b[1]]=time.time()+int(b[2])
            print("Expiry set")
        else:
            print("invalid,key doesnt exist in the dictionary")
    elif b[0].upper()=="TTL":
        if len(b)!=2:
            print("invalid ")
            continue
        checkifexpire(b[1])
        if b[1] not in store:
            print("not in the dictionary")
            continue
        if b[1] not in expiry:
            print("not in the expiry list")
            continue
        
        bal=int(expiry[b[1]]-time.time())
        print(f"seconds left {bal}")
        
    elif b[0].upper()=="DEL":
        if(len(b)!=2):
            print("invalid")
            continue
        checkifexpire(b[1])
        if b[1] in store: 
            print("deleted succesfully")
            del store[b[1]]
        else:
            print("key isnt there")
        if b[1] in expiry:
            del expiry[b[1]]
    elif b[0].upper()=="GET":
        if(len(b)!=2):
                print("invalid")
                continue
        checkifexpire(b[1])
        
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
        checkifexpire(b[1])
        if b[1] in store:
            print("yes it exists")   
        else:
            print("key isnt there in the dictionary")     
    else:
        print("invalid input Type correctly")
        continue
    