# def sum(n):
#     if(n==1):
#         return 1
#     else:
#         return n + sum(n-1)

# print(sum(5))
# print(sum(100))

# print(sum(1))

def print_list(list,idx):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)

fruits = ['apple','banana','mango','grapes']

print_list(fruits,0)

# open(Untitled-1,read)