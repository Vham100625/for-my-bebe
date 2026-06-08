import streamlit as st
from pathlib import Path

with open("style.css", encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# --------------------
# PAGE CONFIG
# --------------------
st.set_page_config(
    page_title="For My Bebe ❤️",
    page_icon="❤️",
    layout="wide"
)

# --------------------
# CUSTOM CSS
# --------------------
st.markdown("""
<style>
.main {
    background-color: #fff5f7;
}

h1, h2, h3 {
    text-align: center;
}

.love-card {
    background-color: white;
    padding: 15px;
    border-radius: 15px;
    margin: 10px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# --------------------
# HEADER
# --------------------
st.title("❤️ For My Bebe ❤️")

st.markdown(
"""
### From Love to Bebe

A little corner of the internet made just for you.

Thank you for every smile,
every laugh,
every memory,
and every moment.

❤️
"""
)

st.divider()

# --------------------
# TIMELINE
# --------------------
st.header("⏳ Our Story")

timeline = [
    ("October 6 ❤️", "The beginning of our story."),
    ("Month 1 🌹", "Learning more about each other."),
    ("Month 3 ✨", "Making beautiful memories."),
    ("Month 6 💕", "Growing stronger together."),
    ("Month 8 🎉", "Still choosing each other every day.")
]

for date, event in timeline:
    st.markdown(f"**{date}**")
    st.write(event)

st.divider()

# --------------------
# PHOTO GALLERY
# --------------------
st.header("📸 Our Favorite Memories")

photos_folder = Path("photos")

photo_files = [
    "photo1.jpg",
    "photo2.jpg",
    "photo3.jpg",
    "photo4.jpg"
]

existing_photos = []

for photo in photo_files:
    photo_path = photos_folder / photo
    if photo_path.exists():
        existing_photos.append(str(photo_path))

if existing_photos:
    cols = st.columns(2)

    for i, photo in enumerate(existing_photos):
        with cols[i % 2]:
            st.image(photo, use_container_width=True)
else:
    st.info("Add photos to the photos folder.")

st.divider()

# --------------------
# 8 THINGS I LOVE ABOUT YOU
# --------------------
st.header("💖 8 Things I Love About You")

reasons = [
    "Your smile 😊",
    "Your kindness ❤️",
    "Your patience 🌷",
    "Your sense of humor 😂",
    "The way you support me 🤗",
    "Your determination 💪",
    "Your hugs 🥰",
    "The way you love me ❤️"
]

for reason in reasons:
    st.markdown(
        f"""
        <div class="love-card">
            {reason}
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

# --------------------
# OPEN WHEN LETTERS
# --------------------
st.header("💌 Open-When Letters")

with st.expander("😢 Open When You're Sad"):
    st.write("""
    Bebe,

    Even on your hardest days,
    remember that you are loved.

    I believe in you,
    and I will always be cheering for you.

    Love ❤️
    """)

with st.expander("🥺 Open When You Miss Me"):
    st.write("""
    Close your eyes.

    Think about our happiest memory.

    No matter how far apart we are,
    my heart is always with you.

    ❤️
    """)

with st.expander("😩 Open When You're Stressed"):
    st.write("""
    Take things one step at a time.

    You don't have to carry everything alone.

    Rest if you need to.

    I'm proud of you.
    """)

with st.expander("🔥 Open When You Need Motivation"):
    st.write("""
    You have already overcome so much.

    Keep going.

    I know you can do this.

    ❤️
    """)

with st.expander("🌙 Open When You Can't Sleep"):
    st.write("""
    Imagine me beside you.

    Relax your shoulders.

    Breathe slowly.

    Tomorrow is another day.

    Good night, Bebe ❤️
    """)

st.divider()

# --------------------
# FINAL LOVE LETTER
# --------------------
st.header("❤️ A Letter For You")

st.write("""
Dear Bebe,

These past 8 months have been filled with moments
I will always treasure.

Thank you for your love,
your patience,
your understanding,
and your presence.

You make ordinary days feel special.

No matter what happens,
I want you to know that you are deeply appreciated.

Thank you for being part of my life.

I love you.

Forever and always,

Love ❤️
""")

st.divider()

# --------------------
# FINAL SURPRISE
# --------------------
st.header("🎁 One Last Thing")

if st.button("Open My Heart ❤️"):
    st.balloons()

    st.success(
        "No matter where life takes us, you will always have a special place in my heart. ❤️"
    )

    st.markdown("## I Love You, Bebe ❤️")