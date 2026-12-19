def task1():
    for line in range(1, 5):
        print(str(line)*line)
    print("----------------")
    for line in range(1, 5):
        for num in range(line):
            print(line,end = "")
        print()

def task2():
    var2 = [68,46,84,354,684]
    var3 = {49 : 684, 89461 : 956, 856 : 987, 1:98}
    var4 = (68,46,84,354,684)
    var1 = 'anis'
    print(var1 + var1)
    print(var1*2)
    print(var4[:3])
    for i in var1:
        print(i)

    print("---------")
    for i in var2:
            print(i)
    
    print("---------")
    for i in var3:
            print(i)
    
    print("---------")
    for i in var4:
            print(i)
    
    print("---------")
task2()