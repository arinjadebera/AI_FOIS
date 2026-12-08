import streamlit as st


pages = {
    "Workspace": [
        st.Page(
            "pages/1_Home.py",
            title="Home",
            icon="🏠",
            default=True,
        ),
        st.Page(
            "pages/2_Upload_Documents.py",
            title="Upload Documents",
            icon="📄",
        ),
        st.Page(
            "pages/3_Ask_AI.py",
            title="Ask AI",
            icon="💬",
        ),
        st.Page(
            "pages/4_Failure_Analysis.py",
            title="Failure Analysis",
            icon="🔍",
        ),
        st.Page(
            "pages/5_Maintenance_Advisor.py",
            title="Maintenance Advisor",
            icon="🛠️",
        ),
        st.Page(
            "pages/6_Engineering_Reports.py",
            title="Engineering Reports",
            icon="📊",
        ),
        st.Page(
            "pages/7_History.py",
            title="History",
            icon="🕘",
        ),
        st.Page(
            "pages/8_About.py",
            title="About",
            icon="ℹ️",
        ),
    ]
}

navigation = st.navigation(
    pages,
    position="sidebar",
)
navigation.run()