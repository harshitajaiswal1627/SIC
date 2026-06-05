stud_dict={}
student_tup=(('21101','David Doe','010-1234-4500'),('21102','John Smith','010-2230-6540'),('21103','Jane Carter','010-3232-7788'))
for i in range(0,3):
    stud_dict[student_tup[i][0]]=student_tup[i][1:]
print(stud_dict)
stud_id=input('Enter student ID number:')
print(f'Name: {stud_dict[stud_id][0]}')
print(f'Phone number: {stud_dict[stud_id][1]}')