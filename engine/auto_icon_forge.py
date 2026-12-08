from pathlib import Path
from PIL import Image, ImageDraw


def _hex_to_rgb(hex_color: str):
    h = hex_color.lstrip("#")
    if len(h) != 6:
        return (0, 229, 255)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def forge_app_icon(app_name: str, primary_hex: str = "#00E5FF"):
    """Har naye app ke liye HD Gradient + Adaptive Launcher Icon banata hai"""
    res_dir = Path("app/src/main/res")
    r, g, b = _hex_to_rgb(primary_hex)

    sizes = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }

    for folder, sz in sizes.items():
        out_dir = res_dir / folder
        out_dir.mkdir(parents=True, exist_ok=True)

        img = Image.new("RGBA", (sz, sz), (11, 15, 25, 255))
        draw = ImageDraw.Draw(img)

        # Smooth Gradient Background
        for y in range(sz):
            ratio = y / max(1, sz - 1)
            cr = int(12 + (r - 12) * ratio * 0.85)
            cg = int(16 + (g - 16) * ratio * 0.85)
            cb = int(28 + (b - 28) * ratio * 0.85)
            draw.line([(0, y), (sz, y)], fill=(cr, cg, cb, 255))

        # Outer Neon Ring & Inner Emblem
        pad = int(sz * 0.14)
        draw.ellipse([pad, pad, sz - pad, sz - pad], outline=(r, g, b, 255), width=max(2, sz // 24))

        inner = int(sz * 0.30)
        draw.rounded_rectangle(
            [inner, inner, sz - inner, sz - inner],
            radius=max(4, sz // 8),
            fill=(255, 255, 255, 235),
        )

        # Center Accent Diamond
        mid = sz // 2
        d = int(sz * 0.12)
        draw.polygon([(mid, mid - d), (mid + d, mid), (mid, mid + d), (mid - d, mid)], fill=(r, g, b, 255))

        img.save(out_dir / "ic_launcher.png", "PNG")
        img.save(out_dir / "ic_launcher_round.png", "PNG")

    print(f"[IconForge] Forged HD Adaptive Icons for '{app_name}' ({primary_hex})!")


if __name__ == "__main__":
    forge_app_icon("Omni AI Studio", "#00E5FF")
