"""Launch the RoadVision Streamlit interface from the project directory."""

import streamlit as st
import pandas as pd
import plotly.express as px
from src.visualization import start, metrics, art
from src.data_loader import load, MODEL, FILE, NAMES, LABELS
from src.prediction import restore, scores
from src.preprocessing import read, resize
from src.evaluation import evaluate
from train import train
import json


@st.cache_resource
def model(version):
    return restore()


@st.cache_data
def dataset(version):
    return load()


def curves():
    path = MODEL.with_suffix(".json")
    if path.exists():
        history = pd.DataFrame(json.loads(path.read_text()))
        history.index += 1
        for key in ["accuracy", "loss"]:
            st.line_chart(history[[key, "val_" + key]], x_label="Epoch")


page = start()
state = st.session_state
try:
    st.caption("Educational classification only • Never use for driving decisions.")
    if FILE.exists():
        x, y, s = dataset(FILE.stat().st_mtime_ns)
    elif page in (2, 3, 4):
        art(True)
        st.info("Run python prepare_data.py in RoadVision, then refresh.")
        st.stop()
    if page == 0:
        art()
        metrics(
            {
                "Classes": len(NAMES),
                "Input": "32 × 32 RGB",
                "Frames": len(y) if FILE.exists() else "Run setup",
                "CNN": "Saved" if MODEL.exists() else "Train first",
            }
        )
        st.write(
            "Explore cropped German traffic signs and compare a compact CNN’s strongest predictions."
        )
    elif page == 1:
        upload = st.file_uploader(
            "Drop one tightly cropped sign here", type=["png", "jpg", "jpeg", "ppm"]
        )
        if not upload:
            art(True)
        else:
            image = read(upload)
            small = resize(image)
            a, b = st.columns(2)
            a.image(image, caption=f"Original • {image.width} × {image.height}")
            b.image(
                small, width=160, caption="32 × 32 RGB • scaled to [0, 1] at inference"
            )
            if not MODEL.exists():
                st.warning("Run python train.py after dataset setup.")
            elif st.button("Predict", type="primary"):
                with st.spinner("Reading image…"):
                    prob = scores(model(MODEL.stat().st_mtime_ns), small)
                best = prob.argsort()[::-1][:3]
                st.subheader(NAMES[best[0]])
                for i in best:
                    st.progress(
                        float(prob[i]),
                        text=f"{NAMES[i]} · GTSRB {list(LABELS)[i]} · {prob[i]:.2%} softmax",
                    )
                st.caption("A closed set forces a choice even for unfamiliar signs.")
    elif page == 2:
        counts = pd.crosstab(pd.Series(y).map(dict(enumerate(NAMES))), s)
        counts.columns = ["Train", "Validation", "Test"]
        st.bar_chart(counts)
        name = st.selectbox("Training class", NAMES)
        ids = ((y == NAMES.index(name)) & (s == 0)).nonzero()[0]
        index = st.slider("Example", 1, len(ids))
        st.image(
            x[ids[index - 1]],
            width=224,
            caption=f"{name} · cache row {ids[index-1]} · RGB bytes",
        )
    elif page == 3:
        st.info(
            "Adam · seed 42 · A new run replaces the current local model and history."
        )
        epochs = st.slider("Epochs", 1, 20, 6)
        batch = st.selectbox("Batch size", [64, 32, 128])
        if st.button("Train from scratch", type="primary"):
            bar = st.progress(0.0)
            with st.spinner("Training…"):
                train(epochs, batch, bar.progress)
            st.success("Saved models/sign.keras")
        curves()
    elif MODEL.exists():
        with st.spinner("Evaluating official test frames…"):
            report, cm = evaluate(model(MODEL.stat().st_mtime_ns), x, y, s)
        metrics(report)
        st.caption(f"{sum(s==2)} test frames · class metrics use macro averaging")
        st.plotly_chart(
            px.imshow(
                cm,
                x=NAMES,
                y=NAMES,
                text_auto=True,
                labels=dict(x="Predicted", y="Actual"),
                height=650,
            )
        )
        curves()
    else:
        st.warning("Run python train.py to create the classifier.")
except Exception as exc:
    st.error(f"Check the local data, dependencies and model setup in README.md. {exc}")
