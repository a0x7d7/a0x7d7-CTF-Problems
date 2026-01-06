from PIL import Image
import sys
import math

CHARSET = "abcdefghijklmnopqrstuvwxyz-"

def char_to_xyz(ch):
    #Return ternary digits (x, y, z) for character.
    ch = ch.lower()
    if ch not in CHARSET:
        raise ValueError(f"Unsupported character: {repr(ch)}")
    
    idx = CHARSET.index(ch)
    x = idx // 9
    y = (idx % 9) // 3
    z = idx % 3
    return x, y, z

def build_image(raw_text, output_path, side=None):
    text = raw_text.replace("\r", "").replace("\n", "")
    
    L = len(text)
    print(f"Encoding {L} characters")

    # image is always 3n x 3n, capacity = 3n^2 characters
    if side is None:
        n = math.ceil(math.sqrt(L / 3.0))
        if n < 1:
            n = 1
        side = 3 * n
    else:
        if side % 3 != 0:
            raise ValueError(f"Requested side {side} is not divisible by 3.")
        n = side // 3
        if L > 3 * n * n:
            raise ValueError(
                f"Text too long ({L} chars) for {side}x{side} image "
                f"(capacity {3*n*n} characters)."
            )

    n_chars_capacity = 3 * n * n
    padded = text.ljust(n_chars_capacity, "-")

    triples = [char_to_xyz(ch) for ch in padded]

    side_len = side  # 3n
    grid = [[0] * side_len for _ in range(side_len)]
    idx = 0

    for row_base in range(0, side_len, 3):
        x_row = grid[row_base]
        y_row = grid[row_base + 1]
        z_row = grid[row_base + 2]

        for col in range(side_len):
            x, y, z = triples[idx]
            x_row[col] = x
            y_row[col] = y
            z_row[col] = z
            idx += 1
            if idx >= n_chars_capacity:
                break

    color_map = {
        0: (255, 0, 0),
        1: (0, 255, 0),
        2: (0, 0, 255),
    }

    img = Image.new("RGB", (side_len, side_len))
    for y in range(side_len):
        for x in range(side_len):
            img.putpixel((x, y), color_map[grid[y][x]])

    img.save(output_path)
    print(
        f"Saved {output_path} ({side_len}x{side_len}) from "
        f"{L} characters (capacity {n_chars_capacity})"
    )

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Use: python t2i.py \"text here\" output.png")
        sys.exit(1)

    side = None
    try:
        maybe_side = int(sys.argv[-1])
        side = maybe_side
        output_path = sys.argv[-2]
        raw_text = " ".join(sys.argv[1:-2])
    except ValueError:
        output_path = sys.argv[-1]
        raw_text = " ".join(sys.argv[1:-1])

    build_image(raw_text, output_path, side=side)


