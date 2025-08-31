def count_characters(string):
  count_dict = {}

  for char in string:
    char = char.lower()
    if char in count_dict:
      count_dict[char] += 1
    else:
      count_dict[char] = 1

  return count_dict
