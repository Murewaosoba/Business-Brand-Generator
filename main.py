import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

from generator import generate_logo, generate_product
from utils import save_image


root = tk.Tk()
root.title("Business Brand Generator")
root.geometry("500x700")

title_label = tk.Label(
    root,
    text="Business Brand Generator",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=20)


brand_label = tk.Label(root, text="Brand Name:")
brand_label.pack()

brand_entry = tk.Entry(root, width=35)
brand_entry.pack(pady=5)


industry_label = tk.Label(root, text="Industry:")
industry_label.pack()

industry_entry = tk.Entry(root, width=35)
industry_entry.pack(pady=5)


style_label = tk.Label(root, text="Style:")
style_label.pack()

style_entry = tk.Entry(root, width=35)
style_entry.pack(pady=5)


colour_label = tk.Label(root, text="Colour:")
colour_label.pack()

colour_entry = tk.Entry(root, width=35)
colour_entry.pack(pady=5)


product_label = tk.Label(root, text="Product:")
product_label.pack()

product_entry = tk.Entry(root, width=35)
product_entry.pack(pady=5)


target_label = tk.Label(root, text="Target Audience:")
target_label.pack()

target_entry = tk.Entry(root, width=35)
target_entry.pack(pady=5)


choice_label = tk.Label(
    root,
    text="What would you like to generate?"
)
choice_label.pack()

choice = ttk.Combobox(
    root,
    values=["Logo", "Product", "Both"]
)
choice.pack()

choice.set("Logo")

image_label = tk.Label(root)
image_label.pack(pady=20)

status_label = tk.Label(root, text="")
status_label.pack(pady=10)

def generate():

    brand_name = brand_entry.get()
    industry = industry_entry.get()
    style = style_entry.get()
    colours = colour_entry.get()
    selected_choice = choice.get()

    if brand_name == "":
        status_label.config(text="Please enter a brand name.")
        return

    if industry == "":
        status_label.config(text="Please enter an industry.")
        return

    if style == "":
        status_label.config(text="Please enter a style.")
        return

    if colours == "":
        status_label.config(text="Please enter a colour.")
        return

    if selected_choice == "Product" or selected_choice == "Both":

        product = product_entry.get()
        target_audience = target_entry.get()

        if product == "":
            status_label.config(text="Please enter a product.")
            return

        if target_audience == "":
            status_label.config(text="Please enter target audience.")
            return

    if selected_choice == "Logo":

        status_label.config(text="Generating logo...")
        root.update()

        logo = generate_logo(
            brand_name,
            industry,
            style,
            colours
        )

        filename = f"{brand_name.replace(' ', '_')}_logo.png"
        save_image(logo, filename)

        display_image = logo.copy()
        display_image.thumbnail((300, 300))

        photo = ImageTk.PhotoImage(display_image)

        image_label.config(image=photo)
        image_label.image = photo

        status_label.config(text=f"Logo saved as {filename}")

    elif selected_choice == "Product":

        status_label.config(text="Generating product...")
        root.update()

        product_image = generate_product(
            product,
            brand_name,
            style,
            colours,
            target_audience
        )

        filename = f"{brand_name.replace(' ', '_')}_{product.replace(' ', '_')}.png"
        save_image(product_image, filename)

        display_image = product_image.copy()
        display_image.thumbnail((300, 300))

        photo = ImageTk.PhotoImage(display_image)

        image_label.config(image=photo)
        image_label.image = photo

        status_label.config(text=f"Product saved as {filename}")

    elif selected_choice == "Both":

        status_label.config(text="Generating logo...")
        root.update()

        logo = generate_logo(
            brand_name,
            industry,
            style,
            colours
        )

        logo_filename = f"{brand_name.replace(' ', '_')}_logo.png"
        save_image(logo, logo_filename)

        status_label.config(text="Generating product...")
        root.update()

        product_image = generate_product(
            product,
            brand_name,
            style,
            colours,
            target_audience
        )

        product_filename = f"{brand_name.replace(' ', '_')}_{product.replace(' ', '_')}.png"
        save_image(product_image, product_filename)

        display_image = product_image.copy()
        display_image.thumbnail((300, 300))

        photo = ImageTk.PhotoImage(display_image)

        image_label.config(image=photo)
        image_label.image = photo

        status_label.config(text="Logo and product saved successfully!")

def update_fields(event):

    if choice.get() == "Logo":
        product_label.pack_forget()
        product_entry.pack_forget()
        target_label.pack_forget()
        target_entry.pack_forget()

    else:
        product_label.pack()
        product_entry.pack()
        target_label.pack()
        target_entry.pack()

choice.bind("<<ComboboxSelected>>", update_fields)

update_fields(None)

generate_button = tk.Button(
    root,
    text="Generate",
    command=generate,
    font=("Arial", 12, "bold"),
    padx=20,
    pady=8
)

generate_button.pack(pady=15)


root.mainloop()

