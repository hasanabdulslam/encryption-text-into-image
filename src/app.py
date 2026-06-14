"""
Text Encryption into Image - Simple GUI Demo
Author / Portfolio Version: Hassan Abdulsalam Mohammed
Copyright (c) 2026 Hassan Abdulsalam Mohammed

Run:
    python src/app.py
"""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

from steganography import (
    SteganographyError,
    decode_text_from_image,
    encode_text_into_image,
    image_capacity_bytes,
)


class EncryptionImageApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Text Encryption into Image")
        self.geometry("760x560")
        self.configure(bg="#f5f7fb")

        self.image_path = tk.StringVar()
        self.password = tk.StringVar()
        self.status = tk.StringVar(value="Select an image, enter text and password, then encode.")

        self._build_ui()

    def _build_ui(self) -> None:
        title = tk.Label(
            self,
            text="Text Encryption into Image",
            font=("Arial", 22, "bold"),
            bg="#f5f7fb",
            fg="#1f2937",
        )
        title.pack(pady=(20, 5))

        subtitle = tk.Label(
            self,
            text="Hide encrypted messages inside PNG images using steganography.",
            font=("Arial", 11),
            bg="#f5f7fb",
            fg="#4b5563",
        )
        subtitle.pack(pady=(0, 15))

        panel = tk.Frame(self, bg="white", padx=20, pady=20)
        panel.pack(fill="both", expand=True, padx=24, pady=10)

        tk.Button(panel, text="Choose Image", command=self.choose_image, width=18).grid(row=0, column=0, sticky="w")
        tk.Entry(panel, textvariable=self.image_path, width=70).grid(row=0, column=1, padx=10, pady=5)

        tk.Label(panel, text="Password:", bg="white", anchor="w").grid(row=1, column=0, sticky="w", pady=5)
        tk.Entry(panel, textvariable=self.password, show="*", width=70).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(panel, text="Message:", bg="white", anchor="w").grid(row=2, column=0, sticky="nw", pady=5)
        self.message_box = tk.Text(panel, height=8, width=70)
        self.message_box.grid(row=2, column=1, padx=10, pady=5)

        actions = tk.Frame(panel, bg="white")
        actions.grid(row=3, column=1, sticky="w", padx=10, pady=15)
        tk.Button(actions, text="Encode Text into Image", command=self.encode_message, width=24).pack(side="left", padx=(0, 10))
        tk.Button(actions, text="Decode Text from Image", command=self.decode_message, width=24).pack(side="left")

        tk.Label(panel, textvariable=self.status, bg="white", fg="#2563eb", wraplength=600, justify="left").grid(
            row=4, column=1, sticky="w", padx=10, pady=5
        )

    def choose_image(self) -> None:
        path = filedialog.askopenfilename(
            title="Choose image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp"), ("All files", "*.*")],
        )
        if path:
            self.image_path.set(path)
            try:
                capacity = image_capacity_bytes(path)
                self.status.set(f"Selected image capacity: approximately {capacity} message bytes.")
            except Exception:
                self.status.set("Image selected.")

    def encode_message(self) -> None:
        image = self.image_path.get().strip()
        password = self.password.get()
        message = self.message_box.get("1.0", "end").strip()
        if not image or not password or not message:
            messagebox.showwarning("Missing data", "Please choose an image, enter a password, and write a message.")
            return
        output = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG image", "*.png")],
            initialfile="encoded_output.png",
        )
        if not output:
            return
        try:
            encode_text_into_image(image, output, message, password)
            self.status.set(f"Message encoded successfully: {Path(output).name}")
            messagebox.showinfo("Success", "Encrypted text was hidden inside the image successfully.")
        except SteganographyError as exc:
            messagebox.showerror("Encoding failed", str(exc))

    def decode_message(self) -> None:
        image = self.image_path.get().strip()
        password = self.password.get()
        if not image or not password:
            messagebox.showwarning("Missing data", "Please choose an encoded image and enter the password.")
            return
        try:
            message = decode_text_from_image(image, password)
            self.message_box.delete("1.0", "end")
            self.message_box.insert("1.0", message)
            self.status.set("Message decoded successfully.")
        except SteganographyError as exc:
            messagebox.showerror("Decoding failed", str(exc))


if __name__ == "__main__":
    app = EncryptionImageApp()
    app.mainloop()
