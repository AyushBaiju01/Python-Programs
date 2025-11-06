knowledge_base = {"Alice" : {"Age" : 25, "Occupation" : "Engineer", "Hobbies" : ["Gardening", "Boxing"]}, 
                   "John" : {"Age" : 35, "Occupation" : "Analyst", "Hobbies" : ["Gaming", "Cycling"]}, 
                    "Ann" : {"Age" : 19, "Occupation" : "Doctor", "Hobbies" : ["Reading", "Movies"]}}

person = "Alice"

print(f"{person}'s Name : {knowledge_base[person]["Age"]}")
print(f"{person}'s Occupation : {knowledge_base[person]["Occupation"]}")
print(f"{person}'s Hobbies : {", ".join(knowledge_base[person]["Hobbies"])}")