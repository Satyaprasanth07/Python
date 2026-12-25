s={"name":"Hemasri","age":18}
print(s.get("name"))
print(s.keys())
print(s.values())
print(s.items())
print(s.copy())
print(s.pop("age"))
print(s.values())
print(s.clear())
s={"Name": "Radha","Age":20}
print(s.popitem())
print(s)
print(s.update({"Name":30}))
print(s.update({"Name":"Rajini"}))
s.update({"Name":"Rajini"})
print(s)
s.setdefault("course","CSE")
print(s)



students = {
    "s1" : {"name":"krishna","age":60},
    "s2" : {"name":"Radha","age":65}
    }
print(students["s1"]["age"])
print(students["s2"]["name"])

a=10
complex=complex(a)
print(complex)

a=10
float=float(a)
print(float)

a=10.1
int=int(a)
print(int)

b=10.1
complex=complex(b)
print(complex)
