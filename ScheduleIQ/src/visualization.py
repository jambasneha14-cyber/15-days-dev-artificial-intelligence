"""Render workspace controls, result summaries and contextual guidance."""

import streamlit as st
from pathlib import Path
from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def start():
    st.set_page_config(
        page_title="ScheduleIQ",
        page_icon=Image.open(ASSETS / "icons/favicon.png"),
        layout="wide",
    )
    st.html("<style>" + (ASSETS / "style.css").read_text() + "</style>")
    st.sidebar.image(str(ASSETS / "logo.svg"), width=48)
    st.sidebar.title("ScheduleIQ")
    pages = [
        "Dashboard",
        "Academic Data",
        "Faculty Availability",
        "Generate Timetable",
        "Weekly Schedule",
        "Optimization Analysis",
        "About",
    ]
    page = st.sidebar.radio("Workspace", pages, key="workspace")
    st.sidebar.divider()
    st.sidebar.caption("JIT ACM  /  AI   •   2026")
    st.html('<div class="kicker">ACADEMIC PLANNING &nbsp; / &nbsp; ScheduleIQ</div>')
    st.title(page if page != pages[0] else "ScheduleIQ")
    if page == pages[0]:
        st.write("Building better schedules through intelligent optimization.")
    if page == "About":
        st.image(str(ASSETS / "images/banner.jpg"))
        st.write(
            "A genetic search combines session placements. Hard violations take precedence over workload balance. Review results against local rules."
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


def calendar(c, plan, division, errors):
    import pandas as pd
    from .chromosome import occupied

    grid = pd.DataFrame(
        "",
        index=["09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00"],
        columns=["Mon", "Tue", "Wed", "Thu", "Fri"],
    )
    grid.loc["12:00"] = "Lunch"
    for k, g in plan.items():
        e = c.events[k]
        if e.division != division:
            continue
        mark = (
            "! "
            if any(k in detail or e.faculty == detail for _, detail in errors)
            else ""
        )
        for t in occupied(e, g):
            s = c.slots[t]
            grid.loc[
                s.start_time, s.weekday
            ] += f"{mark}{c.subjects[e.subject].subject_name}\n{c.faculty[e.faculty].faculty_name}\n{c.rooms[g.room].room_name}\n"

    def color(v):
        bg = (
            "#FEE2E2"
            if "!" in v
            else (
                "#DBEAFE"
                if "Lab" in v
                else "#E5E7EB" if v == "Lunch" else "#D1FAE5" if v else "#FFFFFF"
            )
        )
        return f"background-color:{bg};color:#172B27"

    return grid.style.map(color)
