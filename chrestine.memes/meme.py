
from PIL import Image, ImageDraw, ImageFont

# Open up image
img = Image.open("intrams.jpg").convert("RGBA")
draw = ImageDraw.Draw(img)

# Dynamically adjust font size based on image width
def get_scaled_font(img, text, font_path):
    img_fraction = 0.30
    fontsize = 1
    font = ImageFont.truetype(font_path, fontsize)
    while font.getbbox(text)[2] < img_fraction * img.size[0]:
        fontsize += 1
        font = ImageFont.truetype(font_path, fontsize)
    return font

# Load font
font = get_scaled_font(img, "Ma'am and Bato!!", "impact.ttf")

# Function to draw text with background banner
def draw_text_with_banner(draw, text, position, font, text_color="yellow", banner_color=(0, 0, 0, 128)):
    bbox = draw.textbbox(position, text, font=font)
    padding = 10
    banner_box = [bbox[0] - padding, bbox[1] - padding, bbox[2] + padding, bbox[3] + padding]
    draw.rectangle(banner_box, fill=banner_color)
    draw.text(position, text, font=font, fill=text_color)

# Add top text
top_text = "Ma'am ang Bato!!"
top_position = (50, 50)
draw_text_with_banner(draw, top_text, top_position, font)

# Add bottom text
bottom_text = "Pildi!!"
bottom_position = (100, img.height - 100)
draw_text_with_banner(draw, bottom_text, bottom_position, font, text_color="yellow")

# Save the meme
img.convert("RGB").save("meme_output_fixed.jpg")
print("✅ Meme fixed and saved as meme_output_fixed.jpg")