from hex_to_decimal import hexadecimal_to_decimal
from dec_to_binary import decimal_to_binary

def hexadecimal_to_binary(string):
  return decimal_to_binary(hexadecimal_to_decimal(string))