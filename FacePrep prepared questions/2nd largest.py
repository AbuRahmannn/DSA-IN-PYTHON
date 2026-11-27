arr = [22,44,1,1,3,2,32]
unique = list(set(arr))
unique.sort()
if len(unique) >= 2:
    print("2nd larest num is: ",unique[-2])
else:
    print("elements does not exist")