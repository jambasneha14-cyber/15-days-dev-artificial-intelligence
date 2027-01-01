"""Render workspace controls, result summaries and contextual guidance."""

import streamlit as st
from pathlib import Path
from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def start():
    st.set_page_config(
        page_title="IssueMind",
        page_icon=Image.open(ASSETS / "icons/favicon.png"),
        layout="wide",
    )
    st.html("<style>" + (ASSETS / "style.css").read_text() + "</style>")
    st.sidebar.image(str(ASSETS / "logo.svg"), width=48)
    st.sidebar.title("IssueMind")
    pages = ["Overview", "Analyze Issue", "Issue Explorer", "Model Evaluation", "About"]
    page = st.sidebar.radio("Workspace", pages, key="workspace")
    st.sidebar.divider()
    st.sidebar.caption("JIT ACM  /  AI   •   2026")
    st.html('<div class="kicker">ISSUE INDEX &nbsp; / &nbsp; IssueMind</div>')
    st.title(page if page != pages[0] else "IssueMind")
    if page == pages[0]:
        st.write("Discover similar issues before they become duplicates.")
    if page == "About":
        st.image(str(ASSETS / "images/banner.jpg"))
        st.write(
            "Compare title and body text with TF-IDF or MiniLM. Synthetic reports share templates. Review every match manually and avoid private issue text."
        )
        st.caption("15 Days Dev Challenge 2026 · JIT ACM Student Chapter")
        st.stop()
    return pages.index(page)


def metrics(data):
    for col, (label, value) in zip(st.columns(len(data)), data.items()):
        col.metric(
            label,
            f"{value:.3f}" if isinstance(value, float) else str(value),
            border=True,
        )


def art(empty=False):
    st.image(
        str(ASSETS / ("images/empty.jpg" if empty else "images/hero.jpg")),
        width=220 if empty else "stretch",
    )
