"""Bundle an HTML page that links assets/ and local img/ into a single self-contained HTML file."""

import base64
import mimetypes
import pathlib
import re
import sys


def inline_assets(src_path: pathlib.Path, out_path: pathlib.Path) -> None:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
    topic_dir = src_path.parent
    html = src_path.read_text(encoding="utf-8")

    for css_name in ("fonts.css", "styles.css"):
        asset = assets_dir / css_name
        if asset.exists():
            pattern = re.compile(rf'<link\s+rel="stylesheet"\s+href="(?:\.\./)*assets/{re.escape(css_name)}"\s*/?>')
            html = pattern.sub(lambda _: f"<style>\n{asset.read_text(encoding='utf-8')}</style>", html)

    js_asset = assets_dir / "app.js"
    if js_asset.exists():
        js_pattern = re.compile(r'<script\s+src="(?:\.\./)*assets/app\.js"\s*></script>')
        html = js_pattern.sub(lambda _: f"<script>\n{js_asset.read_text(encoding='utf-8')}</script>", html)

    def _replace_img(m: re.Match) -> str:
        rel = m.group(1)
        img_file = (topic_dir / rel).resolve()
        if not img_file.exists():
            return m.group(0)
        mime, _ = mimetypes.guess_type(str(img_file))
        mime = mime or "image/jpeg"
        b64 = base64.b64encode(img_file.read_bytes()).decode("ascii")
        return f'src="data:{mime};base64,{b64}"'

    html = re.sub(r'src="(img/[^"]+)"', _replace_img, html)
    out_path.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/build_standalone.py <input.html> [output.html]")
        sys.exit(1)
    src = pathlib.Path(sys.argv[1]).resolve()
    out = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else src.with_name("standalone.html")
    inline_assets(src, out)
    print(f"Written standalone file: {out} ({out.stat().st_size // 1024} KB)")
