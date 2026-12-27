def calculate_pyramid_height(block_count):
    """Return the number of complete layers of a pyramid."""
    height = 0
    next_layer = 1
    while block_count >= next_layer:
        block_count -= next_layer
        height += 1
        next_layer += 1
    return height
