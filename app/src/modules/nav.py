# Navigation module for ClubWorks application
# Handles sidebar links based on authenticated user roles

import streamlit as st


#### ------------------------ General ------------------------
def HomeNav():
    st.sidebar.page_link("Home.py", label="Home", icon="🏠")


def AboutPageNav():
    st.sidebar.page_link("pages/30_About.py", label="About", icon="🧠")


#### ------------------------ Club President/Executive Role ------------------------
def ClubPresidentNav():
    st.sidebar.page_link("pages/02_club_management.py", label="Club Management", icon="🖥️")
    st.sidebar.page_link("pages/02.1_create_event.py", label="Create Event", icon="🏢")
    st.sidebar.page_link("pages/make_request.py", label="Make Request", icon="📝")


#### ------------------------ Analyst Role ------------------------
def AnalystNav():
    st.sidebar.page_link("pages/07analysthome.py", label="Analyst Home", icon="📊")
    st.sidebar.page_link("pages/07analyst.py", label="Club Search", icon="🔍")
    st.sidebar.page_link("pages/07analystengagement.py", label="Engagement Tracker", icon="📈")


#### ------------------------ Student Role ------------------------
def StudentNav():
    st.sidebar.page_link("pages/14_Student_Profile.py", label="My Profile", icon="👤")
    st.sidebar.page_link("pages/01_Discover.py", label="Discover Clubs", icon="🔎")
    st.sidebar.page_link("pages/04_Apply.py", label="Apply", icon="📝")
    st.sidebar.page_link("pages/support_request.py", label="Support Request", icon="🆘")


#### ------------------------ Coordinator/Admin Role ------------------------
def CoordinatorNav():
    st.sidebar.page_link("pages/admin_dashboard.py", label="Admin Dashboard", icon="⚙️")
    st.sidebar.page_link("pages/system_health.py", label="System Health", icon="🩺")
    st.sidebar.page_link("pages/12_API_Test.py", label="API Test", icon="🛜")
    st.sidebar.page_link("pages/issue_tracker.py", label="Issue Tracker", icon="🐛")


# --------------------------------Links Function -----------------------------------------------
def SideBarLinks(show_home=True):
    """
    This function handles adding links to the sidebar of the app based upon the logged-in user's role,
    which was put in the streamlit session_state object when logging in.
    """

    # Add a logo to the sidebar always
    st.sidebar.image("assets/logo.png", width=150)

    # If there is no logged in user, redirect to the Home (Landing) page
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
        st.switch_page("Home.py")

    if show_home:
        # Show the Home page link (the landing page)
        HomeNav()

    # Show the other page navigators depending on the users' role.
    if st.session_state["authenticated"]:

        # Show Club President navigation if the user is an Executive
        if st.session_state["role"] == "Executive":
            ClubPresidentNav()

        # Show Analyst navigation if the user is an Analyst
        if st.session_state["role"] == "Analyst":
            AnalystNav()

        # Show Student navigation if the user is a Student
        if st.session_state["role"] == "Student":
            StudentNav()

        # Show Coordinator navigation if the user is a Coordinator
        if st.session_state["role"] == "Coordinator":
            CoordinatorNav()

    # Always show the About page at the bottom of the list of links
    AboutPageNav()

    if st.session_state["authenticated"]:
        # Always show a logout button if there is a logged in user
        if st.sidebar.button("Logout"):
            del st.session_state["role"]
            del st.session_state["authenticated"]
            st.switch_page("Home.py")
