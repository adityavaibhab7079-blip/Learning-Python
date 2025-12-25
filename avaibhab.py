# print("hii,my name is aditya vaibhab and i am from bihar")

# f = open("rathore.txt","r")
# data = f.read()
# print(data)
# f.close()
# print(type(data))

with open("practixe.txt","r") as f:
    data = f.read()

new_data = data.replace("java","python")
print(new_data)

with open("practixe.txt","w") as f:
    f.write(new_data)