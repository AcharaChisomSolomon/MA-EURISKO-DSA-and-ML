def get_intersection(array1, array2):
  new_array = []

  for val in array1:
    if val not in new_array and val in array2:
      new_array.append(val)


  return new_array
