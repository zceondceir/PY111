
def splitString(a):
    lst = a.split('\n')
    return lst


def myEval(toEval):

    #For T1

    if toEval.find("raw_input") > - 1:
        

        ind = toEval.find("raw_input")

        argInd = ind + 9
        

        
        return toEval[0:ind] + "input"+  toEval[argInd:]

        # do somehing

    elif toEval.find("input") > - 1:

        ind = toEval.find("input")

        argInd = ind + 5

        return toEval[0:ind] + "eval(" +  toEval[ind:] + ")"
        # dom 

    
    #For T2
    elif toEval[0:4] == "print" :

        a = 0

    #For T3

    return


    #For T4




t2 = splitString("value1 = raw_input(axb)\nvalue2 = raw_input(raw_input(bbb))\nvalue3 = input('Enter a number: ')\ntotal = reduce(lambda x, y: x + y, [1, 2, 3, value])")

tmp = [myEval(x) for x in t2]



print(tmp)




