from flask import Flask, render_template, request, jsonify
from generator import generate_image, load_model
import os
import threading

app = Flask(__name__)

# Track generation status
generation_status = {
    'is_generating': False,
    'current_prompt': '',
    'model_loaded': False
}

# Load model in background on startup
def load_model_background():
    generation_status['model_loaded'] = load_model()

thread = threading.Thread(target=load_model_background)
thread.daemon = True
thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    global generation_status

    if generation_status['is_generating']:
        return jsonify({'error': 'Already generating an image. Please wait.'}), 400

    data = request.get_json()
    prompt = data.get('prompt', '').strip()
    negative_prompt = data.get('negative_prompt', '').strip()
    num_steps = int(data.get('num_steps', 20))
    guidance_scale = float(data.get('guidance_scale', 7.5))

    if not prompt:
        return jsonify({'error': 'Please enter a prompt'}), 400

    generation_status['is_generating'] = True
    generation_status['current_prompt'] = prompt

    try:
        filename, error = generate_image(
            prompt=prompt,
            negative_prompt=negative_prompt,
            num_steps=num_steps,
            guidance_scale=guidance_scale
        )

        if error:
            return jsonify({'error': error}), 400

        return jsonify({
            'success': True,
            'filename': filename,
            'image_url': f'/static/generated/{filename}',
            'prompt': prompt
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

    finally:
        generation_status['is_generating'] = False

@app.route('/status')
def status():
    return jsonify(generation_status)

if __name__ == '__main__':
    app.run(debug=False)