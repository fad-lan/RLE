from PIL import Image

# Load the PNG image
image = Image.open('Image C.bmp')

# Get the pixel values as a 1D array
pixels = list(image.getdata())

# Example RLE compression function
def rle_compress(data):
    compressed_data = []
    current_value = data[0]
    run_length = 1

    for i in range(1, len(data)):
        if data[i] == current_value:
            run_length += 1
        else:
            compressed_data.extend([run_length, current_value])
            current_value = data[i]
            run_length = 1

    compressed_data.extend([run_length, current_value])

    return compressed_data

# Example RLE decompression function
def rle_decompress(compressed_data):
    decompressed_data = []
    for i in range(0, len(compressed_data), 2):
        run_length = compressed_data[i]
        pixel_value = compressed_data[i + 1]
        decompressed_data.extend([pixel_value] * run_length)
    return decompressed_data

# Compress the pixel values using RLE
compressed_data = rle_compress(pixels)

# Print the compressed data (this is a simple example, actual usage may vary)
print(compressed_data)

# Decompress the pixel values
decompressed_pixels = rle_decompress(compressed_data)

# Convert the 1D array back to a flat image
width, height = image.size
decompressed_image = Image.new('RGB', (width, height))
decompressed_image.putdata(decompressed_pixels)

# Save the decompressed image
decompressed_image.save('Image C Decompress.bmp')

# Print a message
print("Decompressed image saved as 'Times New Roman Decompress.png'")
