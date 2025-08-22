rollno = int(input("Enter Your Roll No. = ")) 
name = str(input("Enter Your Name = ")) 
sub1 = int(input("Enter a JAVA Mark = ")) 
sub2 = int(input("Enter a C++ Mark =  ")) 
sub3 = int(input("Enter a SEO Mark =  ")) 
 
total = sub1 + sub2 + sub3 
per = total / 3 
 
print("Roll No, = " , rollno) 
print("Name = ", name) 
print("Java Mark = " , sub1) 
print("C++ Mark = " , sub2) 
print("SEO mark  = " , sub3) 
print("Total = " , total) 
print("Percentage" , per) 
 
if(sub1 >= 40 and sub2 >= 40 and sub3 >= 40): 
    if(per > 80): 
        print("Distinction") 
    elif(per > 60): 
        print("First Class") 
    elif(per > 40): 
        print("Second Class") 
else: 
    print("Fail") 
