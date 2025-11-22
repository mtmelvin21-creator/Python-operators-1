print("Please enter the marks obtained in 4 subjects.")
math = int(input("Math: "))
english = int(input("English: "))
PE = int(input("P.E: "))
spelling = int(input("Spelling: "))

sum = math + english + PE + spelling
print("Total Marks: ", sum)
percentage = (sum/400)*100
print("Percentage: ",percentage)
