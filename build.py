"""يدمج الخطوط جوه الصفحة: python3 build.py  ->  index.html"""
import base64, pathlib
root = pathlib.Path(__file__).parent
def face(fam, file, weight, rng):
    b = base64.b64encode((root / "fonts" / file).read_bytes()).decode()
    return f"@font-face{{font-family:{fam};font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{rng}}}"
AR = "U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F"
LA = "U+0000-00FF,U+2000-200B,U+2010-206F"
css = "".join([
    face("Rakkas", "rakkas-arabic.woff2", 400, AR), face("Rakkas", "rakkas-latin.woff2", 400, LA),
    face("Alexandria", "alexandria-arabic.woff2", "100 900", AR), face("Alexandria", "alexandria-latin.woff2", "100 900", LA)])
src = (root / "src/index.src.html").read_text(encoding="utf-8")
(root / "index.html").write_text(src.replace("/*FONTS*/", css), encoding="utf-8")
