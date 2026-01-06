from PIL import Image
import sys
import os

CHARSET = "abcdefghijklmnopqrstuvwxyz-"

def pixel_to_trit(pixel):
    r, g, b = pixel[:3]
    channels = [r, g, b]
    max_val = max(channels)
    idx = channels.index(max_val)  # 0 for R, 1 for G, 2 for B

    if channels.count(max_val) > 1:
        raise ValueError(f"Ambiguous pixel: {pixel}")

    return idx

def decode_image(path):
    img = Image.open(path).convert("RGB")
    width, height = img.size

    if width != height:
        raise ValueError(f"Image must be square (3n x 3n), but is {width}x{height}")
    if width % 3 != 0:
        raise ValueError(f"Image side must be divisible by 3, but is {width}")

    n = width

    grid = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            pixel = img.getpixel((x, y))
            grid[y][x] = pixel_to_trit(pixel)

    message_chars = []

    for row_base in range(0, n, 3):
        x_row = grid[row_base]
        y_row = grid[row_base + 1]
        z_row = grid[row_base + 2]

        for col in range(n):
            x = x_row[col]
            y = y_row[col]
            z = z_row[col]

            idx = 9 * x + 3 * y + z

            if not (0 <= idx < len(CHARSET)):
                raise ValueError(f"Invalid ternary triple ({x}{y}{z}) -> index {idx}")

            message_chars.append(CHARSET[idx])

    return "".join(message_chars)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Use: python i2t.py <image_path>")
        sys.exit(1)

    image_path = sys.argv[1]

    try:
        message = decode_image(image_path)

        with open("flag.txt", "w", encoding="utf-8") as f:
            f.write(message)

        os.remove(image_path)

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
