from bin_to_decimal import binary_to_decimal
from dec_to_hex import decimal_to_hexadecimal

def binary_to_hexadecimal(string):
  return decimal_to_hexadecimal(binary_to_decimal(string))