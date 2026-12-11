def linear_search(a,value):
    for i in range(len(a)):
        if a[i]==value:
            return i
    return -1
a=[12,21,52,314,545,15,5,33,43]
value=int(input("Enter The Search Element: "))
result=linear_search(a,value)
if result==-1:
    print("Not Found")
else:
    print("Found")
