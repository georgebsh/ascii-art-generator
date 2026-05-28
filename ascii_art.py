from PIL import Image
import os

def image_to_ascii(image_path, output_width=100, ascii_set="default"):
    ascii_sets = {
        "default": "@%#*+=-:. ",
        "detailed": "@%#*+=-:. ",
        "simple": "@#*+=-:. ",
        "minimal": "@#-:. "
    }
    
    ascii_chars = ascii_sets.get(ascii_set, ascii_sets["default"])
    
    img = Image.open(image_path)
    
    aspect_ratio = img.height / img.width
    new_height = int(output_width * aspect_ratio * 0.55)
    img = img.resize((output_width, new_height))
    
    img = img.convert('L')
    
    pixels = img.getdata()
    ascii_str = ""
    for pixel in pixels:
        ascii_str += ascii_chars[min(pixel // (256 // len(ascii_chars)), len(ascii_chars) - 1)]
    ascii_str_len = len(ascii_str)
    ascii_img = ""
    for i in range(0, ascii_str_len, output_width):
        ascii_img += ascii_str[i:i+output_width] + "\n"
    
    return ascii_img

def save_as_image(ascii_text, output_file="ascii_output.png"):

    from PIL import ImageDraw, ImageFont
    
    lines = ascii_text.strip().split('\n')
    
    font_size = 8
    char_width = 5
    char_height = 10
    
    img_width = len(lines[0]) * char_width
    img_height = len(lines) * char_height
    
    img = Image.new('RGB', (img_width, img_height), color='white')
    draw = ImageDraw.Draw(img)
    
    y = 0
    for line in lines:
        draw.text((0, y), line, fill='black')
        y += char_height
    
    img.save(output_file)
    print(f"Saved as image: {output_file}")

if __name__ == "__main__":
    image_path = input("Enter image file name: ")
    
    if not os.path.exists(image_path):
        print("Image not found!")
    else:
        try:
            output_width = int(input("Enter output width (default 100): ") or 100)
        except ValueError:
            output_width = 100
        
        print("\nAvailable ASCII sets:")
        print("1. default - @%#*+=-:. ")
        print("2. simple - @#*+=-:. ")
        print("3. minimal - @#-:. ")
        ascii_choice = input("Choose ASCII set (1-3, default 1): ") or "1"
        
        ascii_sets_map = {"1": "default", "2": "simple", "3": "minimal"}
        ascii_set = ascii_sets_map.get(ascii_choice, "default")
        
        ascii_art = image_to_ascii(image_path, output_width, ascii_set)
        print("\n" + ascii_art)
        
        save_choice = input("Save to file? (y/n): ").lower()
        if save_choice == 'y':
            with open("output.txt", "w") as f:
                f.write(ascii_art)
            print("Saved to output.txt!")
            
            image_choice = input("Also save as image? (y/n): ").lower()
            if image_choice == 'y':
                save_as_image(ascii_art, "ascii_output.png")