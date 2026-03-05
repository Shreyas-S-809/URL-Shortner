import streamlit as st
import string
import random

st.title("URL Shortener")

# temporary storage
if "url_db" not in st.session_state:
    st.session_state.url_db = {}

# generate short code
def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


st.subheader("Create Short URL")

long_url = st.text_input("Enter Long URL")

if st.button("Generate Short URL"):

    if long_url:

        code = generate_code()

        st.session_state.url_db[code] = long_url

        short_url = f"{code}"

        st.success("Short URL Created")

        st.code(short_url)

        # copy button
        st.markdown(
            f"""
            <button onclick="navigator.clipboard.writeText('{short_url}')">
            Copy URL
            </button>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("Please enter a valid URL")


st.markdown("---")

st.subheader("Open Short URL")

code_input = st.text_input("Enter Short Code")

if st.button("Open URL"):

    if code_input in st.session_state.url_db:

        url = st.session_state.url_db[code_input]

        st.success(f"Original URL: {url}")

        st.markdown(f"[Open Link]({url})")

    else:
        st.error("Short code not found")