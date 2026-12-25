import streamlit as st

# Each mode is one of your existing, working files
file_mode = st.Page(
    "app.py",
    title="Audio File Translation",
    icon="📁",
    default=True
)

live_mode = st.Page(
    "live_translation.py",
    title="Live Voice Translation",
    icon="🎤"
)

# Show the menu and run whichever page is selected
page = st.navigation([file_mode, live_mode])
page.run()