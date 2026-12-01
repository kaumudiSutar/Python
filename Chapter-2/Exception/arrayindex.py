'''a=[10,20,30,40,50,60]
try:
    print(a[20])
except IndexError:
    print("Mension index is not available")
finally:
    print("Program run sucessfully")'''


'''a=10
try:
    a.push(40)
except AttributeError:
    print("We can not perform push operation on index")
finally:
    print("Done")'''

try:
    from math import addition
except ImportError:
    print("You cant iomport module ")
finally:
    print("program run")