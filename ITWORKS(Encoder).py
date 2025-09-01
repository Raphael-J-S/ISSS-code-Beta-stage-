import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
# --- Helper Functions ---

def text_to_bits(text):
    """Convert text into {-1, 1} bits."""
    bits = []
    for char in text:
        binval = bin(ord(char))[2:].rjust(8, '0')
        bits.extend([1 if b == '1' else -1 for b in binval])
    return np.array(bits)

def generate_adaptive_sequences(cover, num_sequences, threshold):
    """Generate pseudo-random sequences with low correlation to cover."""
    sequences = []
    for _ in range(num_sequences):
        while True:
            seq = np.random.choice([-1, 1], size=(cover.size,))
            corr = np.corrcoef(cover, seq)[0, 1]
            if abs(corr) < threshold:
                sequences.append(seq)
                break
    return np.array(sequences)

# --- Encoder Process ---
def encode_message(cover_path, output_path, message, gain=0.2, threshold=0.005):
    # 1. Load cover image
    cover_img = Image.open(cover_path).convert('RGB')
    cover = np.array(cover_img)
    cover_flat = cover.reshape(-1)

    # 2. Convert message to bits
    message_bits = text_to_bits(message)
    num_bits = len(message_bits)
    print(f"Encoding message: {message} ({num_bits} bits)")

    # 3. Generate sequences
    print("Generating adaptive sequences...")
    sequences = generate_adaptive_sequences(cover_flat, num_bits, threshold)

    # 4. Embed message
    E = np.sum([m * s for m, s in zip(message_bits, sequences)], axis=0)
    stego_flat = cover_flat + gain * E
    stego_flat = np.clip(stego_flat, 0, 255).astype(np.uint8)
    stego = stego_flat.reshape(cover.shape)

    # 5. Save stego image + sequences
    stego_img = Image.fromarray(stego)
    stego_img.save(output_path)
    print(f"Stego image saved as {output_path}")

    # Save sequences to npy file (needed for decoding)
    np.save("sequences.npy", sequences)
    print("Sequences saved as sequences.npy")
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

# --- Run Example ---
if __name__ == "__main__":
    encode_message("cover_image.png", "stego_image_rgb.png", "7th sem ECE")
