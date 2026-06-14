"""
Text Encryption into Image - Core Steganography Logic
Author / Portfolio Version: Hassan Abdulsalam Mohammed
Copyright (c) 2026 Hassan Abdulsalam Mohammed

This module hides encrypted text inside an image using RGB least-significant-bit
steganography. The text is encrypted with a SHA-256 based password stream before
it is embedded in the image.

Recommended output format: PNG.
"""

from __future__ import annotations

import hashlib
import os
import struct
from pathlib import Path
from typing import Iterable

from PIL import Image

MAGIC = b"STEGTXT1"  # 8 bytes
SALT_SIZE = 16
LENGTH_SIZE = 4
HEADER_SIZE = len(MAGIC) + SALT_SIZE + LENGTH_SIZE


class SteganographyError(Exception):
    """Raised when encoding or decoding fails."""


def _derive_seed(password: str, salt: bytes) -> bytes:
    if not password:
        raise SteganographyError("Password cannot be empty.")
    return hashlib.sha256(password.encode("utf-8") + salt).digest()


def _keystream(seed: bytes, length: int) -> bytes:
    output = bytearray()
    counter = 0
    while len(output) < length:
        output.extend(hashlib.sha256(seed + counter.to_bytes(8, "big")).digest())
        counter += 1
    return bytes(output[:length])


def _xor_bytes(data: bytes, key_stream: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, key_stream))


def _encrypt_text(text: str, password: str, salt: bytes) -> bytes:
    plain = text.encode("utf-8")
    seed = _derive_seed(password, salt)
    return _xor_bytes(plain, _keystream(seed, len(plain)))


def _decrypt_text(cipher: bytes, password: str, salt: bytes) -> str:
    seed = _derive_seed(password, salt)
    plain = _xor_bytes(cipher, _keystream(seed, len(cipher)))
    try:
        return plain.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SteganographyError("Wrong password or corrupted image data.") from exc


def _bytes_to_bits(data: bytes) -> Iterable[int]:
    for byte in data:
        for shift in range(7, -1, -1):
            yield (byte >> shift) & 1


def _bits_to_bytes(bits: list[int]) -> bytes:
    result = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for bit in bits[i:i + 8]:
            byte = (byte << 1) | bit
        result.append(byte)
    return bytes(result)


def image_capacity_bytes(image_path: str | Path) -> int:
    """Return how many payload bytes can be stored in the image."""
    with Image.open(image_path) as img:
        rgb = img.convert("RGB")
        width, height = rgb.size
        total_bits = width * height * 3
        return max(0, total_bits // 8 - HEADER_SIZE)


def encode_text_into_image(
    input_image: str | Path,
    output_image: str | Path,
    message: str,
    password: str,
) -> Path:
    """Encrypt a text message and hide it inside an image."""
    input_image = Path(input_image)
    output_image = Path(output_image)

    if not input_image.exists():
        raise SteganographyError(f"Input image not found: {input_image}")

    salt = os.urandom(SALT_SIZE)
    cipher = _encrypt_text(message, password, salt)
    payload = MAGIC + salt + struct.pack(">I", len(cipher)) + cipher

    img = Image.open(input_image).convert("RGB")
    pixels = list(img.getdata())
    capacity_bits = len(pixels) * 3
    payload_bits = list(_bytes_to_bits(payload))

    if len(payload_bits) > capacity_bits:
        capacity = capacity_bits // 8 - HEADER_SIZE
        raise SteganographyError(
            f"Message is too large for this image. Capacity: {capacity} bytes."
        )

    bit_index = 0
    new_pixels = []
    for r, g, b in pixels:
        channels = [r, g, b]
        for i in range(3):
            if bit_index < len(payload_bits):
                channels[i] = (channels[i] & 0xFE) | payload_bits[bit_index]
                bit_index += 1
        new_pixels.append(tuple(channels))

    encoded = Image.new("RGB", img.size)
    encoded.putdata(new_pixels)
    output_image.parent.mkdir(parents=True, exist_ok=True)
    encoded.save(output_image, format="PNG")
    return output_image


def decode_text_from_image(encoded_image: str | Path, password: str) -> str:
    """Extract encrypted text from an image and decrypt it using the password."""
    encoded_image = Path(encoded_image)
    if not encoded_image.exists():
        raise SteganographyError(f"Encoded image not found: {encoded_image}")

    img = Image.open(encoded_image).convert("RGB")
    bits: list[int] = []

    for r, g, b in img.getdata():
        bits.extend([r & 1, g & 1, b & 1])

    header_bits = bits[:HEADER_SIZE * 8]
    header = _bits_to_bytes(header_bits)
    if len(header) < HEADER_SIZE or header[:len(MAGIC)] != MAGIC:
        raise SteganographyError("No hidden message was found in this image.")

    salt = header[len(MAGIC):len(MAGIC) + SALT_SIZE]
    length = struct.unpack(">I", header[len(MAGIC) + SALT_SIZE:HEADER_SIZE])[0]

    start = HEADER_SIZE * 8
    end = start + length * 8
    cipher_bits = bits[start:end]
    if len(cipher_bits) < length * 8:
        raise SteganographyError("The hidden message data is incomplete or corrupted.")

    cipher = _bits_to_bytes(cipher_bits)
    return _decrypt_text(cipher, password, salt)
