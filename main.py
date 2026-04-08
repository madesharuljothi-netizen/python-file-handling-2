
with open("hm.txt", "w")as file:
    file.write("Hi! I am an alien and I love playing cricket")
file.close()


with open("hm.txt", "r")as file:
  data = file.readlines()
  print("Words in this file are....")
  for line in data:
     word = line.split()
     print(word)
file.close
