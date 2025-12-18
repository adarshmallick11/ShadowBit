print(r"""
   _____ _               _                   ____  _ _   
  / ____| |             | |                 |  _ \(_) |  
 | (___ | |__   __ _  __| | _____      __   | |_) |_| |_ 
  \___ \| '_ \ / _` |/ _` |/ _ \ \ /\ / /   |  _ <| | __|
  ____) | | | | (_| | (_| | (_) \ V  V /    | |_) | | |_ 
 |_____/|_| |_|\__,_|\__,_|\___/ \_/\_/     |____/|_|\__|
                                                         
      -- The LSB Image Steganography Tool --
""")
import argparse
import os
from PIL import Image

class SteganographyTool:
    def __init__(self):
        # A unique sequence to mark the end of the message
        self.delimiter = "<END_OF_MESSAGE>"

    def _string_to_bin(self, data):
        """Convert string to binary string."""
        if isinstance(data, str):
            return ''.join([format(ord(i), "08b") for i in data])
        elif isinstance(data, bytes):
            return ''.join([format(i, "08b") for i in data])
        elif isinstance(data, int) or isinstance(data, np.uint8):
            return format(data, "08b")
        else:
            raise TypeError("Input type not supported")

    def _bin_to_string(self, binary_data):
        """Convert binary string to standard string."""
        all_bytes = [binary_data[i: i+8] for i in range(0, len(binary_data), 8)]
        decoded_data = ""
        for byte in all_bytes:
            decoded_data += chr(int(byte, 2))
            # Check for delimiter as we build the string to stop early
            if decoded_data.endswith(self.delimiter):
                return decoded_data[:-len(self.delimiter)]
        return decoded_data

    def encode(self, image_path, secret_message, output_path):
        """Hide a message inside an image."""
        print(f"[*] Loading image: {image_path}")
        try:
            image = Image.open(image_path, 'r')
            image = image.convert('RGB') # Force RGB (strips transparency if present)
        except FileNotFoundError:
            print(f"[!] Error: File {image_path} not found.")
            return

        # Prepare message with delimiter
        full_message = secret_message + self.delimiter
        binary_message = self._string_to_bin(full_message)
        data_len = len(binary_message)
        
        # Check capacity
        width, height = image.size
        max_bytes = (width * height * 3) // 8
        print(f"[*] Image capability: {max_bytes} characters")
        print(f"[*] Message length: {len(full_message)} characters")
        
        if len(full_message) > max_bytes:
            print(f"[!] Error: Message is too large for this image. Need larger image.")
            return

        print("[*] Encoding data...")
        
        data_index = 0
        pixels = list(image.getdata())
        new_pixels = []

        # Iterate through pixels and modify bits
        for pixel in pixels:
            # If we have encoded the whole message, just copy the rest of the pixels
            if data_index >= data_len:
                new_pixels.append(pixel)
                continue

            r, g, b = pixel
            
            # Modify R
            if data_index < data_len:
                r = (r & ~1) | int(binary_message[data_index])
                data_index += 1
            
            # Modify G
            if data_index < data_len:
                g = (g & ~1) | int(binary_message[data_index])
                data_index += 1
                
            # Modify B
            if data_index < data_len:
                b = (b & ~1) | int(binary_message[data_index])
                data_index += 1
                
            new_pixels.append((r, g, b))

        # Create new image
        new_image = Image.new(image.mode, image.size)
        new_image.putdata(new_pixels)
        
        new_image.save(output_path, "PNG")
        print(f"[+] Success! Encoded image saved to: {output_path}")

    def decode(self, image_path):
        """Retrieve a message from an image."""
        print(f"[*] Loading image: {image_path}")
        try:
            image = Image.open(image_path, 'r')
            image = image.convert('RGB')
        except FileNotFoundError:
            print(f"[!] Error: File {image_path} not found.")
            return

        print("[*] Decoding data...")
        pixels = list(image.getdata())
        
        binary_data = ""
        for pixel in pixels:
            r, g, b = pixel
            binary_data += str(r & 1)
            binary_data += str(g & 1)
            binary_data += str(b & 1)

        # Convert to text
        decoded_msg = self._bin_to_string(binary_data)
        
        print("\n" + "="*30)
        print("HIDDEN MESSAGE FOUND:")
        print("="*30)
        print(decoded_msg)
        print("="*30 + "\n")

# --- MAIN CLI HANDLER ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Steganography Tool (CLI) - Hide text in images")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Encode Command
    encode_parser = subparsers.add_parser('encode', help='Hide a message in an image')
    encode_parser.add_argument('-i', '--image', required=True, help='Input image file path')
    encode_parser.add_argument('-m', '--message', required=True, help='Secret message to hide')
    encode_parser.add_argument('-o', '--output', default='output.png', help='Output file name (must be PNG)')

    # Decode Command
    decode_parser = subparsers.add_parser('decode', help='Reveal a message from an image')
    decode_parser.add_argument('-i', '--image', required=True, help='Encoded image file path')

    args = parser.parse_args()
    tool = SteganographyTool()

    if args.command == 'encode':
        tool.encode(args.image, args.message, args.output)
    elif args.command == 'decode':
        tool.decode(args.image)
    else:
        parser.print_help()
