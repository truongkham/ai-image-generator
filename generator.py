import torch
from diffusers import StableDiffusionPipeline
import os
import time

# Where to save generated images
OUTPUT_DIR = "static/generated"

# Global pipeline
pipe = None

def load_model():
    """Load Stable Diffusion model"""
    global pipe
    
    if pipe is not None:
        return True
    
    print("Loading Stable Diffusion model...")
    
    model_id = "runwayml/stable-diffusion-v1-5"
    
    pipe = StableDiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float32
    )
    
    # Use CPU (change to "cuda" if you have GPU)
    pipe = pipe.to("cpu")
    
    print("Model loaded successfully!")
    return True

def generate_image(prompt, negative_prompt="", num_steps=20, guidance_scale=7.5):
    """Generate image from text prompt"""
    global pipe
    
    if pipe is None:
        load_model()
    
    if not prompt.strip():
        return None, "Please enter a prompt"
    
    # Generate image
    print(f"Generating image for: {prompt}")
    
    result = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=num_steps,
        guidance_scale=guidance_scale,
        width=512,
        height=512
    )
    
    image = result.images[0]
    
    # Save image
    filename = f"image_{int(time.time())}.png"
    filepath = os.path.join(OUTPUT_DIR, filename)
    image.save(filepath)
    
    return filename, None