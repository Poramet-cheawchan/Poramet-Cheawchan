from PIL import Image

ASCII_CHARS = "@%#*+=-:. "  # จากเข้มไปสว่าง (ปรับสลับได้ตามรูป)


def image_to_ascii(image_path: str, width: int = 44, aspect_ratio: float = 0.52) -> list[str]:
    img = Image.open(image_path).convert("L")
    orig_w, orig_h = img.size
    height = max(1, int((orig_h / orig_w) * width * aspect_ratio))
    img = img.resize((width, height))

    pixels = list(img.getdata())
    num_chars = len(ASCII_CHARS)
    lines = []

    for row in range(height):
        start = row * width
        row_pixels = pixels[start : start + width]
        line = "".join(
            ASCII_CHARS[min(num_chars - 1, int(p / 256 * num_chars))]
            for p in row_pixels
        )
        lines.append(line)
    return lines


def build_readme(ascii_lines: list[str], info_rows: list[tuple[str, str]], gap: int = 3) -> str:
    art_width = max(len(line) for line in ascii_lines) if ascii_lines else 0
    total_rows = max(len(ascii_lines), len(info_rows))
    combined = []

    for i in range(total_rows):
        left = ascii_lines[i].ljust(art_width) if i < len(ascii_lines) else " " * art_width
        if i < len(info_rows):
            label, value = info_rows[i]
            if value == "":
                right = label
            else:
                dots = "." * max(2, 26 - len(label))
                right = f"{label} {dots} {value}"
        else:
            right = ""
        combined.append(f"{left}{' ' * gap}{right}".rstrip())

    return "```text\n" + "\n".join(combined) + "\n```\n"


if __name__ == "__main__":
    IMAGE_PATH = "avatar.jpg"  # เปลี่ยนเป็นไฟล์รูปของคุณ

    info_rows = [
        ("poramet@dev", "----------------------------------------"),
        ("OS", "Windows 11, WSL Ubuntu, AlmaLinux"),
        ("Track", "Computer Engineering (Data Science)"),
        ("University", "Mahanakorn University of Technology"),
        ("IDE", "VS Code, Oracle SQL Developer, Godot"),
        ("", ""),
        ("Languages.Code", "Python, JS/TS, PHP, Go, Dart, SQL"),
        ("Languages.Web", "HTML, CSS, React, Vue, REST/JWT"),
        ("Focus", "Backend, Data Science, AI, Systems"),
        ("", ""),
        ("- Contact", "----------------------------------------"),
        ("Email", "porametcheawchan@gmail.com"),
        ("GitHub", "Poramet-cheawchan"),
        ("", ""),
        ("- Setup", "----------------------------------------"),
        ("Laptop", "ASUS ROG Strix (i5 / GTX 1650 / 16GB)"),
        ("Phone", "iPhone 13"),
    ]

    ascii_lines = image_to_ascii(IMAGE_PATH, width=44, aspect_ratio=0.52)
    readme_content = build_readme(ascii_lines, info_rows, gap=3)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("สร้าง README.md เรียบร้อยแล้ว!")
