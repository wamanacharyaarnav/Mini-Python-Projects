import cv2
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk


def select_image():
    global image_path, original_image, sketch_image
    image_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
    )
    if not image_path:
        return

    original_image = cv2.imread(image_path)
    display_image(original_image, "Original Image")

    # Create pencil sketch
    sketch_image = pencil_sketch(original_image)
    display_image(sketch_image, "Pencil Sketch")


def pencil_sketch(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inverted = 255 - gray
    blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
    inverted_blurred = 255 - blurred
    sketch = cv2.divide(gray, inverted_blurred, scale=256.0)
    return sketch


def display_image(img, title):
    # Convert cv2 image to PIL Image for Tkinter
    if len(img.shape) == 2:  # grayscale
        img_rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
    else:
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb)
    img_pil = img_pil.resize((400, 400))
    img_tk = ImageTk.PhotoImage(img_pil)

    if title == "Original Image":
        original_label.config(image=img_tk)
        original_label.image = img_tk
    elif title == "Pencil Sketch":
        sketch_label.config(image=img_tk)
        sketch_label.image = img_tk


def save_sketch():
    if sketch_image is None:
        messagebox.showwarning("No Sketch", "Please generate a sketch first.")
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg")],
    )
    if save_path:
        cv2.imwrite(save_path, sketch_image)
        messagebox.showinfo("Saved", f"Pencil sketch saved to {save_path}")


# --- Tkinter GUI ---
image_path = None
original_image = None
sketch_image = None

root = tk.Tk()
root.title("Pencil Sketch App")
root.geometry("850x500")
root.configure(bg="#f2f2f2")

# Buttons
btn_frame = tk.Frame(root, bg="#f2f2f2")
btn_frame.pack(pady=10)

select_btn = tk.Button(
    btn_frame,
    text="Select Image",
    command=select_image,
    font=("Helvetica", 14),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
)
select_btn.grid(row=0, column=0, padx=10)

save_btn = tk.Button(
    btn_frame,
    text="Download Sketch",
    command=save_sketch,
    font=("Helvetica", 14),
    bg="#2196F3",
    fg="white",
    padx=10,
    pady=5,
)
save_btn.grid(row=0, column=1, padx=10)

# Image display
display_frame = tk.Frame(root, bg="#f2f2f2")
display_frame.pack(pady=10)

original_label = tk.Label(display_frame, text="Original Image", bg="#f2f2f2")
original_label.grid(row=0, column=0, padx=10)

sketch_label = tk.Label(display_frame, text="Pencil Sketch", bg="#f2f2f2")
sketch_label.grid(row=0, column=1, padx=10)

root.mainloop()
