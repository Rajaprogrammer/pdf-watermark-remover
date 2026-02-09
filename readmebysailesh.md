# PDF Watermark Remover and PDF to Image Converter

This tool is designed to **remove watermarks** from **PDF documents**, convert the pages into high-quality images, and then combine those images back into a single **PDF** document.

## Features

- **PDF to Image Conversion**: Convert each page of the PDF into a high-resolution **PNG image** at **600 DPI**.
- **Watermark Removal**: Process each image to remove any light-colored watermark pixels.
- **Image to PDF**: Combine the processed images back into a single **PDF** file.
- **Lossless Quality**: The images are saved in **PNG format** to preserve the highest quality.

## Requirements

Before running the script, make sure you have the following installed:

- **Python 3.x**
- **Pillow**: Python Imaging Library (PIL) fork for image manipulation.
- **pdf2image**: Python library to convert PDF files to images.
- **Ghostscript** (optional but recommended for better PDF-to-image conversion performance).

### Installation

To install the necessary Python libraries, run:

```bash
pip install Pillow pdf2image numpy scikit-image
For Ghostscript (which is required for pdf2image to work with high DPI conversion), you can install it using:

On Ubuntu/Debian:
bash
Copy code
sudo apt-get install ghostscript
On macOS (using Homebrew):
bash
Copy code
brew install ghostscript
On Windows:
Download and install Ghostscript from the official website: https://www.ghostscript.com/download.html

How to Use
1. Watermark Removal and Image Conversion
The script converts each page of a PDF document into an image at 600 DPI resolution, processes the image to remove watermarks, and saves the processed images as PNG files.

Steps:
Place your PDF file in the same directory as the script or specify the path to the PDF file inside the script.

Run the script watermark.py using the following command:

bash
Copy code
python3 watermark.py
What it does:
The script will convert each page of the PDF into a PNG image.

It will remove any watermarks from the images (if detected based on pixel color).

The processed images will be saved in a folder called jiangyi3 (or any specified output directory).

2. Convert PNG Images Back to PDF
Once all the pages are processed and saved as PNG images, you can combine them into a single PDF file using the script png_to_pdf.py.

Steps:
Ensure the PNG images are in the directory specified in the script (e.g., jiangyi3/).

Run the script png_to_pdf.py using the following command:

bash
Copy code
python3 png_to_pdf.py
What it does:
The script will combine all PNG images in the specified directory into a single PDF.

The resulting PDF will be saved with the name jiangyi3_combined.pdf (or any specified output file name).

File Structure
The project contains the following files:

pgsql
Copy code
├── watermark.py            # Script to remove watermarks and convert PDF to PNG images.
├── png_to_pdf.py          # Script to combine PNG images into a single PDF.
├── jiangyi3/              # Directory to store processed PNG images (created during PDF to image conversion).
├── jiangyi3_combined.pdf  # The resulting PDF file after combining the PNG images.
└── README.md              # This readme file.
watermark.py
This script handles the PDF to Image conversion and watermark removal.

Converts PDF pages to images at 600 DPI.

Removes watermarks from the images based on pixel color.

Saves images as PNG in the specified directory (jiangyi3/).

png_to_pdf.py
This script combines the PNG images generated from the previous step into a single PDF.

Combines all PNG images in the specified directory (jiangyi3/).

Saves the output PDF as jiangyi3_combined.pdf.

Output
PNG Images: The processed PNG images are saved in the jiangyi3/ folder.

PDF: The final PDF file (after combining the images) will be saved as jiangyi3_combined.pdf in the current directory.

Example Output:
Processed image files:

bash
Copy code
jiangyi3/img1.png
jiangyi3/img2.png
...
Final PDF file:

Copy code
jiangyi3_combined.pdf
Additional Notes
600 DPI: This ensures high-quality, 4K resolution for each page of the PDF. The output images are very high resolution, suitable for printing or further editing.

PNG Format: The images are saved as PNG to preserve lossless quality.

Memory Management: The script processes each page of the PDF one at a time to avoid overwhelming the system's memory.

Troubleshooting
Out of Memory Error: If you encounter memory issues (especially with large PDFs), try converting the PDF at a lower DPI (e.g., 300 DPI) in the script.

Missing Ghostscript: If the pdf2image library cannot convert the PDF, ensure that Ghostscript is installed properly on your system.

License
This project is licensed under the MIT License - see the LICENSE file for details.

