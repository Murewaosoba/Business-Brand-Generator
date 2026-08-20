from generator import generate_logo, generate_product
from utils import save_image

brand_name = input("Enter your Brand Name here:")
industry = input("Enter your Industry here:")
style = input("Enter your Style here:")
colours = input("Enter your Colors here:")

logo = generate_logo(
    brand_name,
    industry,
    style,
    colours
)

logo.show()

save_image(logo, f"{brand_name}_logo.png")

product = input("Enter your Product here:")
target_audience = input("Enter your Target Audience here:")

product_image = generate_product(
    product,
    brand_name,
    style,
    colours,
    target_audience
)

product_image.show()

save_image(product_image, f"{brand_name}_{product}.png")