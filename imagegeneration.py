from huggingface_hub import hf_hub_download, InferenceClient
from PIL import Image
from datetime import datetime
import time
from config import HF_API_KEY

MODELS = [
    "ByteDance/SDXL-Lightning",
    "stabilityai/stable-diffusion-xl-base-1.0",
    "stabilityai/sdxl-turbo"
]

client = InferenceClient(api_key = HF_API_KEY)

def show_loading_animation():
    effects = [
        "✨ Conjuring pixels from dreams...",
        "🌙 Stirring moonbeams and stardust...",
        "🎨 Painting your vision with whimsy...",
        "🕊️ Letting the magic settle into place..."
    ]
    for effect in effects:
        print(effect, end="\r", flush=True)
        time.sleep(0.35)
    print(" " * len(effects[-1]), end="\r")
    print("Generating image... hang on tight!\n")

print(f"Primary Model: {MODELS[0]}")
print('Type "Q" to quit\n')

while True:
    prompt = input("Enter your prompt: ")
    if prompt.lower() == "q":
        break
    if not prompt:
        continue

    show_loading_animation()
    image = None
    

    for model in MODELS:
        try:
            image = client.text_to_image(model=model, prompt=prompt)
            break
        except Exception as e:
            print(f"Error with model {model}: {e}")
            continue
    
    if image:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"generated_image_{timestamp}.png"
        image.save(filename)
        print(f"Image saved as {filename}\n")
        image.show()
        print()
    else:
        print("Failed to generate image with all models.\nTry checking your prompt or the models' availability.\n")

print("Exiting the program. Goodbye!")