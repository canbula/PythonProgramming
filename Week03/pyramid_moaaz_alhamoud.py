def calculate_pyramid_height(number_of_blocks):
    height = 0
    # A pyramid with h rows needs 1 + 2 + ... + h = h * (h + 1) / 2 blocks.
    # Add one more row as long as there are enough blocks for it.
    while (height + 1) * (height + 2) // 2 <= number_of_blocks:
        height += 1
    return height
