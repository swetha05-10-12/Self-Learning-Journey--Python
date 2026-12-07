print("Welcome to the student performance manager!")
name=input("Enter student's name:")
age=int(input("Enter student's age:"))
grade=int(input("Enter student's grade:"))

print(f"Student: {name}! \nEnter marks for the following:")

validm = False
valids = False
valide = False
validc = False
validg = False

while validm == False:
    math=int(input("Enter marks for mathematics:"))
    if math >=90 and math<=100:
        grademath= "A*"
        remark_math="Outstanding performance!"
        validm = True
    elif math >=80 and math<90:
        grademath= "A"
        remark_math="Excellent!"
        validm = True
    elif math >=70 and math<80:
        grademath= "B"
        remark_math="Good"
        validm = True
    elif math >=60 and math<70:
        grademath= "C"
        remark_math="Pass, but can do better"
        validm = True
    elif math >=40 and math<60:
        grademath= "D"
        remark_math="Just pass, improvment required"
        validm = True
    elif math >=0 and math<40:
        grademath= "F"
        remark_math="Failed"
        validm = True
    else: 
        print("Invalid score \n Please Re-enter")
        validm= False

while valids == False:
    sci = int(input("Enter marks for science:"))
    if sci >=90 and sci<=100:
        gradesci= "A*"
        remark_sci="Outstanding performance!"
        valids = True
    elif sci >=80 and sci<90:
        gradesci= "A"
        remark_sci="Excellent!"
        valids = True
    elif sci >=70 and sci<80:
        gradesci= "B"
        remark_sci="Good"
        valids = True
    elif sci >=60 and sci<70:
        gradesci= "C"
        remark_sci="Pass, but can do better"
        valids = True
    elif sci  >=40 and sci<60:
        gradesci= "D"
        remark_sci="Just pass, improvment required"
        valids = True
    elif sci >=0 and sci<40:
        gradesci= "F"
        remark_sci="Failed"
        valids = True
    else: 
        print("Invalid score \n Please Re-enter")
        valids = False

while valide == False:
    eng= int(input("Enter marks for english:"))
    if eng >=90 and eng<=100:
        gradeeng= "A*"
        remark_eng="Outstanding performance!"
        valide = True
    elif eng >=80 and eng<90:
        gradeeng= "A"
        remark_eng="Excellent!"
        valide = True
    elif eng >=70 and eng<80:
        gradeeng= "B"
        remark_eng="Good"
        valide = True
    elif eng >=60 and eng<70:
        gradeeng= "C"
        remark_eng="Pass, but can do better"
        valide = True
    elif eng >=40 and eng<60:
        gradeeng= "D"
        remark_eng="Just pass, improvment required"
        valide = True
    elif eng >=0 and eng<40:
        gradeeng= "F"
        remark_eng="Failed"
        valide = True
    else: 
        print("Invalid score \n Please Re-enter")
        valide = False
    
while validc == False:
    cs=int(input("Enter marks for computer science:"))
    if cs >=90 and cs<=100:
        gradecs= "A*"
        remark_cs="Outstanding performance!"
        validc = True
    elif cs >=80 and cs<90:
        gradecs= "A"
        remark_cs="Excellent!"
        validc = True
    elif cs >=70 and cs<80:
        gradecs= "B"
        remark_cs="Good"
        validc = True
    elif cs >=60 and cs<70:
        gradecs= "C"
        remark_cs="Pass, but can do better"
        validc =  True
    elif cs >=40 and cs<60:
        gradecs= "D"
        remark_cs="Just pass, improvment required"
        validc = True
    elif cs >=0 and cs<40:
        gradecs= "F"
        remark_cs="Failed"
        validc = True
    else: 
        print("Invalid score \n Please Re-enter")
        validc = False

while validg == False:
    gp= int(input("Enter marks for global perpectives :"))
    if  gp>=90 and gp<=100:
        gradegp= "A*"
        remark_gp="Outstanding performance!"
        validg = True
    elif gp >=80 and gp<90:
        gradegp= "A"
        remark_gp="Excellent!"
        validg = True
    elif gp >=70 and gp<80:
        gradegp= "B"
        remark_gp="Good"
        validg = True
    elif gp >=60 and gp<70:
        gradegp= "C"
        remark_gp="Pass, but can do better"
        validg = True
    elif gp >=40 and gp<60:
        gradegp= "D"
        remark_gp="Just pass, improvment required"
        validg = True
    elif gp >=0 and gp<40:
        gradegp= "F"
        remark_gp="Failed"
        validg = True
    else: 
        print("Invalid score \n Please Re-enter")
        validg = False

print(f"Report card for {name},of age {age}, grade {grade}: ")
print(f"Mathematics: {grademath} - {remark_math}")
print(f"Science: {gradesci} - {remark_sci}")
print(f"English: {gradeeng} - {remark_eng} ")
print (f"Computer Science: {gradecs} - {remark_cs}")
print (f"Global Perspectives: {gradegp} - {remark_gp}")
total=math+sci+eng+gp+cs
print(f"Total={total}/500")
print("Average=",total/5)
print("Overall percentage="(total/500)*100)
 
 


