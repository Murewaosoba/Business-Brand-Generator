from diffusers import StableDiffusionXLPipeline
import torch

model_id = "stabilityai/stable-diffusion-xl-base-1.0"

pipe = StableDiffusionXLPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16,
    variant="fp16",
    use_safetensors=True
)

pipe = pipe.to("cuda")

print("Model loaded successfully!")

def generate_image(prompt):
  image = pipe(
    prompt=prompt,
    num_inference_steps=25,
    guidance_scale=7.5
).images[0]

  return image

def generate_logo(brand_name, industry, style, colours):
  prompt = f'''Create a profesional, clean, recognizable logo for {brand_name}, which is in the  {industry} industry. Use {style} design with {colours} as the primary colours.
  Make it simple, modern, centered, vector-style, and on a clean white background.'''

  return generate_image(prompt)

def generate_product(product, brand_name, style, colours, target_audience):
  prompt = f"Create a {style} product design for {brand_name} {product}, using {colours} colors, designed for {target_audience}."

  return generate_image(prompt)