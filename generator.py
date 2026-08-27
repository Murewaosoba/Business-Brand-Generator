from diffusers import StableDiffusionXLPipeline
import torch


model_id = "stabilityai/stable-diffusion-xl-base-1.0"

pipe = None


def load_model():

    global pipe

    if pipe is not None:
        return

    device = "cuda" if torch.cuda.is_available() else "cpu"

    if device == "cuda":
        dtype = torch.float16
        variant = "fp16"
    else:
        dtype = torch.float32
        variant = None

    pipe = StableDiffusionXLPipeline.from_pretrained(
        model_id,
        torch_dtype=dtype,
        variant=variant,
        use_safetensors=True
    )

    pipe = pipe.to(device)

    print(f"Model loaded successfully on {device}!")


def generate_image(prompt):

    load_model()

    image = pipe(
        prompt=prompt,
        num_inference_steps=25,
        guidance_scale=7.5
    ).images[0]

    return image


def generate_logo(brand_name, industry, style, colours):

    prompt = f'''Create a professional, clean, recognizable logo for {brand_name},
which is in the {industry} industry. Use {style} design with {colours}
as the primary colours.

Make it simple, modern, centered, vector-style, and on a clean white background.'''

    return generate_image(prompt)


def generate_product(product, brand_name, style, colours, target_audience):

    prompt = f'''Create a {style} product design for {brand_name} {product},
using {colours} colours, designed for {target_audience}.'''

    return generate_image(prompt)