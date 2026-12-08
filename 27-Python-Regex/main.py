import re

txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)
print(x)

#findall function

import re

txt = "The rain in Spain"
x = re.findall("ai", txt)
print(x)

#search function
txt = "The rain in Spain"
x = re.search("ai", txt)
print(x)

#match function
txt = "The rain in Spain"
x = re.match("The", txt)
print(x)