import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image


class PNGtoJPGConverter(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PNG to JPG Converter")
        self.geometry("450x300")
        self.configure(bg="#f2f2f2")
        self.resizable(False, False)

        self.im1 = None

        # Title Label
        label_title = tk.Label(
            self,
            text="PNG → JPG Converter",
            font=("Helvetica", 20, "bold"),
            bg="#f2f2f2",
            fg="#333",
        )
        label_title.pack(pady=20)

        # Select Button
        self.select_button = ttk.Button(
            self,
            text="Select PNG File",
            command=self.get_png,
        )
        self.select_button.pack(pady=10, ipadx=10, ipady=5)

        # Convert Button
        self.convert_button = ttk.Button(
            self,
            text="Convert to JPG",
            command=self.convert_to_jpg,
            state="disabled",
        )
        self.convert_button.pack(pady=10, ipadx=10, ipady=5)

        # Status Label
        self.status_label = tk.Label(
            self,
            text="No file selected.",
            font=("Helvetica", 12),
            bg="#f2f2f2",
            fg="#555",
        )
        self.status_label.pack(pady=10)

    def get_png(self):
        file_path = filedialog.askopenfilename(
            title="Select PNG Image",
            filetypes=[("PNG Files", "*.png")],
        )
        if file_path:
            try:
                self.im1 = Image.open(file_path)
                self.status_label.config(text=f"Loaded: {file_path.split('/')[-1]}")
                self.convert_button.config(state="normal")
            except Exception as e:
                messagebox.showerror("Error", f"Could not open image:\n{e}")

    def convert_to_jpg(self):
        if not self.im1:
            messagebox.showwarning("Warning", "Please select a PNG file first.")
            return

        export_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPEG files", "*.jpg")],
        )
        if export_path:
            try:
                rgb_image = self.im1.convert("RGB")
                rgb_image.save(export_path)
                messagebox.showinfo(
                    "Success", f"Image successfully saved as:\n{export_path}"
                )
                self.status_label.config(text="Conversion complete!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image:\n{e}")


if __name__ == "__main__":
    app = PNGtoJPGConverter()
    app.mainloop()
