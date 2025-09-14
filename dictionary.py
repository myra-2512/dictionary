student_info={'id1':{"name:":["Agrima"],"age:":[13],"class:":[8]},
              'id2':{"name:":["Anshika"],"age:":[14],"class:":[9]},
              'id3':{"name:":["Agrima"],"age:":[13],"class:":[8]},
              'id4':{"name:":["Dave"],"age:":[15],"class:":[10]},}
print(student_info)

result={}

for key,value in student_info.items():
    if value not in result.values():
        result[key]=value

print(result)
        

