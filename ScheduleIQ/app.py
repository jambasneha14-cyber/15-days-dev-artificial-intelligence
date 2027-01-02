"""Launch the ScheduleIQ Streamlit interface from the project directory."""

import streamlit as st
import pandas as pd
import plotly.express as px
from src.visualization import start, metrics, art
from src.data_loader import College
from src.genetic_algorithm import evolve
from src.visualization import calendar

page = start()
state = st.session_state
try:
    c = st.cache_resource(College)()
    result = state.get("run")
    if page == 0:
        a, b = st.columns([4, 5])
        with a:
            metrics({"Faculty": len(c.faculty), "Divisions": len(c.divisions)})
            metrics(
                {
                    "Classrooms": sum(
                        r.room_type == "Theory" for r in c.rooms.values()
                    ),
                    "Labs": sum(r.room_type == "Lab" for r in c.rooms.values()),
                }
            )
            st.write(f"{len(c.events)} weekly sessions · Monday to Friday")
            st.info(
                f"{len(result[1])} hard violations" if result else "Ready to generate"
            )
        with b:
            art()
    elif page == 1:
        st.success("Session catalogue validated")
        name = st.selectbox(
            "Register",
            list(c.tables),
            format_func=lambda k: k.replace("_", " ").title(),
        )
        st.dataframe(c.tables[name], width="stretch")
    elif page == 2:
        f = st.selectbox(
            "Instructor",
            list(c.faculty),
            format_func=lambda k: c.faculty[k].faculty_name,
        )
        hours = sum(e.duration for e in c.events.values() if e.faculty == f)
        st.write(f"{hours} of {c.faculty[f].maximum_weekly_hours} hours allocated")
        grid = c.tables["timeslots"].copy()
        grid["Status"] = [
            "Available" if (f, t) in c.free else "Unavailable" for t in grid.slot_id
        ]
        st.table(
            grid.pivot(index="start_time", columns="weekday", values="Status")[
                ["Mon", "Tue", "Wed", "Thu", "Fri"]
            ].style.map(
                lambda v: "color:#047857" if v == "Available" else "color:#B91C1C"
            )
        )
    elif page == 3:
        with st.form("search"):
            a, b = st.columns(2)
            size = a.slider("Population", 6, 60, 24)
            generations = b.slider("Generations", 1, 100, 30)
            rate = a.slider("Mutation probability", 0.0, 0.5, 0.04, 0.01)
            seed = b.number_input("Seed", 0, 999999, 42)
            if st.form_submit_button("Generate schedule", type="primary"):
                bar = st.progress(0.0)
                state.run = result = evolve(
                    c, size, generations, rate, seed, bar.progress
                )
        if result:
            metrics(
                {
                    "Best fitness": result[2].best.iloc[-1],
                    "Hard violations": len(result[1]),
                }
            )
    elif result is None:
        art(True)
        st.info("Use Generate Timetable to start an optimization run.")
    else:
        plan, errors, history, elapsed = result
        if errors:
            st.error(f"Best candidate has {len(errors)} hard violations.")
            st.dataframe(
                pd.DataFrame(errors, columns=["Constraint", "Sessions or faculty"])
            )
        else:
            st.success("No hard conflicts detected")
        if page == 4:
            division = st.selectbox("Division", list(c.divisions))
            st.caption(
                "Green · Theory     /     Blue · Laboratory     /     Red · Conflict"
            )
            st.dataframe(
                calendar(c, plan, division, errors),
                width="stretch",
                row_height=84,
                height=640,
                column_config={
                    d: st.column_config.TextColumn(width=205)
                    for d in ["Mon", "Tue", "Wed", "Thu", "Fri"]
                },
            )
        else:
            metrics(
                {
                    "Generations": len(history),
                    "Seconds": elapsed,
                    "Soft cost": history.soft.iloc[-1],
                    "Hard violations": len(errors),
                }
            )
            st.plotly_chart(
                px.line(history, y=["best", "average"], title="Population fitness")
            )
            st.line_chart(history[["hard", "soft"]])
            st.dataframe(history)
except Exception as exc:
    st.error(f"Check the local data, dependencies and model setup in README.md. {exc}")
