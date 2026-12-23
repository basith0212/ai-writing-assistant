import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Writing Assistant",
    page_icon="✍️",
    layout="wide"
)

# Application title
st.title("✍️ AI Writing Assistant")
st.markdown(
    "Your AI-powered assistant for writing, improving, and summarizing text."
)

st.divider()

# Get API key
try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except Exception:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Initialize Groq client
def get_groq_client():

    if not GROQ_API_KEY:
        st.error("Groq API key not found. Please configure your API key.")
        st.stop()

    return Groq(api_key=GROQ_API_KEY)


# Generate AI response
def generate_response(prompt):

    try:
        client = get_groq_client()

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional AI writing assistant. "
                               "Provide accurate, clear, helpful, and well-formatted responses."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_completion_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as e:
        st.error(f"Error generating response: {str(e)}")
        return None


# Sidebar
st.sidebar.title("⚙️ Settings")
st.sidebar.info("Powered by Groq API and GPT-OSS 20B")

st.sidebar.markdown("---")
st.sidebar.markdown("### Available Features")
st.sidebar.write("📧 Email Generator")
st.sidebar.write("📝 Text Summarizer")
st.sidebar.write("✅ Grammar Corrector")
st.sidebar.write("🔄 Text Rewriter")

st.sidebar.markdown("---")
st.sidebar.caption("AI Writing Assistant | Built with Streamlit")


# Feature tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📧 Email Generator",
    "📝 Text Summarizer",
    "✅ Grammar Corrector",
    "🔄 Text Rewriter"
])


# Email Generator
with tab1:

    st.header("📧 AI Email Generator")

    email_type = st.selectbox(
        "Select Email Type",
        [
            "Professional Email",
            "Job Application Email",
            "Leave Request Email",
            "Follow-up Email"
        ]
    )

    recipient = st.text_input("Recipient (Optional)")

    email_details = st.text_area(
        "Describe what your email should contain",
        placeholder="Example: I want to apply for a Python Developer position...",
        height=150
    )

    if st.button("Generate Email", key="email_button"):

        if not email_details.strip():
            st.warning("Please enter the email details.")

        else:
            prompt = f"""
            Write a complete {email_type}.

            Recipient: {recipient if recipient else 'Not specified'}

            Requirements:
            {email_details}

            Use a professional tone.
            Include an appropriate subject and email body.
            Do not invent personal details.
            """

            with st.spinner("Generating your email..."):
                result = generate_response(prompt)

            if result:
                st.success("Email generated successfully!")
                st.text_area(
                    "Generated Email",
                    value=result,
                    height=350
                )


# Text Summarizer
with tab2:

    st.header("📝 AI Text Summarizer")

    summary_type = st.selectbox(
        "Select Summary Type",
        [
            "Short Summary",
            "Detailed Summary",
            "Key Points"
        ]
    )

    input_text = st.text_area(
        "Enter text to summarize",
        placeholder="Paste your paragraph or article here...",
        height=250
    )

    if st.button("Summarize Text", key="summary_button"):

        if not input_text.strip():
            st.warning("Please enter some text.")

        else:
            prompt = f"""
            Summarize the following text.

            Summary Type: {summary_type}

            Text:
            {input_text}

            Preserve the important information.
            Do not introduce information that is not in the original text.
            """

            with st.spinner("Summarizing your text..."):
                result = generate_response(prompt)

            if result:
                st.success("Summary generated successfully!")
                st.text_area(
                    "Generated Summary",
                    value=result,
                    height=300
                )


# Grammar Corrector
with tab3:

    st.header("✅ AI Grammar Corrector")

    grammar_type = st.selectbox(
        "Select Correction Type",
        [
            "Grammar Correction",
            "Grammar and Punctuation",
            "Professional English"
        ]
    )

    grammar_text = st.text_area(
        "Enter your text",
        placeholder="Enter sentences that you want to correct...",
        height=200
    )

    if st.button("Correct Grammar", key="grammar_button"):

        if not grammar_text.strip():
            st.warning("Please enter some text.")

        else:
            prompt = f"""
            Correct the following text.

            Correction Type: {grammar_type}

            Original Text:
            {grammar_text}

            Provide:
            1. Corrected text.
            2. Brief explanation of important corrections.

            Preserve the original meaning.
            """

            with st.spinner("Correcting grammar..."):
                result = generate_response(prompt)

            if result:
                st.success("Grammar correction completed!")
                st.text_area(
                    "Corrected Text",
                    value=result,
                    height=300
                )


# Text Rewriter
with tab4:

    st.header("🔄 AI Text Rewriter")

    writing_style = st.selectbox(
        "Choose Writing Style",
        [
            "Professional",
            "Friendly",
            "Simple English",
            "Formal",
            "Creative"
        ]
    )

    rewrite_text = st.text_area(
        "Enter text to rewrite",
        placeholder="Enter the text you want to improve...",
        height=200
    )

    if st.button("Rewrite Text", key="rewrite_button"):

        if not rewrite_text.strip():
            st.warning("Please enter some text.")

        else:
            prompt = f"""
            Rewrite the following text.

            Writing Style: {writing_style}

            Original Text:
            {rewrite_text}

            Improve clarity, readability, and sentence structure.
            Preserve the original meaning.
            Return only the rewritten text.
            """

            with st.spinner("Rewriting your text..."):
                result = generate_response(prompt)

            if result:
                st.success("Text rewritten successfully!")
                st.text_area(
                    "Rewritten Text",
                    value=result,
                    height=300
                )


# Footer
st.divider()

st.markdown(
    "<center>Built with ❤️ using Python, Streamlit and Groq API</center>",
    unsafe_allow_html=True
)