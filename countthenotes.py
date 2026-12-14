amount=int(input("Please Enter Amount for Withdraw :"))

note_1=amount//100
note_2=(amount%100)//50
note_3=((amount%100)%50)//10

print( "notes of 100 won", note_1)
print( "notes of 50 won", note_2)
print( "notes of 10 won", note_3)
