import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(page_title="AI Skill Intelligence", layout="wide")

# ---------------- BACKGROUND STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
    color: white;
}
h1, h2, h3 {
    color: #00FFFF;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🚀 AI Skill Intelligence Dashboard")
st.subheader("Discover • Analyze • Learn")

# ---------------- SKILL SELECTION ----------------
skill = st.selectbox(
    "Select a Skill",
    [
        "Artificial Intelligence",
        "Cybersecurity",
        "Data Science",
        "Cloud Computing"
    ]
)

# ---------------- SKILL TYPE ----------------
skill_type = {
    "Artificial Intelligence": "Core + Research Skill",
    "Cybersecurity": "Security Domain Skill",
    "Data Science": "Analytical & AI Skill",
    "Cloud Computing": "Infrastructure Skill"
}

st.write("### Skill Type:")
st.success(skill_type.get(skill))

# ---------------- METRICS ----------------
col1, col2, col3 = st.columns(3)

card_style = """
<div style="
    background-color:#111827;
    padding:20px;
    border-radius:12px;
    text-align:center;
    color:white;
    font-size:20px;
    box-shadow:0 4px 12px rgba(0,0,0,0.4);
">
"""

with col1:
    st.markdown(card_style + "<b>📊 Industry Demand</b><br><br><span style='color:#22c55e;'>HIGH</span></div>", unsafe_allow_html=True)

with col2:
    st.markdown(card_style + "<b>📈 Growth Rate</b><br><br><span style='color:#3b82f6;'>VERY FAST</span></div>", unsafe_allow_html=True)

with col3:
    st.markdown(card_style + "<b>🎯 Learning Difficulty</b><br><br><span style='color:#facc15;'>MEDIUM</span></div>", unsafe_allow_html=True)

st.divider()

# ---------------- ROADMAP OPTION ----------------
need_roadmap = st.radio(
    "Do you need a learning roadmap?",
    ["Yes", "No"]
)

# ---------------- ROADMAP SECTION ----------------
# ---------------- ROADMAP SECTION ----------------
if need_roadmap == "Yes":

    roadmap_data = {

        "Cybersecurity": {
            "Beginner": {
                "Networking Basics": [
                    ("Cisco NetAcad", "https://www.netacad.com"),
                    ("Computer Networking - GeeksforGeeks", "https://www.geeksforgeeks.org/computer-network-tutorials/")
                ],
                "Linux Fundamentals": [
                    ("Linux Journey", "https://linuxjourney.com"),
                    ("OverTheWire Practice", "https://overthewire.org")
                ]
            },
            "Intermediate": {
                "Ethical Hacking": [
                    ("TryHackMe", "https://tryhackme.com"),
                    ("HackTheBox", "https://hackthebox.com")
                ],
                "Web Security": [
                    ("OWASP Top 10", "https://owasp.org/www-project-top-ten/")
                ]
            },
            "Advanced": {
                "Certifications": [
                    ("CompTIA Security+", "https://www.comptia.org"),
                    ("CEH Certification", "https://www.eccouncil.org")
                ],
                "Projects": [
                    ("Build Vulnerability Scanner", "https://github.com"),
                    ("Create Password Strength Checker", "https://github.com")
                ]
            }
        },

        "Artificial Intelligence": {
            "Beginner": {
                "Python Programming": [
                    ("Python Official", "https://www.python.org"),
                    ("W3Schools Python", "https://www.w3schools.com/python/")
                ],
                "Mathematics": [
                    ("Khan Academy", "https://www.khanacademy.org"),
                    ("MIT Linear Algebra", "https://ocw.mit.edu")
                ]
            },
            "Intermediate": {
                "Machine Learning": [
                    ("Scikit-Learn Docs", "https://scikit-learn.org"),
                    ("Andrew Ng ML Course", "https://www.coursera.org")
                ],
                "Data Handling": [
                    ("Pandas Documentation", "https://pandas.pydata.org")
                ]
            },
            "Advanced": {
                "Deep Learning": [
                    ("PyTorch", "https://pytorch.org"),
                    ("TensorFlow", "https://www.tensorflow.org")
                ],
                "Projects": [
                    ("Build AI Chatbot", "https://github.com"),
                    ("Image Classification Project", "https://github.com")
                ]
            }
        },

        "Data Science": {
            "Beginner": {
                "Statistics": [
                    ("StatQuest YouTube", "https://www.youtube.com/@statquest"),
                    ("Khan Academy Statistics", "https://www.khanacademy.org")
                ]
            },
            "Intermediate": {
                "Data Visualization": [
                    ("Matplotlib Docs", "https://matplotlib.org"),
                    ("Seaborn Docs", "https://seaborn.pydata.org")
                ]
            },
            "Advanced": {
                "Projects": [
                    ("Kaggle Competitions", "https://www.kaggle.com"),
                    ("Portfolio Projects", "https://github.com")
                ]
            }
        },

        "Cloud Computing": {
            "Beginner": {
                "Cloud Basics": [
                    ("AWS Training", "https://aws.amazon.com/training/"),
                    ("Azure Learning", "https://learn.microsoft.com/en-us/training/")
                ]
            },
            "Intermediate": {
                "DevOps & CI/CD": [
                    ("Docker Docs", "https://docs.docker.com"),
                    ("Kubernetes Docs", "https://kubernetes.io")
                ]
            },
            "Advanced": {
                "Certifications": [
                    ("AWS Certification", "https://aws.amazon.com/certification/"),
                    ("Azure Certification", "https://learn.microsoft.com/en-us/certifications/")
                ]
            }
        }
    }

    st.subheader(f"📚 {skill} Complete Learning Roadmap")

    if skill in roadmap_data:
        for level, topics in roadmap_data[skill].items():
            st.markdown(f"## 🔹 {level} Level")

            for topic, resources in topics.items():
                with st.expander(f"📌 {topic}"):
                    for name, link in resources:
                        st.markdown(f"🔗 [{name}]({link})")

    else:
        st.info("🚀 Roadmap coming soon.")
# ---------------- GROWTH GRAPH ----------------
st.subheader("📈 Skill Growth Trend (Last 20 Years)")

years = list(range(2005, 2025))

growth_data = {
    "Cybersecurity": [5,6,7,8,10,12,15,18,22,25,30,35,40,45,50,60,70,80,90,100],
    "Artificial Intelligence": [3,4,5,6,8,10,15,20,30,40,50,60,75,90,110,130,160,190,220,250],
    "Data Science": [2,3,4,5,7,9,12,18,25,35,45,60,80,100,120,150,180,210,240,270],
    "Cloud Computing": [4,5,6,8,12,18,25,35,50,70,90,110,130,150,170,190,210,230,250,280]
}

values = growth_data[skill]

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=[],
    y=[],
    mode='lines+markers',
    line=dict(width=4)
))

fig.update_layout(
    width=700,
    height=400,
    template="plotly_dark",
    title=f"{skill} Growth (2005-2024)",
    xaxis_title="Year",
    yaxis_title="Popularity Index"
)

chart = st.empty()

for i in range(len(years)):
    fig.data[0].x = years[:i+1]
    fig.data[0].y = values[:i+1]
    chart.plotly_chart(fig, use_container_width=False)
    time.sleep(0.05)