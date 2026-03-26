import streamlit as st

def show_sidebar():

    # ✅ GLOBAL CSS
    st.markdown("""
        <style>
        /* Hide default Streamlit sidebar navigation */
        [data-testid="stSidebarNav"] {
            display: none;
        }

        /* Sidebar background */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0e1117, #111827);
        }

        /* ✅ FIXED LOGOUT BUTTON STYLE */
        section[data-testid="stSidebar"] div.stButton > button {
            width: 90%;
            margin: 10px;
            padding: 10px 15px;
            border-radius: 10px;
            background: rgba(255,255,255,0.08) !important;
            color: white !important;
            border: none !important;
            text-align: left;
            font-size: 15px;
            transition: 0.3s;
        }

        /* Hover */
        section[data-testid="stSidebar"] div.stButton > button:hover {
            background: rgba(255,255,255,0.15) !important;
        }

        /* Remove blue focus */
        section[data-testid="stSidebar"] div.stButton > button:focus {
            outline: none !important;
            box-shadow: none !important;
        }

        /* Fix logout at bottom */
        .logout-container {
            position: fixed;
            bottom: 20px;
            left: 20px;
            width: 200px;
        }
        </style>
    """, unsafe_allow_html=True)


    # ✅ Navigation Links
    st.sidebar.page_link("App.py", label="App")
    st.sidebar.page_link("pages/About.py", label="About")
    st.sidebar.page_link("pages/Dashboard.py", label="Dashboard")
    st.sidebar.page_link("pages/Data_acquisition.py", label="Data Acquisition")
    st.sidebar.page_link("pages/Data_Processing.py", label="Data Processing")
    st.sidebar.page_link("pages/Risk_Classification.py", label="Risk Classification")
    st.sidebar.page_link("pages/Visualization_data.py", label="Visualization Dashboard")


    # ✅ Logout Button
    st.sidebar.markdown('<div class="logout-container">', unsafe_allow_html=True)

    if st.sidebar.button("Logout", key="logout_btn"):
        st.session_state.clear()
        st.switch_page("app.py")

    st.sidebar.markdown('</div>', unsafe_allow_html=True)