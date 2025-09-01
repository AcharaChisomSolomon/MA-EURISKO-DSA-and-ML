def binary_to_decimal(string):
  index = len(string) - 1
  total = 0

  while (index >= 0):
    number = int(string[(index * -1) - 1])
    total += number * (2 ** index)
    index -= 1

  return str(total)