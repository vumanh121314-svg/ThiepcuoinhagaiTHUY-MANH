
from pathlib import Path
import base64
import mimetypes
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Thiệp Hằng Thuận Quảng Dũng & Nguyên Thùy",
    page_icon="💍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
html = (ROOT / "index.html").read_text(encoding="utf-8")


def data_uri(filename: str, fallback: str | None = None) -> str:
    path = ROOT / filename

    if not path.is_file() and fallback:
        path = ROOT / fallback

    if not path.is_file():
        return ""

    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    payload = base64.b64encode(path.read_bytes()).decode("ascii")

    return f"data:{mime};base64,{payload}"


# Album ảnh cưới: bỏ ảnh 2, thêm ảnh 4, 5, 6
html = html.replace(
    "__WEDDING_PHOTO_1__",
    data_uri("manh-thuy-01.webp", "hinh1.jpg")
)

html = html.replace(
    "__WEDDING_PHOTO_3__",
    data_uri("hinh3.jpg")
)

html = html.replace(
    "__WEDDING_PHOTO_4__",
    data_uri("hinh4.jpg")
)

html = html.replace(
    "__WEDDING_PHOTO_5__",
    data_uri("hinh5.jpg")
)

html = html.replace(
    "__WEDDING_PHOTO_6__",
    data_uri("hinh6.jpg")
)
html = html.replace(
    "__WEDDING_PHOTO_7__",
    data_uri("hinh7.jpg")
)

# Nhạc nền
html = html.replace(
    "__WEDDING_MUSIC_DATA_URI__",
    data_uri("beautiful-in-white.mp3")
)

# Hiển thị thiệp
components.html(html, height=760, scrolling=True)
