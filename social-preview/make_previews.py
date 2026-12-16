"""Writes one 1280x640 social preview SVG per repository into <repo>/social-preview/."""
import sys, os, html

out_dir = sys.argv[1]
os.makedirs(out_dir, exist_ok=True)
FONT = "Segoe UI, Helvetica Neue, Helvetica, Arial, sans-serif"
IMG = "../profile/images/"

REPOS = {
    "ambiback-firmware": dict(title="Firmware", sub="ESP32 firmware for ambient light",
        lines=["Camera, network, Philips Hue and LED strips", "Builds for 14 ESP32 boards"],
        chips=["ESP32", "Arduino", "Camera", "Hue", "WS2812B"], visual="tv"),
    "ambiback-ui": dict(title="Web UI", sub="Control page for AmbiBack devices",
        lines=["Colors, scenes, LEDs around the TV", "Phone and desktop, English and German"],
        chips=["React", "Vite", "Browser"], visual=("ui-light.png", 936, 661)),
    "ambiback-web-flasher": dict(title="Web Flasher", sub="Install the firmware in the browser",
        lines=["USB install, Wi-Fi setup, serial monitor", "No IDE needed, Chrome and Edge"],
        chips=["Web Serial", "ESP32", "Browser"], visual=("web-flasher.png", 936, 662)),
    "ambiback-manager": dict(title="Android App", sub="Set up and control AmbiBack",
        lines=["Find devices, light, scenes and camera", "Phone and tablet"],
        chips=["Android", "Kotlin"], visual=("phones.png", 1032, 608)),
    "ambiback-pc": dict(title="AmbiBack PC", sub="Screen colors from Windows",
        lines=["To AmbiBack, Philips Hue, WLED, Govee,", "LIFX, Nanoleaf and OpenRGB"],
        chips=["Windows", "C#", "DirectX"], visual=("pc.png", 936, 661)),
    "ambiback-flasher": dict(title="USB Flasher", sub="Build and flash the firmware",
        lines=["Setup, build, flash and Wi-Fi in one tool", "Serial monitor included"],
        chips=["Windows", "C#", "esptool"], visual=("usb-flasher.png", 936, 661)),
    "ambiback-hardware": dict(title="Hardware", sub="LED controller PCB for AmbiBack",
        lines=["KiCad and Gerber files", "License CC BY-NC-SA 4.0"],
        chips=["KiCad", "ESP32", "M5Stack"], visual=("pcb.png", 456, 551)),
}

DOTS = ["#660099", "#003399", "#0099cc", "#009900", "#ffcc00", "#ff9900", "#cc0000"]
GLOW = ["#ff8a3d", "#c2307a", "#3b2a8f", "#0e5b8c"]


def chips(items, x, y):
    out = []
    for c in items:
        w = int(len(c) * 10.2 + 36)
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="#1d2433" stroke="#2f384a"/>'
                   f'<text x="{x + w / 2}" y="{y + 24}" text-anchor="middle">{html.escape(c)}</text>')
        x += w + 10
    return f'<g font-family="{FONT}" font-size="18" fill="#c9d1d9">{"".join(out)}</g>'


def tv():
    # the TV of the profile banner, scaled up and placed on the right
    return f'''
  <g transform="translate(-236,62) scale(1.2)">
    <g filter="url(#glow)" opacity="0.95">
      <circle cx="830" cy="100" r="70" fill="#ff8a3d"/><circle cx="980" cy="84" r="74" fill="#ff7a2e"/>
      <circle cx="1130" cy="100" r="70" fill="#ff8a3d"/><circle cx="1206" cy="200" r="66" fill="#c2307a"/>
      <circle cx="1130" cy="330" r="70" fill="#0e5b8c"/><circle cx="980" cy="346" r="74" fill="#0a6a9e"/>
      <circle cx="830" cy="330" r="70" fill="#0e5b8c"/><circle cx="756" cy="200" r="66" fill="#c2307a"/>
    </g>
    <rect x="778" y="96" width="404" height="238" rx="14" fill="#05070c" stroke="#2b3242" stroke-width="2"/>
    <g clip-path="url(#screen)">
      <rect x="790" y="108" width="380" height="214" fill="url(#scene)"/>
      <circle cx="980" cy="236" r="44" fill="#ffd27a"/>
      <circle cx="980" cy="236" r="60" fill="#ffd27a" opacity="0.35" filter="url(#soft)"/>
      <rect x="790" y="250" width="380" height="72" fill="url(#sea)"/>
      <rect x="930" y="262" width="100" height="4" rx="2" fill="#ffd27a" opacity="0.55"/>
      <rect x="950" y="276" width="60" height="3" rx="1.5" fill="#ffd27a" opacity="0.35"/>
    </g>
    <rect x="950" y="334" width="60" height="18" fill="#0c1018"/>
    <rect x="900" y="350" width="160" height="8" rx="4" fill="#1c2230"/>
  </g>'''


