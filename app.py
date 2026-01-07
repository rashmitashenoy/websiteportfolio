import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="My Portfolio",
    page_icon="💼",
    layout="wide"
)


# ------------------ IMAGE UTILS ------------------
def load_and_resize(path, size=(600, 350)):
    img = Image.open(path).convert("RGB")
    img_ratio = img.width / img.height
    target_ratio = size[0] / size[1]

    if img_ratio > target_ratio:
        # crop width
        new_width = int(img.height * target_ratio)
        left = (img.width - new_width) // 2
        img = img.crop((left, 0, left + new_width, img.height))
    else:
        # crop height
        new_height = int(img.width / target_ratio)
        top = (img.height - new_height) // 2
        img = img.crop((0, top, img.width, top + new_height))

    return img.resize(size, Image.LANCZOS)

st.markdown(
    """
    <style>
    .main {background-color: #0f172a; color: white;}
    h1, h2, h3 {color: #e5e7eb;}
    .project-card {
        background: #020617;
        padding: 20px;
        border-radius: 16px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.4);
        transition: transform 0.3s ease;
    }
    .project-card:hover {transform: translateY(-6px);}
    .tag {
        display: inline-block;
        padding: 4px 10px;
        margin-right: 6px;
        background: #1e293b;
        border-radius: 12px;
        font-size: 12px;
        color: #93c5fd;
    }
    </style>
    """,
    unsafe_allow_html=True
)

with st.sidebar:
    st.title("👋 Hi, I'm Rashmita")
    st.write("Full Time Data Scientist with a passion to build and hone my creative skills")
    st.markdown("---")
    st.markdown("🔗 **Links**")
    st.markdown("[GitHub](https://github.com/rashmitashenoy)")
    st.markdown("[LinkedIn](https://www.linkedin.com/in/rashmita-shenoy/)")

st.markdown("## My Experience")
st.write(
    "I design and build interactive dashboards and websites that are simple, clean and get the message across"
)

st.markdown("---")

projects = [
    {
        "title": "AI/ML Dashboard",
        "description": "An interactive dashboard for students to learn machine learning and visualize data",
        "tech": ["Python", "Dash", "HTML", "CSS"],
        "demo": "https://drive.google.com/file/d/1aFbONjvYJsjLenMWnuNPRjXwbX9IGyIS/view?usp=drive_link",
        "image":"project1.jpg"
    },
    {
        "title": "Protein Optimizer",
        "description": "A simple optimization tool that helps you meet your protein goals within a budget",
        "tech": ["React.jss", "HTML","CSS","Python"],
        "demo": "https://drive.google.com/file/d/1BW489ifYvVDxx_FEJuVk2N2r95ie0694/view?usp=drive_link",
        "image": "project2.png"
    },
    {
        "title": "PENNN Sanitary Napkins",
        "description": "A website for an Austrailian initiative for biodegradable sanitary napkin (Please note that the website is no longer live, the link is for the template that inspired the website design)",
        "tech": ["Wix", "HTML", "CSS"],
        "demo": "https://www.wix.com/website-template/view/html/2433?siteId=a40add58-635a-429f-a562-112794973cd8&metaSiteId=56c6b982-410c-4d94-86b0-2e719e53558e&originUrl=https%3A%2F%2Fwww.wix.com%2Fwebsite%2Ftemplates%3Fcriteria%3Dwomen&tpClick=view_button",
        "image": "project3.jpg"
    }
]

cols = st.columns(3)

for idx, project in enumerate(projects):
    with cols[idx % 3]:
        st.markdown("<div class='project-card'>", unsafe_allow_html=True)
        st.image(load_and_resize(project["image"]), use_container_width=True)
        st.subheader(project["title"])
        st.write(project["description"])
        for tech in project["tech"]:
            st.markdown(f"<span class='tag'>{tech}</span>", unsafe_allow_html=True)
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(f"🔗 [Demo]({project['demo']})")
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("## 📬 Get in touch")



st.markdown(
    "For any queries you can reach out to me via email: \n\n📧 **[rashmitashenoy019@gmail.com](mailto:abc@gmail.com)**"
)