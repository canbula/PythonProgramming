def calculate_pyramid_height(blocks):
  height = 0
  needed = 1
  while blocks >= needed:
    blocks -= needed
    height += 1
    needed += 1
  return height
