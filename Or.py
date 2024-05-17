from Not import Not
from And import And

def Or(x,y):
    return Not(And(Not(x),Not(y)))
