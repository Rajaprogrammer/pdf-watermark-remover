import os
from pdf2image import convert_from_path
from skimage import io
from PIL import Image
import numpy as np

# Ensure that the output directory exists
output_dir = './jiangyi3'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

def select_pixel2(r, g, b):
    """
    Function to check if a pixel's RGB values are within the 'light color' range.
    If the pixel is light (close to white), return True.
    """
    if r > 175 and r < 250 and g > 175 and g < 250 and b > 175 and b < 250:
        return True
    return False

def handle(imgs):
    """
    Function to process an image: it will change pixels that match the light color criteria to white (255, 255, 255).
    """
    for i in range(imgs.shape[0]):
        for j in range(imgs.shape[1]):
            if select_pixel2(imgs[i][j][0], imgs[i][j][1], imgs[i][j][2]):
                imgs[i][j][0] = imgs[i][j][1] = imgs[i][j][2] = 255  # Set the pixel to white
    return imgs

def process_and_save_page(page_num, dpi, total_pages):
    """
    Process each page individually and save the processed image as PNG
    """
    print(f"\nProcessing page {page_num} out of {total_pages}...")

    # Convert the current page at 600 DPI
    images = convert_from_path('./jiangyi3.pdf', dpi=dpi, first_page=page_num, last_page=page_num, use_pdftocairo=True)
    img = np.array(images[0])  # Convert the first page image to a NumPy array
    print(f"Page {page_num} converted to image. Shape: {img.shape}")

    # Process the image (e.g., watermark removal, pixel manipulation)
    img = handle(img)
    print(f"Page {page_num} processed.")

    # Convert NumPy array to Pillow Image and save as PNG
    img_pil = Image.fromarray(img)  # Convert NumPy array to PIL Image

    # Save the processed image to the output directory as PNG
    output_file = f'{output_dir}/img{page_num}.png'
    print(f"Saving processed image for page {page_num} to '{output_file}'...")
    img_pil.save(output_file, format='PNG')  # Save as PNG for lossless quality
    print(f"Page {page_num} saved successfully.")

def main():
    dpi = 500  # Target DPI set to 600 for 4K quality
    print(f"Starting PDF to image conversion at {dpi} DPI...")

    try:
        # Get total pages in the PDF
        total_pages = len(convert_from_path('./jiangyi3.pdf', dpi=dpi, use_pdftocairo=True))  # Get total page count
        print(f"PDF conversion complete. {total_pages} pages found.")

        # Process each page individually
        for page_num in range(1, total_pages + 1):
            process_and_save_page(page_num, dpi, total_pages)

    except Exception as e:
        print(f"Error during PDF conversion or image processing: {e}")

if __name__ == "__main__":
    main()
