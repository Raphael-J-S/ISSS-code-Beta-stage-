🔹 Overview

Spread Spectrum Steganography hides information in images by spreading the message bits across a wide spectrum of pseudo-random sequences. This approach is resistant to noise and distortions compared to traditional LSB methods.

Our implementation adds two key improvements:

Adaptive Sequence Generation – pseudo-random sequences are generated adaptively with respect to the cover image, rejecting any sequence with high correlation to the cover.

Key-Based Regeneration – both encoder and decoder use a secret key to generate the same sequence set deterministically, eliminating the need for sharing extra side files.

🔹 Features

Hide and recover text messages in RGB images

Adaptive pseudo-random sequence generation (correlation-aware)

Key-controlled deterministic sequence regeneration

Support for adjustable embedding strength (gain) and correlation threshold (rho_max)

Simple encoder/decoder separation for modular use

Error-resilient recovery inspired by spread spectrum communication systems

🔹 Workflow

Encoding (Embedding)

Convert text → polar bits (-1, +1)

Generate adaptive pseudo-random sequences based on cover image & key

Embed message bits into the cover image with spread spectrum modulation

Save stego image

Decoding (Extraction)

Load stego image

Regenerate identical sequences with the same key

Perform correlation detection to recover message bits

Convert bits → text

Current Limitations

Message length must currently be provided to the decoder

No compression or M-ary modulation yet (bit expansion = 8× message length)

Best suited for testing with moderate message sizes

Work-in-progress: error correction & embedded message-length header
