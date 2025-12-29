

"""

def fun(in=2,out=3):
    return in * out

print(fun(3))

  File "/home/bhanu/projects/python/test.py", line 1
    def fun(in=2,out=3):
            ^^
SyntaxError: invalid syntax

"""

"""
tup = (1,) + (1,)
print(len(tup))
tup +=tup

print(len(tup))


value = input("enter a number")

print(10/value)

"""
"""
def any():
    print(var+1, end ="")

var = 1
any()
print(var)

"""
"""
dictionary = {}
my_list = ['a','b','c','d']

for i in range(len(my_list)-1):
    dictionary[my_list[i]] = (my_list[i],)

print(dictionary)

for i in sorted(dictionary.keys()):
    k = dictionary[i]
    print(k[0])
"""

"""
def fun(inp=2,out=3):
    return inp * out


print(fun(out=2))
"""

"""
my_list = []

def my_list(my_list):
    print("good")
    pass

my_list(my_list)

"""


"""

tup = (1,2,4,8)
tup = tup[1:-1]
tup = tup[0]

print(tup)

"""

"""
tup = (1,2,4,8)
tup = tup[-2:-1]
tup = tup[-1]

print(tup)
"""

""" 
dictionary = {'one': 'two', 'three': 'one', 'two': 'three'}
v = dictionary['one']

print("start")
for k in range(len(dictionary)):
    v = dictionary [v]
    print(k)
    print(v)

print(v)

"""

"""

my_list = ['Mary', 'had', 'a', 'little', 'lamb']
def my_list(my_list):
    del my_list[3] # overshadowing..
    my_list[3] = 'ram'  
    return my_list
print(my_list(my_list))

 """

"""
dct = {}
dct['1'] = (1, 2)
dct['2'] = (2, 1)

for x in dct.keys():
    print(dct [x] [1], end="")

    
"""



"""
lst = [i for i in range(-1,-2)]

print(lst)

"""

"""
my_list = [1, 2]

for v in range(2):
    my_list.insert(-1, my_list[v])
print(my_list)

"""

"""
try:
    print(5/0)
    break
except:
    print("Sorry, something went wrong...")
except (ValueError, ZeroDivisionError):
    print("Too bad...")

    
      File "/home/bhanu/projects/python/test.py", line 146
    break
    ^^^^^
SyntaxError: 'break' outside loop

"""

"""
foo = (1,2,3)

print(foo.index(0))
"""

nums = [1,2,3]
vals = nums

del vals[:]

print(nums)
print(vals)

