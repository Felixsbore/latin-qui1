from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Latin flervalg", page_icon="🏛️", layout="centered")

# Fjerner Streamlits egen topptekst/luft slik at quizen får mest mulig plass
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer {display:none;}
      .block-container {padding: 0.5rem 0.5rem 0 0.5rem; max-width: 760px;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "quiz.html").read_text(encoding="utf-8")

# "Neste"-knappen er festet nederst på skjermen i mobilvisning.
# Inni Streamlit ligger quizen i en ramme, så vi lar knappen ligge i flyten i stedet.
html = html.replace("position:fixed;left:12px;right:12px;", "position:static;")

components.html(html, height=950, scrolling=True)