def shot(name, w, h):
    # fit into the right area (x 660..1220, y 70..570), keep the aspect ratio
    box_w, box_h = 560, 480
    s = min(box_w / w, box_h / h)
    dw, dh = w * s, h * s
    x = 660 + (box_w - dw) / 2
    y = 70 + (500 - dh) / 2
    framed = name != "phones.png" and name != "pcb.png"
    glow = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
        for (cx, cy, r, c) in [
            (x + dw * 0.15, y + dh * 0.1, 120, GLOW[0]), (x + dw * 0.85, y + dh * 0.1, 120, GLOW[1]),
            (x + dw * 0.85, y + dh * 0.9, 120, GLOW[3]), (x + dw * 0.15, y + dh * 0.9, 120, GLOW[2])])
    out = f'<g filter="url(#glow)" opacity="0.75">{glow}</g>'
    if framed:
        out += (f'<clipPath id="shot"><rect x="{x}" y="{y}" width="{dw}" height="{dh}" rx="14"/></clipPath>'
                f'<rect x="{x - 2}" y="{y - 2}" width="{dw + 4}" height="{dh + 4}" rx="16" fill="#05070c" stroke="#2b3242" stroke-width="2"/>'
                f'<image href="{IMG}{name}" x="{x}" y="{y}" width="{dw}" height="{dh}" clip-path="url(#shot)" preserveAspectRatio="xMidYMid slice"/>')
    else:
        out += f'<image href="{IMG}{name}" x="{x}" y="{y}" width="{dw}" height="{dh}"/>'
    return out


for repo, d in REPOS.items():
    visual = tv() if d["visual"] == "tv" else shot(*d["visual"])
    dots = "".join(f'<circle cx="{82 + i * 20}" cy="118" r="6" fill="{c}"/>' for i, c in enumerate(DOTS))
    lines = "".join(
        f'<text x="72" y="{392 + i * 34}" fill="#9aa6b8" font-family="{FONT}" font-size="24">{html.escape(t)}</text>'
        for i, t in enumerate(d["lines"]))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640" role="img" aria-label="AmbiBack {html.escape(d["title"])}: {html.escape(d["sub"])}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0e17"/><stop offset="1" stop-color="#151b2b"/></linearGradient>
    <linearGradient id="scene" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a3d"/><stop offset="0.45" stop-color="#c2307a"/><stop offset="0.75" stop-color="#3b2a8f"/><stop offset="1" stop-color="#0e5b8c"/></linearGradient>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b3f66"/><stop offset="1" stop-color="#06243d"/></linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="44"/></filter>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
    <clipPath id="screen"><rect x="790" y="108" width="380" height="214" rx="6"/></clipPath>
  </defs>
  <rect width="1280" height="640" fill="url(#bg)"/>
  {visual}
  <text x="72" y="96" fill="#ffffff" font-family="{FONT}" font-size="40" font-weight="700" letter-spacing="-0.5">AmbiBack</text>
  {dots}
  <text x="72" y="270" fill="#ffffff" font-family="{FONT}" font-size="76" font-weight="700" letter-spacing="-1">{html.escape(d["title"])}</text>
  <text x="72" y="330" fill="#e6edf3" font-family="{FONT}" font-size="31" font-weight="600">{html.escape(d["sub"])}</text>
  {lines}
  {chips(d["chips"], 72, 500)}
  <text x="72" y="590" fill="#6b778a" font-family="{FONT}" font-size="20">github.com/ambiback/{repo}</text>
</svg>
'''
    with open(os.path.join(out_dir, f"{repo}.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote", repo)
