import hashlib
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def _hex_to_rgb(hex_color: str):
    h = hex_color.lstrip("#")
    if len(h) != 6:
        return (0, 229, 255)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def forge_app_icon(app_name: str, primary_hex: str = "#00E5FF"):
    seed = int(hashlib.sha256(app_name.encode("utf-8")).hexdigest(), 16)
    r, g, b = _hex_to_rgb(primary_hex)
    r2 = (r + (seed % 90) + 40) % 256
    g2 = (g + ((seed >> 8) % 90) + 40) % 256
    b2 = (b + ((seed >> 16) % 90) + 60) % 256

    size = 512
    img = Image.new("RGBA", (size, size), (11, 15, 25, 255))
    draw = ImageDraw.Draw(img)

    # Dynamic multi-stop radial glow background
    for i in range(size // 2, 0, -4):
        ratio = 1.0 - (i / (size / 2))
        cr = int(11 + (r * 0.45 + r2 * 0.25) * ratio)
        cg = int(15 + (g * 0.45 + g2 * 0.25) * ratio)
        cb = int(25 + (b * 0.45 + b2 * 0.25) * ratio)
        draw.ellipse([256 - i, 256 - i, 256 + i, 256 + i], fill=(cr, cg, cb, 255))

    # 3D Glassmorphic Rounded Frame
    draw.rounded_rectangle([36, 36, 476, 476], radius=110, outline=(r, g, b, 230), width=8)
    draw.rounded_rectangle([54, 54, 458, 458], radius=96, fill=(255, 255, 255, 22))

    # Prompt-seeded unique 3D geometric core (Hexagon / Cube / Prism)
    sides = 6 if any(k in app_name.lower() for k in ["3d", "voxel", "game", "craft", "frontier"]) else (
        4 if any(k in app_name.lower() for k in ["lens", "scan", "search", "ai"]) else 8
    )
    cx, cy = 256, 240
    for layer, radius, alpha in [(0, 145, 70), (1, 110, 140), (2, 75, 230)]:
        pts = []
        rot = ((seed >> (layer * 4)) % 60) * math.pi / 180.0
        for s in range(sides):
            ang = rot + (2 * math.pi * s / sides)
            pts.append((cx + radius * math.cos(ang), cy + radius * math.sin(ang)))
        draw.polygon(pts, fill=(r if layer % 2 == 0 else r2, g, b2 if layer % 2 == 0 else b, alpha), outline=(255, 255, 255, 200))

    # Monogram initials at center
    initials = "".join([w[0].upper() for w in app_name.split()[:2] if w]) or "Q"
    font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), initials, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((cx - tw / 2, cy - th / 2), initials, fill=(255, 255, 255, 255), font=font)

    # Export 512x512 Store Icon & Android mipmap launcher icons
    out_dir = Path(".factory_state")
    out_dir.mkdir(parents=True, exist_ok=True)
    img.save(out_dir / "icon_512.png", "PNG")

    res_dir = Path("app/src/main/res")
    mipmaps = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }
    for folder, px in mipmaps.items():
        mdir = res_dir / folder
        mdir.mkdir(parents=True, exist_ok=True)
        resized = img.resize((px, px), Image.Resampling.LANCZOS)
        resized.save(mdir / "ic_launcher.png", "PNG")
        resized.save(mdir / "ic_launcher_round.png", "PNG")

    print(f"[IconForge] Generated unique 3D icon for '{app_name}' ({primary_hex})")
