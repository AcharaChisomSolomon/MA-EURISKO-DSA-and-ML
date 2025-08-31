from check_if_symmetric import check_if_symmetric
from convert_to_numbers import convert_to_numbers
from convert_to_letters import convert_to_letters
from get_intersection import get_intersection
from get_union import get_union
from count_characters import count_characters
from is_prime import is_prime

tests = [
  {
    'function': check_if_symmetric,
    'input': ['racecar'],
    'output': True
  },
  {
    'function': check_if_symmetric,
    'input': ['batman'],
    'output': False
  },
  {
    'function': convert_to_numbers,
    'input': ['a cat'],
    'output': [1, 0, 3, 1, 20]
  },
  {
    'function': convert_to_numbers,
    'input': ['good books'],
    'output': [7, 15, 15, 4, 0, 2, 15, 15, 11, 19]
  },
  {
    'function': convert_to_letters,
    'input': [[1, 0, 3, 1, 20]],
    'output': 'a cat'
  },
  {
    'function': convert_to_letters,
    'input': [[7, 15, 15, 4, 0, 2, 15, 15, 11, 19]],
    'output': 'good books'
  },
  {
    'function': get_intersection,
    'input': [[1, 2, 3, 4], [2, 3, 4, 5, 6]],
    'output': [2, 3, 4]
  },
  {
    'function': get_intersection,
    'input': [[], []],
    'output': []
  },
  {
    'function': get_union,
    'input': [[1, 2, 3, 4], [2, 3, 4, 5, 6]],
    'output': [1, 2, 3, 4, 5, 6]
  },
  {
    'function': get_union,
    'input': [[], [1]],
    'output': [1]
  },
  {
    'function': count_characters,
    'input': ['A cat!!!'],
    'output': { 'a': 2, 'c': 1, 't': 1, ' ': 1, '!': 3 }
  },
  {
    'function': count_characters,
    'input': [''],
    'output': {}
  }, {
    'function': is_prime,
    'input': [0],
    'output': False
  },
  {
    'function': is_prime,
    'input': [5],
    'output': True
  }
]

num_successes = 0
num_failures = 0

for test in tests:
  function = test['function']
  test_input = test['input']
  desired_output = test['output']
  actual_output = function(*test_input)

  if actual_output == desired_output:
    num_successes += 1
  else:
    num_failures += 1
    function_name = function.__name__
    print('')
    print(f'{function_name} failed on input {test_input}')
    print(f'\tActual output: {actual_output}')
    print(f'\tDesired output: {desired_output}')

print(f'Testing complete: {num_successes} successes and {num_failures} failures.')