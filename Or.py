from Not import Not
from And import And


def Or(input1, input2):
    return Not(And(Not(input1), Not(input2)))
