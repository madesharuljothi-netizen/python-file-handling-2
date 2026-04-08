
with open("hello.txt", "w")as file:
    file.write("Hi! I am a penguin and I am 1 year old")
file.close()


with open("hello.txt", "r")as file:
  data = file.readlines()
  print("Words in this file are....")
  for line in data:
     word = line.split()
     print(word)
file.close
