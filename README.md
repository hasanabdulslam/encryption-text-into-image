# Text Encryption into Image

![Project Banner](docs/screenshots/00_project_banner.png)

**Text Encryption into Image** is a portfolio-ready software project that demonstrates how a secret text message can be encrypted and hidden inside an image using steganography.

This public GitHub version was cleaned, documented, and prepared by **Hassan Abdulsalam Mohammed**.

> Note: the original uploaded archive contained only compiled Windows binary files. The public repository keeps a clean source-code implementation and removes private/university identity from the GitHub version.

---

## Project Overview

The project allows a user to:

1. Select an image.
2. Enter a secret text message.
3. Enter a password.
4. Encrypt the message.
5. Hide the encrypted data inside image pixels.
6. Decode the hidden text later using the correct password.

The main idea is to combine **basic cryptography** with **image steganography** so that the output image still looks normal while carrying hidden encrypted information.

---

## Key Features

- Password-based text encryption before embedding.
- Hide encrypted text inside PNG images.
- Decode hidden text only with the correct password.
- RGB least-significant-bit steganography.
- GUI demo using Python Tkinter.
- CLI support for encode/decode operations.
- Clean GitHub documentation with diagrams and screenshots.
- Sanitized public version without university identity or private binaries.

---

## Screenshots and Explanation

### Application Interface Concept

![Application Interface](docs/screenshots/01_application_interface_concept.png)

The interface workflow is simple: choose an image, write the secret text, enter a password, and generate an encoded image.

### Encryption and Steganography Pipeline

![Pipeline](docs/screenshots/02_encryption_steganography_pipeline.png)

The message is encrypted first, then the encrypted payload is embedded into the image. This means the hidden data is not stored as readable plain text.

### LSB Embedding Visualization

![LSB](docs/screenshots/03_lsb_embedding_visualization.png)

The system uses least-significant-bit embedding, where tiny changes are made to pixel values to store encrypted bits without visibly changing the image.

### Encode and Decode Features

![Encode Decode](docs/screenshots/04_encode_decode_features.png)

The project includes both encoding and decoding logic. The correct password is required to recover the original message.

### Clean Repository Structure

![Repository Structure](docs/screenshots/05_clean_repository_structure.png)

The repository is organized for GitHub and portfolio presentation, with source code, documentation, demo assets, and screenshots.

### Sanitization and Privacy

![Sanitization](docs/screenshots/06_sanitization_privacy.png)

Private compiled binaries and university branding were removed from the public version.

---

## Technologies Used

- Python 3
- Tkinter
- Pillow
- Image processing
- Steganography
- Password-based encryption logic
- File handling

---

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the GUI app:

```bash
python src/app.py
```

Run from command line:

```bash
python src/cli.py encode --input assets/images/demo_input_image.png --output encoded_output.png --message "Hidden message" --password "my-password"

python src/cli.py decode --input encoded_output.png --password "my-password"
```

---

## Project Structure

```text
encryption-text-into-image/
├── README.md
├── requirements.txt
├── src/
│   ├── app.py
│   ├── cli.py
│   └── steganography.py
├── assets/images/
│   ├── demo_input_image.png
│   └── demo_encoded_output.png
├── docs/
│   ├── PROJECT_ANALYSIS.md
│   ├── INTERFACE_EXPLANATIONS.md
│   ├── SANITIZATION_REPORT.md
│   └── screenshots/
└── legacy_original_removed/
    └── README.md
```

---

## Author

**Hassan Abdulsalam Mohammed**

This GitHub portfolio version was modified, cleaned, documented, and prepared by Hassan Abdulsalam Mohammed.

© 2026 Hassan Abdulsalam Mohammed. All rights reserved for the modifications, documentation, screenshots, and portfolio-ready public version.


## Additional Documentation

- [Original Archive Analysis](docs/ORIGINAL_ARCHIVE_ANALYSIS.md)
