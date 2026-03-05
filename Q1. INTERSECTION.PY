# from the given sets removes common items  in new sets ?
set1 = {"python","java","html"}
set2 = {"r","spark","c++","html"}
set3 = {"python","html","golang"}
set4=set1.intersection(set2,set3)
print(set4)

# WITH OUT USING FUNCTIONS:
set1 = {"python","java","html"}
set2 = {"r","spark","c++","html"}
set3 = {"python","html","golang"}
res_set = set1 & set2 & set3
print(res_set)