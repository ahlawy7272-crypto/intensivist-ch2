"""Bundle an HTML page that links assets/ (or ../../assets/) into a single self-contained HTML file."""

import pathlib
import re
import sys


def inline_assets(src_path: pathlib.Path, out_path: pathlib.Path) -> None:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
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

    out_path.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/build_standalone.py <input.html> [output.html]")
        sys.exit(1)
    src = pathlib.Path(sys.argv[1]).resolve()
    out = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else src.with_name("standalone.html")
    inline_assets(src, out)
    print(f"Written standalone file: {out} ({out.stat().st_size // 1024} KB)")
