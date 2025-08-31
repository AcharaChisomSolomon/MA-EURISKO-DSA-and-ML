def get_union(array1, array2):
  new_array = []

  for val in array1:
    if val not in new_array:
      new_array.append(val)

  for val in array2:
    if val not in new_array:
      new_array.append(val)

  return new_array
