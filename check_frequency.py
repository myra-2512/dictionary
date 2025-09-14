test={"Agrima:":13,"Anshika:":12,"Dave:":13,"John:":14,"Smith:":12,"Kane:":13}

print(test)

k=12
count=0

for key,value in test.items():
    if test[key]==k:
        count=count+1
print(count)