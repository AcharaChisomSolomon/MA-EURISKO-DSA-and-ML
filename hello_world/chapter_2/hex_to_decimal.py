def hexadecimal_to_decimal(string):
  hex_vals = {
    'A': 10,
    'B': 11,
    'C': 12,
    'D': 13,
    'E': 14,
    'F': 15
  }

  power = len(string) - 1
  decimal = 0

  while power >= 0:
    number = string[(power * -1) - 1]
    if number in hex_vals:
      number = hex_vals[number]
    number = int(number)

    decimal += number * (16 ** power)
    power -= 1

  return str(decimal)