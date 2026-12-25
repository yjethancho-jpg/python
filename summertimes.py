userage = float(input("What is your age?"))

if (userage > 30):
    print("get older!!")
    userheight1=(input("What is your height?"))
    averageheight=(userheight1%userage)

else :
    print("Wow, you are so old!!")

    userheight2 = int(input("What is your height?"))
    averageheight=(userheight2%userage)
print("you grew at a average of",averageheight,"per year")


