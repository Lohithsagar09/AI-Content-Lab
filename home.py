import streamlit as st
def show():
    st.markdown(f"""
    <style>
    .stApp {{
        background-size: cover !important;
    }}
    .main .block-container {{
        padding-top: 0rem !important;
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
    }}
    .centered-custom {{
        display: flex;
        flex-direction: column;
        align-items: center;
        margin-top: 10px !important;
        background: rgba(25, 35, 48, 0.62);
        border-radius: 18px;
        padding: 28px 34px 20px 34px;
        box-shadow: 0 8px 48px rgba(0, 0, 0, 0.12);
        max-width: 700px;
        margin-left: auto;
        margin-right: auto;
    }}
    .big-icon {{
        font-size: 78px !important;
        margin-bottom: 0px;
        color: #58aaff;
        filter: drop-shadow(0 2px 7px rgba(34, 42, 51, 0.25));
    }}
    .cta-btn {{
        background-color: #1862af !important;
        color: white !important;
        font-size: 1.18rem !important;
        border-radius: 8px;
        padding: 14px 50px !important;
        font-weight: bold;
        margin: 20px 0 18px 0;
        box-shadow: 0 3px 12px rgba(31, 119, 180, 0.15);
        border: none !important;
        text-align: center;
        cursor: pointer;
        outline: none;
        transition: background 0.25s;
        text-decoration: none !important;
        display: inline-block;
    }}
    .cta-btn:hover {{
        background-color: #0e3a5b !important;
        color: #fff !important;
    }}
    .feature {{
        background: rgba(255, 255, 255, 0.13);
        border-radius: 9px;
        padding: 14px 22px;
        margin-bottom: 16px;
        box-shadow: 0 2px 4px rgba(227, 228, 230, 0.12);
        backdrop-filter: blur(4px);
        color: #f2f6fc !important;
    }}
    h1, h4, p {{
        color: #fafbfc !important;
    }}
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="centered-custom">
        <div class="big-icon">🤖</div>
        <h1 style="margin-bottom:8px;margin-top:2px; letter-spacing:1.5px;">AI Content Lab</h1>
        <h4 style="font-weight:400; margin-top:-8px; margin-bottom:18px;">
            Your All-in-One Intelligent Content Toolkit
        </h4>
        <a href="#" class="cta-btn">🔐 Log in to Get Started</a>
        <div style="margin-top:24px; margin-bottom:14px;">
            <div class="feature">
                <b>🔍 Upload & Summarize</b><br>
                Instantly extract summaries from docs, PDFs, and presentations.
            </div>
            <div class="feature">
                <b>✍️ Generate Content</b><br>
                Create stories, poems, reports, and code with one click.
            </div>
            <div class="feature">
                <b>📝 Intelligent History & Feedback</b><br>
                Access past prompts and provide feedback—your lab gets smarter as you use it.
            </div>
            <div class="feature">
                <b>🔒 Secure & Personalized</b><br>
                Sign up to protect your data and get a personalized experience.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="
        background: rgba(22,28,38,0.78);
        border-radius: 13px;
        padding: 28px 26px 18px 26px;
        margin: 35px auto 18px auto;
        max-width: 690px;
        color: #e2eafb;
        box-shadow: 0 2px 22px #242c3880;
        backdrop-filter: blur(2.5px);
        ">
        <hr style="margin: 12px 0 22px 0; border-top:1.5px solid #44547b22;">
        <h3 style="margin:0 0 13px 0;font-weight:600;letter-spacing:1px;color:#eef2fd;">How It Works:</h3>
        <ul style="margin-top:0; margin-left:18px;">
            <li><b>No account?</b> Click the login button above and select <b>Sign up</b>&mdash;it's free and fast.</li>
            <li><b>Returning user?</b> Log in to unlock all your content tools.</li>
            <li><b>Need help?</b> Contact <i>support@aicontentlab.com</i> .</li>
        </ul>
        <div style="text-align:center; color:#9fa8bc; margin-top:30px; font-size:0.97em;">
          &copy; 2025 AI Content Lab. All Rights Reserved.
        </div>
    </div>
    """, unsafe_allow_html=True)
