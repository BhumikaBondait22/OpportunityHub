
import streamlit as st
import json
st.set_page_config(
    page_title="OpportunityHub",
    page_icon="🚀",
    layout="wide"
)
# ---------- OPPORTUNITYHUB DESIGN ----------
st.markdown("""
<style>
    .stApp {
        background-color: #F7F7FC;
    }

    [data-testid="stSidebar"] {
        background-color: #EEEAFB;
    }

    h1, h2, h3 {
        color: #39236B;
    }

    div.stButton > button {
        background-color: #6842C2;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 8px 18px;
        font-weight: 600;
    }

    div.stButton > button:hover {
        background-color: #4E2D9C;
        color: white;
        border: none;
    }

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #E5DDF8;
        padding: 15px;
        border-radius: 12px;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------- DATA STORAGE ----------
def save_data():
    data = {
        "profile": st.session_state.get("profile", {}),
        "saved": st.session_state.get("saved", []),
        "completed": st.session_state.get("completed", []),
        "roadmap_completed": st.session_state.get("roadmap_completed", []),
        "recent_activity": st.session_state.get("recent_activity", [])
    }

    with open("opportunityhub_data.json", "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    try:
        with open("opportunityhub_data.json", "r") as file:
            data = json.load(file)

        st.session_state.profile = data.get("profile", {})
        st.session_state.saved = data.get("saved", [])
        st.session_state.completed = data.get("completed", [])
        st.session_state.roadmap_completed = data.get("roadmap_completed", [])
        st.session_state.recent_activity = data.get("recent_activity", [])

    except FileNotFoundError:
        pass



# ---------- SESSION STATE ----------

if "saved" not in st.session_state:
    st.session_state.saved = []

if "completed" not in st.session_state:
    st.session_state.completed = []

if "profile" not in st.session_state:
    st.session_state.profile = {}

if "roadmap_completed" not in st.session_state:
    st.session_state.roadmap_completed = []

if "recent_activity" not in st.session_state:
    st.session_state.recent_activity = []

if "data_loaded" not in st.session_state:
    load_data()
    st.session_state.data_loaded = True


# ---------- SAMPLE OPPORTUNITIES ----------


opportunities = [
    {
        "title": "Python for Beginners",
        "category": "Courses",
        "description": "Learn Python programming from scratch.",
        "level": "Beginner",
        "cost": "Free",
        "link": "https://www.python.org/about/gettingstarted/",
        "eligibility": "Open to beginners. No prior coding experience required.",
        "skills": "Python basics and problem-solving.",
        "outcome": "Understand Python fundamentals and write simple programs.",
        "deadline": "No fixed deadline",
        "status": "Self-paced"
    },
    {
        "title": "AWS Skill Builder",
        "category": "Certifications",
        "description": "Explore cloud computing and AWS learning.",
        "level": "Beginner",
        "cost": "Free options",
        "link": "https://skillbuilder.aws/",
        "eligibility": "Open to learners interested in AWS.",
        "skills": "Cloud computing and AWS fundamentals.",
        "outcome": "Understand cloud computing and basic AWS services.",
        "deadline": "No fixed deadline",
        "status": "Ongoing learning"
    },
    {
        "title": "GitHub Student Developer Pack",
        "category": "Student Programs",
        "description": "Explore developer tools and student benefits.",
        "level": "Student",
        "cost": "Free for eligible students",
        "link": "https://education.github.com/pack",
        "eligibility": "Students who meet GitHub's verification requirements.",
        "skills": "Git, GitHub and software development tools.",
        "outcome": "Learn to use developer tools and collaborate on software projects.",
        "deadline": "Check official eligibility requirements",
        "status": "Student verification required"
    },
    {
        "title": "Microsoft Learn",
        "category": "Certifications",
        "description": "Learn programming, AI and cloud skills.",
        "level": "Beginner",
        "cost": "Free",
        "link": "https://learn.microsoft.com/training/",
        "eligibility": "Open to learners of all experience levels.",
        "skills": "Programming, AI and cloud fundamentals.",
        "outcome": "Build foundational knowledge of programming, AI and cloud technologies.",
        "deadline": "No fixed deadline",
        "status": "Self-paced"
    },
    {
        "title": "Kaggle Learn",
        "category": "Courses",
        "description": "Practise Python, data science and machine learning.",
        "level": "Beginner",
        "cost": "Free",
        "link": "https://www.kaggle.com/learn",
        "eligibility": "Open to learners interested in data science.",
        "skills": "Python, data analysis and machine learning basics.",
        "outcome": "Practise analysing data and understand basic machine learning concepts.",
        "deadline": "No fixed deadline",
        "status": "Self-paced"
    },
    {
        "title": "AICTE National Internship Portal",
        "category": "Internships",
        "description": "Explore student internships across India.",
        "level": "All Levels",
        "cost": "Free options",
        "link": "https://internship.aicte-india.org/",
        "eligibility": "Eligibility depends on individual internship listings.",
        "skills": "Depends on the selected internship.",
        "outcome": "Gain practical experience through a suitable internship.",
        "deadline": "Varies by internship",
        "status": "Check individual listings"
    },
    {
        "title": "IBM SkillsBuild",
        "category": "Certifications",
        "description": "Learn AI, cybersecurity, data science and technology skills for free.",
        "level": "Beginner",
        "cost": "Free",
        "link": "https://skillsbuild.org/",
        "eligibility": "Open to eligible learners and students.",
        "skills": "AI, cybersecurity and data science fundamentals.",
        "outcome": "Understand the fundamentals of AI, cybersecurity and data science.",
        "deadline": "No fixed deadline",
        "status": "Self-paced"
    },
    {
        "title": "Google Cloud Skills Boost",
        "category": "Courses",
        "description": "Explore cloud computing, AI and practical technology labs.",
        "level": "Beginner",
        "cost": "Free options",
        "link": "https://www.cloudskillsboost.google/",
        "eligibility": "Open to learners interested in Google Cloud.",
        "skills": "Cloud computing and practical technology labs.",
        "outcome": "Explore cloud computing, AI and practical cloud technologies.",
        "deadline": "No fixed deadline",
        "status": "Ongoing learning"
    },
    {
        "title": "Devpost Hackathons",
        "category": "Hackathons",
        "description": "Discover online hackathons and student innovation challenges.",
        "level": "All Levels",
        "cost": "Free options",
        "link": "https://devpost.com/hackathons",
        "eligibility": "Depends on the individual hackathon.",
        "skills": "Problem-solving, teamwork and project development.",
        "outcome": "Build teamwork, problem-solving and practical project development skills.",
        "deadline": "Varies by hackathon",
        "status": "Check individual listings"
    },
    {
        "title": "Figma - Getting Started in Design",
        "category": "Courses",
        "description": "Learn the basics of digital product and interface design.",
        "level": "Beginner",
        "cost": "Free",
        "link": "https://www.figma.com/resource-library/getting-started-in-design/",
        "eligibility": "Open to beginners interested in digital design.",
        "skills": "UI design, visual design and design fundamentals.",
        "outcome": "Understand the basics of designing digital interfaces.",
        "deadline": "No fixed deadline",
        "status": "Self-paced"
    }
]

st.markdown("""
<style>
[data-testid="stSidebar"] {
    background: #EEEAFB;
}

[data-testid="stSidebar"] * {
    color: #39236B;
}
</style>
""", unsafe_allow_html=True)

if "roadmap_completed" not in st.session_state:
    st.session_state.roadmap_completed = []
st.sidebar.caption("Learn • Explore • Grow")
st.sidebar.divider()


page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Explore Opportunities",
        "Saved Opportunities",
        "AI Roadmap",
        "My Progress",
        "Student Profile"
    ],
    key="page_navigation"
)




# ---------- HOME ----------
if page == "Home":

    st.markdown("""
        <style>
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border: 1px solid #DDD6FE;
            border-radius: 20px;
            background: linear-gradient(145deg, #FFFFFF, #F5F3FF);
            padding: 20px;
            transition: 0.3s ease;
            box-shadow: 0 8px 24px rgba(49, 46, 129, 0.18);
        }

        div[data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: #7C3AED;
            background: #F1EDFF;
            box-shadow: 0 12px 28px rgba(49, 46, 129, 0.25);
        }

        div[data-testid="stMetric"] {
            background: linear-gradient(145deg, #FFFFFF, #F5F3FF);
            border: 1px solid #DDD6FE;
            padding: 18px;
            border-radius: 16px;
            box-shadow: 0 5px 15px rgba(49, 46, 129, 0.12);
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #111827, #312E81, #6D28D9);
            padding: 50px 35px;
            border-radius: 22px;
            color: white;
            margin-bottom: 30px;
        ">
            <p style="letter-spacing: 3px; font-size: 13px;">
                YOUR FUTURE STARTS HERE
            </p>
            <h1 style="font-size: 40px;">
                Welcome to OpportunityHub 🚀
            </h1>
            <h3>Learn Skills. Find Opportunities. Grow.</h3>
            <p>
                Your personal platform to discover opportunities,
                explore technology and build your future.
            </p>
        </div>
    """, unsafe_allow_html=True)

    profile_data = st.session_state.get("profile", {})

    completed_fields = sum([
        bool(profile_data.get("name", "").strip()),
        bool(profile_data.get("domains", [])),
        bool(profile_data.get("interests", "").strip())
    ])

    profile_completion = int((completed_fields / 3) * 100)

    task_list = [
        "Learn the fundamentals",
        "Practise important concepts",
        "Complete exercises",
        "Build a beginner project",
        "Build a portfolio"
    ]

    roadmap_list = [
        "Understand the fundamentals",
        "Learn important concepts",
        "Practise with small exercises",
        "Build a beginner project",
        "Build an advanced project",
        "Create a portfolio and showcase your work"
    ]

    task_done = sum(
        task in st.session_state.completed
        for task in task_list
    )

    roadmap_done = sum(
        task in st.session_state.roadmap_completed
        for task in roadmap_list
    )

    total_activities = len(task_list) + len(roadmap_list)
    completed_activities = task_done + roadmap_done
    overall_progress = completed_activities / total_activities

    st.subheader("📊 Your Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📚 Opportunities", len(opportunities))

    with col2:
        st.metric("⭐ Saved", len(st.session_state.saved))

    with col3:
        st.metric("✅ Tasks Completed", task_done)

    with col4:
        st.metric("👩‍🎓 Profile", f"{profile_completion}%")

    st.divider()

    st.subheader("🌟 Your Learning Snapshot")

    st.markdown("**🚀 Overall Learning Progress**")
    st.progress(overall_progress)

    st.caption(
        f"{completed_activities} of {total_activities} learning activities completed"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("📋 Learning Tasks", f"{task_done}/5")

    with col2:
        st.metric("🗺️ Roadmap Milestones", f"{roadmap_done}/6")

  
    st.divider()

    st.subheader("🔔 Recent Activity")

    if st.session_state.recent_activity:

        recent_items = st.session_state.recent_activity[-5:][::-1]

        for activity in recent_items:
            with st.container(border=True):
                st.write(activity)

    else:
        st.info("Your recent activities will appear here as you use OpportunityHub.")


    st.divider()

    st.subheader("🌟 Your Learning Space")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("🔍 Discover")
            st.write("Find courses, internships and certifications.")
            st.caption("Explore new opportunities.")

            st.button(
                "Explore Now →",
                key="discover_btn",
                use_container_width=True,
                on_click=lambda: st.session_state.update(
                    {"page_navigation": "Explore Opportunities"}
                )
            )

        with st.container(border=True):
            st.subheader("🤖 Learn")
            st.write("Create a roadmap for your learning goals.")
            st.caption("Build skills step by step.")

            st.button(
                "Start Learning →",
                key="learn_btn",
                use_container_width=True,
                on_click=lambda: st.session_state.update(
                    {"page_navigation": "AI Roadmap"}
                )
            )

    with col2:
        with st.container(border=True):
            st.subheader("🎯 Achieve")
            st.write("Track your learning and completed tasks.")
            st.caption("Celebrate your progress.")

            st.button(
                "View Progress →",
                key="achieve_btn",
                use_container_width=True,
                on_click=lambda: st.session_state.update(
                    {"page_navigation": "My Progress"}
                )
            )

        with st.container(border=True):
            st.subheader("👩‍🎓 Your Profile")
            st.write("Showcase your interests and learning goals.")
            st.caption("Make your student identity.")

            st.button(
                "View Profile →",
                key="profile_btn",
                use_container_width=True,
                on_click=lambda: st.session_state.update(
                    {"page_navigation": "Student Profile"}
                )
            )

    st.divider()

    st.markdown("""
        <div style="text-align:center; padding:15px;">
            <h3>Dream Big. Start Small. Keep Growing. ✨</h3>
            <p style="color:gray;">
                OpportunityHub | Student Edition
            </p>
        </div>
    """, unsafe_allow_html=True)




# ---------- EXPLORE OPPORTUNITIES ----------

elif page == "Explore Opportunities":

    st.markdown("""
        <style>
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border: 1px solid #D8DDF5;
            border-radius: 15px;
            padding: 12px;
            background-color: #F8FAFF;
        }

        div[data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: #7565D8;
        }
        </style>
    """, unsafe_allow_html=True)

    st.title("📚 Explore Opportunities")

    st.subheader("🔎 Find Your Opportunity")

    search = st.text_input(
        "Search opportunities",
        placeholder="Search Python, AI, courses..."
    )

    col1, col2 = st.columns(2)

    with col1:
        category = st.selectbox(
            "Choose category",
            [
                "All",
                "Courses",
                "Certifications",
                "Student Programs",
                "Hackathons",
                "Tech Events",
                "Internships"
            ]
        )

    with col2:
        level = st.selectbox(
            "Choose level",
            ["All", "Beginner", "Intermediate", "Advanced", "Student", "All Levels"]
        )

    col3, col4 = st.columns(2)

    with col3:
        free_only = st.checkbox("Show only free opportunities")

    with col4:
        sort_by = st.selectbox(
            "Sort opportunities",
            ["Default", "A–Z", "Z–A"]
        )

    filtered = opportunities.copy()

    if category != "All":
        filtered = [
            item for item in filtered
            if item["category"] == category
        ]

    if level != "All":
        filtered = [
            item for item in filtered
            if item["level"] == level
        ]

    if free_only:
        filtered = [
            item for item in filtered
            if item["cost"] in ["Free", "Free for eligible students"]
        ]

    if search:
        filtered = [
            item for item in filtered
            if search.lower() in (
                item["title"] + " "
                + item["description"] + " "
                + item.get("skills", "")
            ).lower()
        ]

    if sort_by == "A–Z":
        filtered = sorted(
            filtered,
            key=lambda item: item["title"].lower()
        )

    elif sort_by == "Z–A":
        filtered = sorted(
            filtered,
            key=lambda item: item["title"].lower(),
            reverse=True
        )

    if not filtered:
        st.info("No matching opportunities found.")

    else:
        st.caption(f"Showing {len(filtered)} opportunities")

        columns = st.columns(2)

        for i, item in enumerate(filtered):
            with columns[i % 2]:
                with st.container(border=True):

                    st.markdown(
                        f"""
                        <div style="
                            background: linear-gradient(120deg, #1E1B4B, #4338CA, #7C3AED);
                            padding: 20px;
                            border-radius: 14px;
                            color: white;
                            margin-bottom: 16px;
                        ">
                            <p style="
                                font-size: 11px;
                                letter-spacing: 2px;
                                margin-bottom: 8px;
                                color: #DDD6FE;
                            ">
                                {item['category'].upper()}
                            </p>
                            <h3 style="
                                color: white;
                                margin: 0;
                                font-size: 21px;
                            ">
                                {item['title']}
                            </h3>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.write(item["description"])

                    st.markdown(
                        f"""
                        <div style="
                            display: flex;
                            gap: 10px;
                            flex-wrap: wrap;
                            margin: 15px 0;
                        ">
                            <span style="
                                background: #EDE9FE;
                                color: #4C1D95;
                                padding: 6px 12px;
                                border-radius: 20px;
                                font-size: 12px;
                            ">
                                📚 {item['level']}
                            </span>
                            <span style="
                                background: #DCFCE7;
                                color: #166534;
                                padding: 6px 12px;
                                border-radius: 20px;
                                font-size: 12px;
                            ">
                                💰 {item['cost']}
                            </span>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.divider()

                    st.markdown("#### 🎯 Eligibility")
                    st.write(item.get("eligibility", "Not specified"))

                    st.markdown("#### 🛠️ Skills You'll Learn")
                    st.write(item.get("skills", "Not specified"))

                    st.markdown("#### 🚀 Learning Outcome")
                    st.write(item.get("outcome", "Not specified"))
                    st.markdown("#### 📅 Deadline & Status")
                    st.write(
                        "**Deadline:** " +
                        item.get("deadline", "Not specified")
                    )
                    st.write(
                        "**Status:** " +
                        item.get("status", "Not specified")
                    )

                    st.divider()

                    col1, col2 = st.columns(2)

                    with col1:
                        if st.button(
                            "⭐ Save",
                            key=f"save_{i}",
                            use_container_width=True
                        ):
                            if item["title"] not in st.session_state.saved:
                                st.session_state.saved.append(item["title"])

                                if "recent_activity" not in st.session_state:
                                    st.session_state.recent_activity = []

                                st.session_state.recent_activity.append(
                                    "⭐ Saved opportunity: " + item["title"]
                                )

                                save_data()
                                st.success("Opportunity saved!")
                            else:
                                st.info("Already saved!")

                    with col2:
                        st.link_button(
                            "🌐 Visit Website",
                            item["link"],
                            use_container_width=True
                        )


# ---------- SAVED OPPORTUNITIES ----------
elif page == "Saved Opportunities":

    st.title("⭐ My Saved Opportunities")
    st.caption("Your personal collection of learning and career opportunities.")

    st.divider()

    if not st.session_state.saved:
        st.info("You haven't saved any opportunities yet.")
        st.write("Visit Explore Opportunities and save something interesting!")

    else:
        st.success(f"You have saved {len(st.session_state.saved)} opportunities.")

        for name in st.session_state.saved:

            item = next(
                (op for op in opportunities if op["title"] == name),
                None
            )

            with st.container(border=True):

                st.subheader("⭐ " + name)

                if item:
                    st.write(item.get("description", "No description available."))

                    col1, col2 = st.columns(2)

                    with col1:
                        st.caption("📚 Category")
                        st.write(item.get("category", "Not specified"))

                    with col2:
                        st.caption("💰 Cost")
                        st.write(item.get("cost", "Not specified"))

                    st.divider()

                    col1, col2 = st.columns(2)

                    with col1:
                        st.link_button(
                            "🌐 Visit Website",
                            item["link"],
                            use_container_width=True
                        )

                    with col2:
                        if st.button(
                            "🗑️ Remove",
                            key="remove_" + name,
                            use_container_width=True
                        ):
                            st.session_state.saved.remove(name)
                            save_data()
                            st.rerun()

                else:
                    st.caption("Opportunity details are unavailable.")

                    if st.button("🗑️ Remove", key="remove_" + name):
                        st.session_state.saved.remove(name)
                        save_data()
                        st.rerun()


# ---------- AI ROADMAP ----------
elif page == "AI Roadmap":

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #172554, #4338CA, #7C3AED);
            padding: 30px;
            border-radius: 18px;
            color: white;
            margin-bottom: 25px;
        ">
            <h1>🤖 Your Personal Learning Roadmap</h1>
            <p>Set your goal. Follow your path. Build your future.</p>
        </div>
    """, unsafe_allow_html=True)

    st.subheader("🎯 Set Your Learning Goal")
    st.write("Tell us what skill or technology you want to learn.")

    goal = st.text_input(
        "What do you want to learn?",
        placeholder="Example: Python, Web Development, Data Science"
    )

    level = st.selectbox(
        "Your current level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("🚀 Generate My Roadmap"):
        if not goal.strip():
            st.warning("Please enter a learning goal.")
        else:
            st.session_state.roadmap_goal = goal.strip()
            st.session_state.roadmap_level = level

    if "roadmap_goal" in st.session_state:

        st.divider()

        st.subheader(
            f"🗺️ Your Roadmap: {st.session_state.roadmap_goal}"
        )

        st.write(
            f"**Current level:** {st.session_state.roadmap_level}"
        )

    
     
        goal_lower = st.session_state.roadmap_goal.lower()

        if "ui/ux" in goal_lower or "design" in goal_lower or "figma" in goal_lower:
            roadmap = [
                "Learn UI/UX design fundamentals and design thinking",
                "Study colour theory, typography and visual hierarchy",
                "Learn Figma basics and explore its design tools",
                "Create wireframes for a mobile application",
                "Design interactive prototypes and test usability",
                "Build a complete UI/UX portfolio with case studies"
            ]

        elif "python" in goal_lower:
            roadmap = [
                "Learn Python syntax, variables and data types",
                "Understand conditions, loops and operators",
                "Practise functions, lists and dictionaries",
                "Learn file handling and error handling",
                "Build a practical Python project",
                "Publish your project and document it in GitHub"
            ]

        elif "web" in goal_lower:
            roadmap = [
                "Learn how websites work and HTML fundamentals",
                "Study CSS, layouts and responsive design",
                "Learn JavaScript fundamentals",
                "Build interactive web pages",
                "Create a complete responsive website",
                "Publish your website and add it to your portfolio"
            ]

        elif "data science" in goal_lower or "data analytics" in goal_lower:
            roadmap = [
                "Understand data analysis and basic statistics",
                "Learn Python fundamentals for data analysis",
                "Practise NumPy and Pandas",
                "Learn data visualisation with charts",
                "Analyse a real-world dataset",
                "Publish a data analysis project in your portfolio"
            ]

        elif "cyber" in goal_lower:
            roadmap = [
                "Learn computer networks and internet fundamentals",
                "Understand operating systems and Linux basics",
                "Study cybersecurity principles and terminology",
                "Explore safe security and privacy practices",
                "Complete beginner-friendly defensive security labs",
                "Document your learning and build a portfolio"
            ]

        else:
            roadmap = [
                "Understand the fundamentals of your chosen subject",
                "Learn the essential concepts and terminology",
                "Practise with beginner-friendly exercises",
                "Build your first practical project",
                "Improve your skills through a larger project",
                "Create a portfolio and showcase your work"
            ]


        st.markdown("### 📍 Your Learning Milestones")

        for index, task in enumerate(roadmap, start=1):
            with st.container(border=True):
                st.markdown(f"#### Step {index}")
                
                is_completed = task in st.session_state.roadmap_completed

                checked = st.checkbox(
                    task,
                    value=is_completed,
                    key=f"roadmap_{st.session_state.roadmap_goal}_{index}"
                )

             
                if checked and not is_completed:
                    st.session_state.roadmap_completed.append(task)

                    st.session_state.recent_activity.append(
                        "🗺️ Completed roadmap milestone: " + task
                    )

                    st.session_state.recent_activity = st.session_state.recent_activity[-20:]
                    save_data()
                    st.rerun()

                elif not checked and is_completed:
                    st.session_state.roadmap_completed.remove(task)
                    save_data()
                    st.rerun()


        completed_count = sum(
            task in st.session_state.roadmap_completed
            for task in roadmap
        )

        progress = completed_count / len(roadmap)

        st.progress(progress)

        st.caption(
            f"{completed_count} of {len(roadmap)} milestones completed"
        )

        st.caption(
            "This is a rule-based starter roadmap. "
            "AI API integration can be added later."
        )



# ---------- MY PROGRESS ----------
elif page == "My Progress":

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #172554, #4338CA, #7C3AED);
            padding: 30px;
            border-radius: 18px;
            color: white;
            margin-bottom: 25px;
        ">
            <h1>📈 My Learning Progress</h1>
            <p>Small steps every day lead to big achievements.</p>
        </div>
    """, unsafe_allow_html=True)

    tasks = [
        "Learn the fundamentals",
        "Practise important concepts",
        "Complete exercises",
        "Build a beginner project",
        "Build a portfolio"
    ]

    roadmap_tasks = [
        "Understand the fundamentals",
        "Learn important concepts",
        "Practise with small exercises",
        "Build a beginner project",
        "Build an advanced project",
        "Create a portfolio and showcase your work"
    ]

    total = len(tasks)
    done = sum(
        task in st.session_state.completed
        for task in tasks
    )

    roadmap_total = len(roadmap_tasks)
    roadmap_done = sum(
        task in st.session_state.roadmap_completed
        for task in roadmap_tasks
    )

    overall_total = total + roadmap_total
    overall_done = done + roadmap_done
    overall_progress = overall_done / overall_total

    st.subheader("🎯 Your Progress Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📋 Tasks Completed", f"{done}/{total}")

    with col2:
        st.metric("⏳ Tasks Remaining", total - done)

    with col3:
        st.metric("🗺️ Roadmap Milestones", f"{roadmap_done}/{roadmap_total}")

    with col4:
        st.metric("🏆 Overall Progress", f"{int(overall_progress * 100)}%")

    st.markdown("### 🌟 Overall Learning Journey")
    st.progress(overall_progress)

    st.caption(
        f"You have completed {overall_done} out of "
        f"{overall_total} learning activities."
    )

    st.divider()

    st.subheader("📚 Task Progress")
    task_progress = done / total
    st.progress(task_progress)
    st.caption(f"{done} of {total} tasks completed")

    st.subheader("🤖 Roadmap Progress")
    roadmap_progress = roadmap_done / roadmap_total
    st.progress(roadmap_progress)
    st.caption(
        f"{roadmap_done} of {roadmap_total} milestones completed"
    )

    st.divider()

    st.subheader("📋 Your Learning Checklist")

    for task in tasks:
        checked = task in st.session_state.completed

        new_checked = st.checkbox(
            task,
            value=checked,
            key="task_" + task
        )

       
        if new_checked and not checked:
            st.session_state.completed.append(task)

            st.session_state.recent_activity.append(
                "✅ Completed learning task: " + task
            )

            st.session_state.recent_activity = st.session_state.recent_activity[-20:]
            save_data()

        elif not new_checked and checked:
            st.session_state.completed.remove(task)
            save_data()


    st.divider()

    st.subheader("🏆 Your Achievements")

    if overall_done == overall_total:
        st.success("🎉 Outstanding! You completed all your learning activities.")

    elif overall_done >= 5:
        st.success("🌟 Great work! You are building consistent learning progress.")

    elif overall_done > 0:
        st.info("🚀 Every completed activity brings you one step forward.")

    else:
        st.caption("Your achievements will appear here as you complete activities.")

# ---------- STUDENT PROFILE ----------
elif page == "Student Profile":

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #111827, #312E81, #7C3AED);
            padding: 35px;
            border-radius: 20px;
            color: white;
            margin-bottom: 25px;
        ">
            <p style="letter-spacing: 3px; font-size: 12px;">
                YOUR STUDENT IDENTITY
            </p>
            <h1>👩‍🎓 Student Profile</h1>
            <h3>Build your identity. Shape your future.</h3>
            <p>Showcase your education, interests and career ambitions.</p>
        </div>
    """, unsafe_allow_html=True)

    saved_profile = st.session_state.get("profile", {})

    st.subheader("📝 Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Student Name", key="profile_name")

        branch = st.selectbox(
            "Engineering Branch",
            [
                "Computer Engineering",
                "Information Technology",
                "Mechanical Engineering",
                "Civil Engineering",
                "Other"
            ],
            key="profile_branch"
        )

    with col2:
        year = st.selectbox(
            "Year of Study",
            ["First Year", "Second Year", "Third Year", "Fourth Year"],
            key="profile_year"
        )

        st.text_input(
            "Platform",
            value="OpportunityHub",
            disabled=True
        )

    st.divider()

    st.subheader("🎯 Your Interests")

    domains = st.multiselect(
        "Choose your interested domains",
        [
            "Artificial Intelligence",
            "Web Development",
            "Data Science",
            "Data Analytics",
            "Cyber Security",
            "Cloud Computing",
            "UI/UX Design",
            "Software Development"
        ],
        key="profile_domains"
    )

    interests = st.text_area(
        "Other Learning Interests",
        key="profile_interests",
        placeholder="Write about the skills you want to learn..."
    )

    completed_fields = sum([
        bool(name.strip()),
        bool(domains),
        bool(interests.strip())
    ])

    completion = int((completed_fields / 3) * 100)

    st.divider()

    st.subheader("📊 Profile Completion")

    st.progress(completion / 100)
    st.write(f"**{completion}% Completed**")

    if st.button("💾 Save My Profile", use_container_width=True):

        st.session_state.profile = {
            "name": name,
            "branch": branch,
            "year": year,
            "domains": domains,
            "interests": interests
        }

        st.success("Your profile has been saved!")
        save_data()

    if "profile" in st.session_state:

        profile = st.session_state.profile

        st.divider()
        st.subheader("🌟 Your Student Profile Card")

        with st.container(border=True):

            st.markdown(
                f"""
                <div style="
                    background: linear-gradient(120deg, #312E81, #6366F1);
                    padding: 25px;
                    border-radius: 16px;
                    color: white;
                    text-align: center;
                ">
                    <h1>👩‍🎓</h1>
                   <h2>{profile.get('name', '') or 'Student Name'}</h2>
                   <p>{profile.get('branch', 'Branch not added')} | {profile.get('year', 'Year not added')}</p>
                    <p>OpportunityHub Student</p>
                </div>
                """,
                unsafe_allow_html=True
          )

            st.markdown("#### 🎯 Interested Domains")

            if profile.get("domains", []):
                for domain in profile.get("domains", []):
                    st.write(f"✨ {domain}")
            else:
                st.caption("No domains selected yet.")

            st.markdown("#### 💡 Learning Interests")
            st.write(profile.get("interests", "") or "Not added yet.")

            st.caption(f"Profile completion: {completion}%")

# ---------- FOOTER ----------
st.sidebar.divider()
st.sidebar.caption("OpportunityHub | Student Edition")
