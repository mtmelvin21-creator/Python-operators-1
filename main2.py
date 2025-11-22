amount = int(input("Enter the amount you would like to withdraw :"))
note1 = amount//100
note2 = (amount%100)//50
note3 = ((amount%100)%50)//10

print("Number of 100 pound notes:", note1)
print("Number of 50 pound notes:", note2)
print("Number of 10 pound notes:",note3)