print(" Enter Marks Obtained in 4 subjects: ")
math = int(input("Maths :"))
english = int(input("English :"))
science = int(input("Science :"))
korean = int(input("Korean :"))

sum = math+english+science+korean
print("Total Marks :", sum)


perc=(sum/400)*100

print ( "percentage ", perc)

