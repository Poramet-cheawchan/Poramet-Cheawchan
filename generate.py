import json, os, urllib.request
from html import escape
from PIL import Image, ImageOps

USER = os.environ.get("GITHUB_REPOSITORY_OWNER", "your-username")

# ===== แก้ข้อมูลของคุณตรงนี้ (ค่าว่าง "" = หัวข้อ) =====
INFO = [
    ("OS", "Windows 11, Android"),
    ("IDE", "VS Code"),
    ("Languages.Programming", "Python, Java ,sql"),
    ("Languages.computer", "HTML, css "),
    ("Languages.Real", "Thai, English"),
    ("Hobbies", "Game Modding"),
    ("- Contact", "----------------------"),
    ("Email", "porametcheawchan@gmail.com"),
    ("Discord", "nasdaq02_00295"),
    ("Discord", "nasdaq02_00295"),
]

def stats():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:  # รันในเครื่องโดยไม่มี token
        return [("Repos", "-"), ("Stars", "-"), ("Followers", "-"), ("Commits (1y)", "-")]
    query = """query($u:String!){user(login:$u){followers{totalCount}
      repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC){totalCount nodes{stargazerCount}}
      contributionsCollection{totalCommitContributions}}}"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": {"u": USER}}).encode(),
        {"Authorization": f"bearer {token}"})
    u = json.load(urllib.request.urlopen(req))["data"]["user"]
    repos = u["repositories"]
    return [("Repos", repos["totalCount"]),
            ("Stars", sum(r["stargazerCount"] for r in repos["nodes"])),
            ("Followers", u["followers"]["totalCount"]),
            ("Commits (1y)", u["contributionsCollection"]["totalCommitContributions"])]

def ascii_art(dark, cols=40, rows=25):
    img = ImageOps.exif_transpose(Image.open("photo.jpeg")).convert("L")
    img = ImageOps.autocontrast(ImageOps.fit(img, (384, 500))).resize((cols, rows))
    chars = " .:-=+*#%@"
    if not dark:
        chars = chars[::-1]
    return ["".join(chars[img.getpixel((x, y)) * 9 // 255] for x in range(cols)) for y in range(rows)]

def svg(filename, dark, data):
    bg, fg, key = ("#161b22", "#c9d1d9", "#ffa657") if dark else ("#f6f8fa", "#24292f", "#953800")
    lines = [(f"{USER}@github", "")] + INFO + [("- GitHub Stats", "")] + data
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{max(25, len(lines))*20+40}" '
           f'font-family="Consolas, monospace" font-size="16px">',
           f'<rect width="100%" height="100%" rx="15" fill="{bg}"/>']
    def text(x, i, body):
        out.append(f'<text x="{x}" y="{35+i*20}" fill="{fg}" xml:space="preserve">{body}</text>')
    for i, row in enumerate(ascii_art(dark)):
        text(15, i, escape(row))
    for i, (k, v) in enumerate(lines):
        v = str(v)
        if v:
            dots = "." * max(2, 52 - len(k) - len(v))
            text(420, i, f'. <tspan fill="{key}">{escape(k)}</tspan>: {dots} {escape(v)}')
        else:
            text(420, i, f'{escape(k)} ' + "—" * max(3, 50 - len(k)))
    out.append("</svg>")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

data = stats()
svg("dark_mode.svg", True, data)
svg("light_mode.svg", False, data)
