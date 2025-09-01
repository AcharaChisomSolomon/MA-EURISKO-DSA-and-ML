def decimal_to_hexadecimal(string):
  if string == '0':
    return '0'
  
  num_slots = 0
  while (16 ** num_slots) <= int(string):
    num_slots += 1
  slots = ['0' for i in range(num_slots)]

  dec_to_hex = {
    '10': 'A',
    '11': 'B',
    '12': 'C',
    '13': 'D',
    '14': 'E',
    '15': 'F'
  }
  
  index = num_slots - 1
  number = int(string)
  while index >= 0:
    if 16 ** index > number:
      index -= 1
      continue
    else:
      slot = str(number // (16 ** index))
      if slot in dec_to_hex:
        slot = dec_to_hex[slot]
      slots[(index * -1) - 1] = slot
      number -= (number // (16 ** index)) * (16 ** index)
      index -= 1
  return ''.join(slots)