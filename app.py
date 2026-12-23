
import streamlit as st

from research_agent import run_research


# ----------------------------------
# Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide"
)


# ----------------------------------
# Application Header
# ----------------------------------

st.title("🔬 AI Research Agent")

st.markdown(
    """
    ### Your personal AI research assistant

    Enter any research topic and let our AI agent
    search the internet, analyze information, and
    generate a comprehensive research report.
    """
)

st.divider()


# ----------------------------------
# API Key Configuration
# ----------------------------------

try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]

except Exception:
    st.error(
        "Groq API key is missing. "
        "Please configure it in Streamlit Secrets."
    )
    st.stop()


# ----------------------------------
# Research Topic Input
# ----------------------------------

topic = st.text_area(
    "Enter your research topic",

    placeholder=(
        "Example: The Impact of Artificial "
        "Intelligence on Healthcare"
    ),

    height=120
)


# ----------------------------------
# Generate Research Report
# ----------------------------------

if st.button(
    "Generate Research Report",
    type="primary",
    use_container_width=True
):

    if not topic.strip():

        st.warning(
            "Please enter a research topic first."
        )

    else:

        with st.spinner(
            "Our AI Research Agent is researching your topic. "
            "Please wait..."
        ):

            try:

                report = run_research(
                    topic=topic.strip(),
                    api_key=GROQ_API_KEY
                )

                st.session_state["research_report"] = report
                st.session_state["research_topic"] = topic.strip()

            except Exception as error:

                st.error(
                    f"Something went wrong: {str(error)}"
                )


# ----------------------------------
# Display Research Report
# ----------------------------------

if "research_report" in st.session_state:

    st.divider()

    st.subheader("📄 Generated Research Report")

    st.markdown(
        st.session_state["research_report"]
    )

    st.divider()

    st.download_button(
        label="⬇️ Download Research Report",

        data=st.session_state["research_report"],

        file_name="research_report.md",

        mime="text/markdown",

        use_container_width=True
    )

st.caption(
    "Powered by CrewAI, Groq, GPT-OSS-120B, and DuckDuckGo."
)
