from Dmux import Dmux
from Dmux4Way import Dmux4Way

def Dmux8Way(x, y):
    first = y[0]
    second = y[1]
    third = y[2]
    upper, lower = Dmux(x, first)
    q1, q2, q3, q4 = Dmux4Way(upper, second + third)
    q5, q6, q7, q8 = Dmux4Way(lower, second + third)
    return(q1, q2, q3, q4, q5, q6, q7, q8)
