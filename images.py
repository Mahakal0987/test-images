from PIL import Image, ImageDraw, ImageFont

def save_image(image, filename):
    """Save a PIL Image to a file and print confirmation"""
    image.save(filename)
    print(f"Image saved as {filename}")

def create_text_image(text, width=1200, height=800, background_color="white", text_color="black", font_size=300):
    """Create an image with text centered on it"""
    image = Image.new("RGB", (width, height), background_color)
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("arialbd.ttf", font_size)  # Bold Arial
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (width - text_width) / 2
    y = (height - text_height) / 2

    draw.text((x, y), text, fill=text_color, font=font)
    return image

if __name__ == "__main__":
    for i in range(5, 10):
        number = input("Enter number:")
        image = create_text_image(number)
        filename = f"{number}.png"
        save_image(image, filename)