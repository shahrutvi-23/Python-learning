thisdict = {
  "model1": "Ford",
  "model": "Mustang",
  "year": 1964
}
#print(thisdict)
# x = thisdict["year"]
print(thisdict["year"])
print(thisdict.get("model"))
print(thisdict.keys())
thisdict.update({"year": 2020})
print(thisdict["year"])