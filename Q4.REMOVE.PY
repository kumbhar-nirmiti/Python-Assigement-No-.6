# WAP TO REMOVE ITEMS FROM SET ?

# WITH USING SET METHOD REMOVE
my_set = {"arya","dipak","roshan","sankalp","tuysha","pooja"}
my_set.remove("pooja")
print(my_set)

# WITH OUT USING SET METHOD REMOVE
my_set = {"arya","dipak","roshan","sankalp","tuysha","pooja"}
remove_items = {"pooja"}
new_set = my_set -remove_items
print(new_set)
