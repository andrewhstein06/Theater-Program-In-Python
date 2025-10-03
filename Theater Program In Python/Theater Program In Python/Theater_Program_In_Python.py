#Andrew Stein
#9/6/2022
#This program will take the input of a theater and will output their gross and net income

try:
    def grosstofinal_function(floatgrossamount):
        floatfinalamount = float(floatgrossamount / 5)
        return floatfinalamount

    def multiplypriceandamount_function(floatpriceamount, intamoubntofpeople):
        floatfinalamount = float(floatpriceamount * intamoubntofpeople)
        return floatfinalamount

    print("please enter the adult price")
    floatadultprice = float(input())
    print("please enter the child price")
    floattchildprice = float(input())
    print("please enter the amount of adults")
    intadultamount = int(input())
    print("please enter the amount of chuldren")
    intchildamount = int(input())


    floatadultgross = multiplypriceandamount_function(floatadultprice, intadultamount)
    floatchildgross = multiplypriceandamount_function(floattchildprice, intchildamount)
    floattotalgross = floatadultgross + floatchildgross

    floatadultnet = grosstofinal_function(floatadultgross)
    floatchildnet = grosstofinal_function(floatchildgross)
    floattotalnet = floatadultnet + floatchildnet

    print("The adult gross is $" + str(floatadultgross))
    print("The child gross is $" + str(floatchildgross))
    print("The total gross is $" + str(floattotalgross))
    print("The adult net is $" + str(floatadultnet))
    print("The child net is $" + str(floatchildnet))
    print("The total net is $" + str(floattotalnet))
except:
    print("an error has occured")


#20 - adult price
#10 - child price
#10 - amount of adults
#5 - amount of children
#
#200 - adult gross
#50 - child gross
#250 - total gross
#40 - adult net
#10 - child net
#50 - total net

#waffles - adult price
#0 - child price
#0 - amount of adults
#0 - amount of children
#
#"an error has occured"