import os
from PIL import Image

def images_to_pdf(image_dir, output_pdf):
    """
    Combine all PNG images from the specified directory into a single PDF.

    Args:
    image_dir (str): Directory containing the PNG images to be combined.
    output_pdf (str): The output file name for the resulting PDF.
    """
    # List all PNG files in the directory
    image_files = [f for f in os.listdir(image_dir) if f.endswith('.png')]

    if not image_files:
        print("No PNG images found in the directory!")
        return

    # Sort the images in the directory to ensure they are in order
    image_files.sort(key=lambda x: int(x.replace('img', '').replace('.png', '')))  # Sort by image number

    # Open the first image to start the PDF
    first_image = Image.open(os.path.join(image_dir, image_files[0]))

    # Convert the first image to 'RGB' mode if it's in 'RGBA' or 'P' mode
    if first_image.mode in ("RGBA", "P"):
        first_image = first_image.convert("RGB")

    # Collect the rest of the images
    remaining_images = []

    for image_file in image_files[1:]:
        img = Image.open(os.path.join(image_dir, image_file))

        # Convert each image to 'RGB' if needed
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        remaining_images.append(img)

    # Save all the images as a single PDF
    first_image.save(output_pdf, save_all=True, append_images=remaining_images, resolution=100.0, quality=95)

    print(f"PDF created successfully: {output_pdf}")

# Example usage
image_dir = './jiangyi3'  # Directory where your PNG images are saved
output_pdf = './jiangyi3_combined.pdf'  # Output PDF file name

images_to_pdf(image_dir, output_pdf)
