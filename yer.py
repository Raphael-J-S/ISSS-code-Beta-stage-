import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# Parameters
gain = 0.5                 # stronger embedding to avoid noise
max_correlation_threshold = 0.005  # very strict correlation
text_message = "7th sem ECE"        # Message to hide

# --- Functions ---

# Convert text into bits {-1, 1}
def text_to_bits(text):
    bits = []
    for char in text:
        binval = bin(ord(char))[2:].rjust(8, '0')  # 8-bit binary
        bits.extend([1 if b == '1' else -1 for b in binval])
    return np.array(bits)

# Convert bits back into text
def bits_to_text(bits):
    bits = (bits + 1) // 2  # normalize {-1,1} to {0,1}
    chars = []
    for b in range(0, len(bits), 8):
        byte = bits[b:b+8]
        if len(byte) < 8:
            break
        value = int(''.join(str(bit) for bit in byte), 2)
        chars.append(chr(value))
    return ''.join(chars)

# Generate adaptive pseudo-random sequences
def generate_adaptive_sequences(cover, num_sequences, threshold):
    sequences = []
    for _ in range(num_sequences):
        while True:
            seq = np.random.choice([-1, 1], size=(cover.size,))
            corr = np.corrcoef(cover, seq)[0, 1]
            if abs(corr) < threshold:
                sequences.append(seq)
                break
    return np.array(sequences)

# Extract message bits
def extract_message(received, sequences):
    extracted_bits = []
    for seq in sequences:
        corr = np.dot(received, seq)
        bit = 1 if corr > 0 else -1
        extracted_bits.append(bit)
    return np.array(extracted_bits)

# --- Main Process ---

# 1. Load cover image
cover_img = Image.open('cover_image.png').convert('RGB')
cover = np.array(cover_img)
cover_flat = cover.reshape(-1)

# 2. Encode "HELLO"
message_bits = text_to_bits(text_message)
num_bits = len(message_bits)
print(f"Hiding message: {text_message} ({num_bits} bits)")

# 3. Generate adaptive sequences
print("Generating adaptive pseudo-random sequences...")
sequences = generate_adaptive_sequences(cover_flat, num_bits, max_correlation_threshold)

# 4. Embed the message
E = np.sum([m * s for m, s in zip(message_bits, sequences)], axis=0)
stego_flat = cover_flat + gain * E
stego_flat = np.clip(stego_flat, 0, 255).astype(np.uint8)
stego = stego_flat.reshape(cover.shape)

# 5. Save stego image
stego_img = Image.fromarray(stego)
stego_img.save('stego_image_rgb.png')
print("Stego image saved as 'stego_image_rgb.png'.")

# --- Receiver Side ---

# 6. Load stego image
received_img = Image.open('stego_image_rgb.png').convert('RGB')
received_flat = np.array(received_img).reshape(-1)

# 7. Extract hidden message
extracted_bits = extract_message(received_flat, sequences)

# 8. Decode message
recovered_text = bits_to_text(extracted_bits)
print(f"Recovered message: {recovered_text}")

# 9. Show Images
plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.title("Original Cover Image")
plt.imshow(cover)
plt.axis('off')

plt.subplot(1,2,2)
plt.title("Stego Image")
plt.imshow(stego)
plt.axis('off')

plt.tight_layout()
plt.show()
