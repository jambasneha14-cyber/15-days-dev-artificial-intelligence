"""Render workspace controls, result summaries and contextual guidance."""

import streamlit as st
from pathlib import Path
from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def start():
    st.set_page_config(
        page_title="AnomalyWatch",
        page_icon=Image.open(ASSETS / "icons/favicon.png"),
        layout="wide",
    )
    st.html("<style>" + (ASSETS / "style.css").read_text() + "</style>")
    st.sidebar.image(str(ASSETS / "logo.svg"), width=48)
    st.sidebar.title("AnomalyWatch")
    pages = [
        "Overview",
        "Sensor Explorer",
        "Anomaly Detection",
        "Machine Inspection",
        "Model Evaluation",
        "About",
    ]
    page = st.sidebar.radio("Workspace", pages, key="workspace")
    st.sidebar.divider()
    st.sidebar.caption("JIT ACM  /  AI   •   2026")
    st.html('<div class="kicker">SENSOR REVIEW &nbsp; / &nbsp; AnomalyWatch</div>')
    st.title(page if page != pages[0] else "AnomalyWatch")
    if page == pages[0]:
        st.write("Understand unusual machine behavior through data.")
    if page == "About":
        st.image(str(ASSETS / "images/banner.jpg"))
        st.write(
            "AI4I is a synthetic dataset. The detector identifies unusual combinations of readings. A machine can fail within the usual range."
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
