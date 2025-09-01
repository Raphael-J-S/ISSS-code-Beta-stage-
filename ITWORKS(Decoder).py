import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
# --- Helper Functions ---

def bits_to_text(bits):
    """Convert {-1,1} bits back to string."""
    bits = (bits + 1) // 2  # normalize {-1,1} -> {0,1}
    chars = []
    for b in range(0, len(bits), 8):
        byte = bits[b:b+8]
        if len(byte) < 8:
            break
        value = int(''.join(str(bit) for bit in byte), 2)
        chars.append(chr(value))
    return ''.join(chars)

def extract_message(received, sequences):
    """Extract hidden bits from stego using correlation."""
    extracted_bits = []
    for seq in sequences:
        corr = np.dot(received, seq)
        bit = 1 if corr > 0 else -1
        extracted_bits.append(bit)
    return np.array(extracted_bits)

# --- Decoder Process ---
def decode_message(stego_path, sequences_path="sequences.npy"):
    # 1. Load stego image
    stego_img = Image.open(stego_path).convert('RGB')
    received_flat = np.array(stego_img).reshape(-1)

    # 2. Load sequences
    sequences = np.load(sequences_path)

    # 3. Extract bits
    extracted_bits = extract_message(received_flat, sequences)

    # 4. Decode text
    recovered_text = bits_to_text(extracted_bits)
    print(f"Recovered message: {recovered_text}")
    
    plt.subplot(1,2,2)
    plt.title("Stego Image")
    plt.imshow(stego)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

    return recovered_text

# --- Run Example ---
if __name__ == "__main__":
    decode_message("stego_image_rgb.png")
