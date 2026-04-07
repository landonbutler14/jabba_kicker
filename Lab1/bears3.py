from PIL import Image
import numpy as np
filename = 'bears_copy.jpg'
filepath = f"./{filename}"

file_out = 'bears3.jpg'
file_out_path = f"./{file_out}"

# Load the original image, and get its size and color mode.
orig_image = Image.open(filepath).convert("RGB")
width, height = orig_image.size
mode = orig_image.mode

# Show information about the original image.
print(f"Original image: {filename}")
print(f"Size: {width} x {height} pixels")
print(f"Mode: {mode}")

# Load all pixels from the image.
orig_pixel_map = orig_image.load()


# Examine all pixels in the image.
print("\nPixel data:")
for x in range(10):
    for y in range(10):
        pixel = orig_pixel_map[x, y]
        print(pixel)

#Same thing but for the ballon
ballon_image = Image.open("./red-balloon.png").convert("RGB")
widthb, heightb = ballon_image.size
ballon_image_map = ballon_image.load()


print(f"Size(balloon): {widthb} x {heightb} pixels")



# Create a new image matching the original image's color mode, and size.
#   Load all the pixels from this new image as well.
new_image = Image.new(mode, (width, height))

new_pixel_map = new_image.load()

# Modify each pixel in the new image.
for y in range(height):
    for x in range(width):
        new_pixel_map[x, y] = orig_pixel_map[x, y]

balloon_x = 0
balloon_y = 0

for yb in range(heightb):
    for xb in range(widthb):
        r, g, b = ballon_image_map[xb, yb]

        dest_x = balloon_x + xb
        dest_y = balloon_y + yb

        
        if 0 <= dest_x < width and 0 <= dest_y < height:
            new_pixel_map[dest_x, dest_y] = (r, g, b)


print(f"New pixel data",new_pixel_map)

new_image.save(file_out_path)


