"""Launch the IssueMind Streamlit interface from the project directory."""

import streamlit as st
import pandas as pd
import plotly.express as px
from src.visualization import start, metrics, art
from src.data_loader import load
from src.similarity import search
from src.evaluation import evaluate
from src.preprocessing import clean

page = start()
state = st.session_state
try:
    df, pairs = st.cache_data(load)()
    method = st.sidebar.selectbox("Similarity engine", ["TF-IDF", "MiniLM"])
    state.setdefault("cut", 0.2)
    if page in (1, 3):
        state.cut = st.slider("Minimum cosine similarity", 0.0, 1.0, state.cut, 0.01)
        st.caption(
            f"{method} • Cosine similarity measures alignment, not probability. MiniLM downloads on first use."
        )
    if page == 0:
        left, right = st.columns([5, 4])
        with left:
            metrics(
                {
                    "Reports": len(df),
                    "Groups": df.duplicate_group.replace("", pd.NA).nunique(),
                }
            )
            st.write(
                "Search existing reports before opening a ticket. Review wording and context before marking a duplicate."
            )
            st.info("Active engine · " + method)
        with right:
            art()
        st.plotly_chart(
            px.bar(
                df.category.value_counts(),
                orientation="h",
                title="Reports by category",
                color_discrete_sequence=["#6366F1"],
            ).update_layout(showlegend=False)
        )
    elif page == 1:

        def clear():
            state.subject = state.body = ""
            state.pop("result", None)

        st.text_input("Issue title", key="subject")
        st.text_area("Detailed description", key="body")
        a, b = st.columns(2)
        b.button("Clear", on_click=clear)
        key = (clean(state.subject, state.body), state.cut, method)
        if a.button("Analyze", type="primary"):
            with st.spinner("Comparing reports…"):
                state.result = (key, search(df, *key))
        if "result" not in state or state.result[0] != key:
            art(True)
        else:
            result = state.result[1]
            if result.empty:
                st.info("No match at this threshold.")
            for idx, row in result.iterrows():
                with st.container(border=True):
                    st.subheader(f"#{idx} · {row.title}")
                    st.progress(
                        max(0.0, row.score),
                        text=f"{row.score:.3f} cosine · {row.repository}",
                    )
                    with st.expander("Description"):
                        st.write(row.description)
    elif page == 2:
        category = st.selectbox("Category", ["All", *df.category.unique()])
        q = st.text_input("Find text")
        subset = df[
            (df.title + " " + df.description).str.contains(q, case=False, regex=False)
        ]
        if category != "All":
            subset = subset[subset.category == category]
        st.dataframe(subset, width="stretch")
        if len(subset):
            st.write(subset.loc[st.selectbox("Issue number", subset.index)].description)
        else:
            st.info("No reports match this filter.")
    else:
        with st.spinner("Evaluating held-out queries…"):
            report, cm, scores = evaluate(df, pairs, state.cut, method)
        metrics(report)
        st.caption(
            f"{len(pairs)} labeled pairs · {pairs.issue_a.nunique()} queries · Recall@5 uses unfiltered rankings"
        )
        st.plotly_chart(
            px.imshow(
                cm,
                text_auto=True,
                labels=dict(x="Predicted", y="Actual"),
                x=["Distinct", "Duplicate"],
                y=["Distinct", "Duplicate"],
            )
        )
        st.plotly_chart(px.histogram(x=scores, labels={"x": "Pair similarity"}))
except Exception as exc:
    st.error(f"Check the local data, dependencies and model setup in README.md. {exc}")
