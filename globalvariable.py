

x = "awesome"

def myfunc():
  global x
  x = "fantastic"
print("Python is " + x)
myfunc()
print("python is " + x)