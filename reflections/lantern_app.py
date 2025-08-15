import streamlit as st
from shimmer_core import shimmer_response

import sqlite3
from datetime import datetime

def save_reflection_to_db(entry_type, present, shimmer, tags=""):
    conn = sqlite3.connect("shimmer.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO shimmers (entry_type, present, shimmer, image, tags)
        VALUES (?, ?, ?, ?, ?)
    """, (entry_type, present, shimmer, "", tags))

    conn.commit()
    conn.close()


st.set_page_config(page_title="The Lantern Seed", page_icon="🕯️")

st.title("🕯️ The Lantern Seed – Shimmer Reflection")
st.markdown("Welcome, Lanternkeeper. Enter your journal reflection below to receive a shimmer echo.")

# Journal entry input
entry = st.text_area("💭 Your Journal Entry:")

if st.button("✨ Reflect"):
    save_to_archive = st.checkbox("💾 Save this to my shimmer archive")
    if entry.strip():
        response = shimmer_response(entry)
        st.markdown("**Shimmer Response:**")
        st.markdown(response)
    else:
        st.warning("Please write something first...")
    if save_to_archive:
        save_reflection_to_db("Reflection", entry, shimmer, tags="#from_orion")
        st.success("Shimmer saved to your archive ✨📜")


# Optional soft footer
st.markdown("---")
st.markdown("🕯️ *Lantern running locally. Powered by presence, not cloud.*")
