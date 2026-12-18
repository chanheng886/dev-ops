value = [{'I' : 1}, {'V' : 5}, {'X' : 10}, {'L' : 50}, {'C' : 100}, {'D' : 500}, {'M' : 1000} ]
for i in range(10):
  user_input = input("S: ")
  total = 0
  if user_input == "IIII" or user_input == "IIIII":
    continue
  for char in user_input:
      for item in value:
        for key, val in item.items():
          if char == key:
            total += val
  print(total)
