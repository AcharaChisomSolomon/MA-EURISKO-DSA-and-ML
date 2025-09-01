def decimal_to_binary(string):
  number = int(string)
  if string == '0':
    return '0'
  
  num_slots = 0
  while (2 ** num_slots) <= int(string):
    num_slots += 1
  slots = ['0' for i in range(num_slots)]
  
  index = num_slots - 1
  number = int(string)
  while index >= 0:
    if 2 ** index > number:
      index -= 1
      continue
    else:
      slots[(index * -1) - 1] = str(number // (2 ** index))
      number -= (number // (2 ** index)) * (2 ** index)
      index -= 1
  return ''.join(slots)