Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a={3,5.6,"python",6+9j,True,False}
print(a)
{False, True, (6+9j), 3, 5.6, 'python'}
type(a)
<class 'set'>
a={5,6,7,8,9,10,11}
print(a)
{5, 6, 7, 8, 9, 10, 11}
a={5,6,7,8,5,6,9,10,11}
print(a)
{5, 6, 7, 8, 9, 10, 11}
a={5,6,7,8,9}
a.add(10)
a
{5, 6, 7, 8, 9, 10}
#issubset
a={1,2,3,4,5,6,7}
b={5,6,7}
b.issubset(a)
True
a.issubset(b)
False
a={4,5,6,7,8,9,10}
b={8,9,10}
a.issuperset(a)
True
b.issuperset(a)
False
#union
a={5,6,7,8,9,10}
b={8,9,10,11,12,13}
a.union(b)
{5, 6, 7, 8, 9, 10, 11, 12, 13}
#intersection
a={10,11,12,13,14,15}
b={12,13,14,15,16,17}
a.intersection(b)
{12, 13, 14, 15}
b.intersection(a)
{12, 13, 14, 15}
#update()
a={5,6,7,8,9,10}
b={8,9,10,11,12}
a.update(b)
a
{5, 6, 7, 8, 9, 10, 11, 12}
b.update(a)
b
{5, 6, 7, 8, 9, 10, 11, 12}
a={4,5,6,7,8}
a={1,2,3,4,5}
b={5,6,7,8,9,10,11}
a.difference(b)
{1, 2, 3, 4}
b.difference(a)
{6, 7, 8, 9, 10, 11}
a={3,4,5,6,7,8}
b={6,7,8,9,10}
a.symmetric_difference(b)
{3, 4, 5, 9, 10}
b.symmetric_difference(a)
{3, 4, 5, 9, 10}
#####difference_update(b)
a={5,6,7,8,9,10}
b={8,9,10,11,12}
a.difference_update(b)
b.difference_update(a)
b
{8, 9, 10, 11, 12}
a={4,5,6,7,8,9}
b={1,2,3,4,5,6}
a.intersection_update(b)
a
{4, 5, 6}
b.intersection_update(a)
b
{4, 5, 6}
a
{4, 5, 6}
a={3,4,5,6,7,8}
b={1,2,3,4,5,6}
a.symmetric_difference_update(b)
a
{1, 2, 7, 8}
b.symmetric_difference_update(a)
a={10,20,30,40,50}
a.copy()
{50, 20, 40, 10, 30}
a
{50, 20, 40, 10, 30}
a.clear()
a
set()
b=set()
b.add(70)
b
{70}
#pop
a={7,8,9,10,11}
a.pop()
7
a.pop(8)
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    a.pop(8)
TypeError: set.pop() takes no arguments (1 given)
a
{8, 9, 10, 11}
>>> a.remove(10)
>>> a
{8, 9, 11}
>>> #discard
>>> a={1,2,3,4,5}
>>> a.discard(4)
>>> a
{1, 2, 3, 5}
>>> b={4,5,6,7,8}
>>> c={1,2,3,4}
>>> b.discard(c)
>>> b
{4, 5, 6, 7, 8}
>>> 
>>> c
{1, 2, 3, 4}
>>> a={5,6,7,8,9}
>>> len(a)
5
>>> a.count(8)
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    a.count(8)
AttributeError: 'set' object has no attribute 'count'
>>> a.index(7)
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    a.index(7)
AttributeError: 'set' object has no attribute 'index'
>>> ########isdisjoint
>>> a={4,5,6,7,8}
>>> b={5,6,7,8}
>>> a.disjoin(b)
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    a.disjoin(b)
AttributeError: 'set' object has no attribute 'disjoin'. Did you mean: 'isdisjoint'?
>>> a={1,2,3,4}
>>> b={5,6,7,8}
>>> a.isdisjoint(b)
True
