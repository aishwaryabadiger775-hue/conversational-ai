scores=[95,80,75,60,50]

average=sum(scores)/len(scores)

print("Average:",average)

if average>=90:
    print("Grade:A")
elif average>=80:
    print("Grade:B")
elif average>=70:
    print("Grade:c")
else:
    print("Grade:D")
          