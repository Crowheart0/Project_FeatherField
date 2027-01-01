from qa.runner import *
from qa.guest import session
session()
for num in range(1,41):
    if module(num)=='guest':run('Q%02d'%num)