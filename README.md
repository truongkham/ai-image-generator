# AI Image Generator

A web app that generates images from text prompts using Stable Diffusion.

## Features
- Text-to-image generation using Stable Diffusion v1.5
- Adjustable steps and guidance scale
- Negative prompt support
- Download generated images
- Image history gallery
- Sample prompt suggestions

## How It Works
1. Enter a text prompt describing the image
2. Optionally add negative prompt
3. Adjust quality settings
4. Click Generate - AI creates unique image

## Setup
pip install -r requirements.txt
python3 app.py

Open: http://localhost:5000

## Tech Stack
- Backend: Flask
- AI Model: Stable Diffusion v1.5 (RunwayML)
- Library: Hugging Face Diffusers
- Frontend: HTML, CSS, Vanilla JS

## Notes
- First run downloads ~4GB model
- CPU generation: 2-5 minutes per image
- GPU generation: 5-10 seconds