"""HimalayaIQ entry point: python -m streamlit run app.py."""

import sqlite3

import streamlit as st

from himalayaiq.catalog import image_credits
from himalayaiq.presentation import render_branding
from himalayaiq.database import load_treks
from himalayaiq.favorites import favorite_ids
from himalayaiq.ui import explore, favorites_view, compare_view, budget_view, weather_view

st.set_page_config(page_title="HimalayaIQ · Trails of Nepal", page_icon="🏔️", layout="wide")
render_branding(image_credits())
try:
    treks=load_treks()
except (OSError,ValueError,TypeError,sqlite3.Error) as error:
    st.error("The route catalog could not be loaded. Check data/treks.json and the data folder's write permissions.")
    with st.expander("Technical details"):
        st.code(str(error))
    st.stop()
try:
    saved=favorite_ids()
except (OSError,sqlite3.Error):
    saved=[]
    st.warning("Favorites are temporarily unavailable. You can still explore and compare routes.")
credits=image_credits()
# Keep input widgets alive when their view is not rendered. Button state is excluded.
retained_keys = {"days", "budget", "experience", "month", "interests", "comparison",
                 "budget_trek", "weather_trek"}
for key in list(st.session_state):
    if key in retained_keys or key.startswith(("package_", "extras_days_", "estimate_")):
        st.session_state[key] = st.session_state[key]
page=st.radio("Plan your journey",["Explore","Favorites","Compare","Budget","Weather"],horizontal=True,key="navigation",label_visibility="collapsed")
if page=="Explore": explore(treks,credits,saved)
elif page=="Favorites": favorites_view(treks,credits,saved)
elif page=="Compare": compare_view(treks,credits)
elif page=="Budget": budget_view(treks)
else: weather_view(treks)
st.divider()
st.caption("HimalayaIQ · Thoughtful journeys through Nepal · Compatibility reflects preferences, never safety or medical fitness.")
with st.expander("How we choose and credit our information"):
    st.write("Route facts and selected landmark elevations come from linked operator itineraries. Costs are approximate and party-size dependent. Experience expectations and interest tags are editorial. Confirm current arrangements locally.")
    st.write("Photographs are licensed individually and stored locally. Sources, authors, licenses and captions are available beneath each photograph and in assets/image-credits.json. Some photographs show optional or nearby variants, explicitly identified in their captions.")
    st.write("Initial weights: duration 25%, budget 20%, travel month 15%, interests 20%, experience 20%. Missing interests redistribute their weight. Experience warnings remain independent of scores.")
