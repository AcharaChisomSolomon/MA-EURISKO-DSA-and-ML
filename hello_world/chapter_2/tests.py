from bin_to_decimal import binary_to_decimal
from hex_to_decimal import hexadecimal_to_decimal
from dec_to_binary import decimal_to_binary
from dec_to_hex import decimal_to_hexadecimal
from bin_to_hex import binary_to_hexadecimal
from hex_to_binary import hexadecimal_to_binary

tests = [
  {
    "function": binary_to_decimal,
    "input": '11010',
    "output": '26'
  },
  {
    "function": binary_to_decimal,
    "input": '0',
    "output": '0'
  },
  {
    "function": hexadecimal_to_decimal,
    "input": "3B07F",
    "output": "241791"
  },
  {
    "function": hexadecimal_to_decimal,
    "input": "F",
    "output": "15"
  },
  {
    "function": decimal_to_binary,
    "input": '26',
    "output": '11010'
  },
  {
    "function": decimal_to_binary,
    "input": '0',
    "output": '0'
  },
  {
    "function": decimal_to_binary,
    "input": '32',
    "output": '100000'
  },
  {
    "function": decimal_to_hexadecimal,
    "input": '241791',
    "output": '3B07F'
  },
  {
    "function": decimal_to_hexadecimal,
    "input": '0',
    "output": '0'
  },
  {
    "function": binary_to_hexadecimal,
    "input": "11010",
    "output": "1A"
  },
  {
      "function": binary_to_hexadecimal,
      "input": "11111111",
      "output": "FF"
  },
  {
      "function": binary_to_hexadecimal,
      "input": "0",
      "output": "0"
  },
  {
      "function": binary_to_hexadecimal,
      "input": "1010101010",
      "output": "2AA"
  },
  {
    "function": hexadecimal_to_binary,
    "input": "1A",
    "output": "11010"
  },
  {
      "function": hexadecimal_to_binary,
      "input": "FF",
      "output": "11111111"
  },
  {
      "function": hexadecimal_to_binary,
      "input": "0",
      "output": "0"
  },
  {
      "function": hexadecimal_to_binary,
      "input": "2AA",
      "output": "1010101010"
  }
]

num_successes = 0
num_failures = 0

for test in tests:
  function = test["function"]
  input = test["input"]
  desired_output = test["output"]
  actual_output = function(input)

  if desired_output == actual_output:
    num_successes += 1
  else:
    num_failures += 1
    function_name = function.__name__
    print('')
    print(f'{function_name} failed on input "{input}"')
    print(f'\texpected output: {desired_output}')
    print(f'\tactual output: {actual_output}')

print(f'Testing complete: {num_successes} succcesses and {num_failures} failures')