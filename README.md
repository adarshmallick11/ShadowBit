# ShadowBit
### The LSB Image Steganography Tool

ShadowBit is a lightweight, command-line cybersecurity tool written in Python. It allows users to covertly hide secret text messages inside ordinary image files using Least Significant Bit (LSB) encoding. To the naked eye, the image remains unchanged, but the data is safely embedded within the pixels.

   _____ __               __               ____  _ __ 
  / ___// /_  ____  _____/ /___ _      __ / __ )(_) /_
  \__ \/ __ \/ __ \/ ___/ __/ \ \ /\ / // __  / / __/
 ___/ / / / / /_/ / /  / /_    \ V  V // /_/ / / /_  
/____/_/ /_/\__,_/_/   \__/     \_/\_//_____/_/\__/  


------------------------------------------------------------------
## FEATURES
------------------------------------------------------------------
* Stealth Mode: Modifies the LSB of pixels, making changes invisible to the human eye.
* Zero Trace: Runs entirely in memory and outputs a clean PNG file.
* Lossless Protection: Forces output to .png to prevent data corruption.
* Cross-Platform: Works on Windows, Linux, and macOS.
* CLI Interface: Scriptable and ready for remote server use.


------------------------------------------------------------------
## INSTALLATION
------------------------------------------------------------------
1. Prerequisites:
   You need Python 3.x installed.

2. Install Dependencies:
   ShadowBit uses the Pillow library for image processing.
   Command: pip install Pillow

3. Setup:
   Save the python script as 'shadowbit.py' in your desired folder.


------------------------------------------------------------------
## USAGE
------------------------------------------------------------------
Open your terminal or command prompt in the folder where the script is located.

1. Hide a Message (Encode):
   Command: python shadowbit.py encode -i input_image.jpg -m "Your Secret Message Here" -o result.png

   -i : Path to the source image (supports JPG, PNG, JPEG)
   -m : The secret text you want to hide
   -o : The name of the output file (Must be .png)

2. Reveal a Message (Decode):
   Command: python shadowbit.py decode -i result.png

   -i : Path to the encoded image


------------------------------------------------------------------
## HOW IT WORKS
------------------------------------------------------------------
ShadowBit utilizes LSB (Least Significant Bit) Steganography. 
1. It converts your secret text into a binary stream (0s and 1s).
2. It iterates through the RGB channels of the image pixels.
3. It replaces the last bit of every color value with a bit from your message.
4. Because the color value changes by only 1 (e.g., from 255 to 254), the visual difference is imperceptible.


------------------------------------------------------------------
## DISCLAIMER
------------------------------------------------------------------
For Educational Use Only.
This tool is created for educational purposes to demonstrate how data can be hidden within digital media. The author is not responsible for any misuse of this tool.