import streamlit as st
import os
from dotenv import load_dotenv

# Import utilities and prompts
import utils
import prompts

# Page configuration for a professional medical theme
st.set_page_config(
    page_title="MedAssist AI - Personal Health Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for rich aesthetics and medical theme
st.markdown("""
<style>
    /* Primary Colors & Typography */
    :root {
        --primary-color: #008080;
        --secondary-color: #e0f2f1;
        --accent-color: #00bfa5;
    }
    
    .stApp {
        background-color: #f7f9f9;
    }
    
    /* Headers styling */
    .title-text {
        font-family: 'Inter', sans-serif;
        color: #004d40;
        font-weight: 800;
        font-size: 2.8rem;
        margin-bottom: 5px;
    }
    
    .subtitle-text {
        font-family: 'Inter', sans-serif;
        color: #00796b;
        font-weight: 400;
        font-size: 1.2rem;
        margin-bottom: 25px;
    }
    
    /* Emergency Message Styling */
    .emergency-alert {
        background-color: #ffebee;
        border: 2px solid #c62828;
        border-radius: 8px;
        padding: 20px;
        color: #b71c1c;
        font-weight: bold;
        font-size: 1.2rem;
        text-align: center;
        margin: 20px 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* Card Container */
    .feature-card {
        background-color: white;
        border-radius: 12px;
        padding: 25px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        border-top: 5px solid #008080;
        margin-bottom: 20px;
    }
    
    /* Disclaimer Container */
    .disclaimer-container {
        background-color: #fff3e0;
        border-left: 5px solid #ff9800;
        border-radius: 4px;
        padding: 15px;
        margin-bottom: 25px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State Variables
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "custom_api_key" not in st.session_state:
    st.session_state.custom_api_key = ""

# Sidebar Section
with st.sidebar:
    st.image("https://img.icons8.com/illustrations/external-flaticons-lineal-color-flat-icons/128/external-medical-assistant-healthy-lifestyle-flaticons-lineal-color-flat-icons.png", width=90)
    st.markdown("<h2 style='color:#004d40; margin-top:0;'>MedAssist AI</h2>", unsafe_allow_html=True)
    st.markdown("Your educational wellness and health informational companion.")
    st.divider()

    # User Profile (Conversation Memory)
    st.markdown("### 👤 User Profile")
    user_name_input = st.text_input(
        "Enter your name to personalize chat:",
        value=st.session_state.user_name,
        placeholder="e.g., Jane Doe"
    )
    if user_name_input != st.session_state.user_name:
        st.session_state.user_name = user_name_input
        # Greet user if name is newly added or changed
        if user_name_input.strip() and not st.session_state.chat_history:
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": f"Hello {user_name_input.strip()}! I am MedAssist AI. How can I help you today?"
            })

    # API Configuration
    st.markdown("### 🔑 API Configuration")
    api_key_status = "Configured via .env" if utils.is_api_configured() else "Not Configured"
    
    if not utils.is_api_configured():
        st.info("API Key missing in environment. Enter one below to run the app:")
        custom_key = st.text_input("Gemini API Key:", type="password", value=st.session_state.custom_api_key)
        if custom_key:
            st.session_state.custom_api_key = custom_key
            st.success("API Key applied for this session!")
    else:
        st.success("🤖 Gemini API is active.")

    st.divider()

    # Navigation Menu
    st.markdown("### 🧭 Navigation")
    app_mode = st.radio(
        "Choose a feature:",
        [
            "🏠 Home Dashboard",
            "🔍 Symptom Checker",
            "⚖️ BMI Calculator",
            "💊 Medicine Information",
            "🥗 Lifestyle Coach",
            "💬 AI Chatbot"
        ]
    )

    st.divider()
    # Continuous Display of Disclaimer in Sidebar
    st.markdown("#### 🚨 Notice")
    st.caption("This tool is for educational use only and does not constitute medical advice.")

# Define active API key
active_key = utils.get_api_key(st.session_state.custom_api_key)

# Global Emergency Banner Check across input triggers
def display_emergency_alert():
    st.markdown(
        """
        <div class="emergency-alert">
            🚨 Critical Warning: This may be a medical emergency. <br>
            Call your local emergency services (like 911) or visit the nearest hospital immediately.
        </div>
        """, 
        unsafe_allow_html=True
    )

# --- HOME DASHBOARD ---
if app_mode == "🏠 Home Dashboard":
    st.markdown('<div class="title-text">🩺 MedAssist AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle-text">Empowering you with health literacy and lifestyle choices.</div>', unsafe_allow_html=True)
    
    # Global Disclaimer banner on top of dashboard
    st.markdown(f'<div class="disclaimer-container">{prompts.GLOBAL_DISCLAIMER}</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="feature-card">
            <h3>Welcome {st.session_state.user_name if st.session_state.user_name else 'Guest'}!</h3>
            <p>MedAssist AI is built to provide interactive features for understanding health parameters and concepts:</p>
            <ul>
                <li><b>Symptom Checker:</b> Analyze symptoms to learn about potential conditions.</li>
                <li><b>BMI Calculator:</b> Find your body mass index and get tailored health advice.</li>
                <li><b>Medicine Information:</b> Lookup uses, side effects, and precautions of common drugs.</li>
                <li><b>Lifestyle Coach:</b> Receive personalized tips for exercise, nutrition, and wellness.</li>
                <li><b>AI Chatbot:</b> Have natural health conversations with continuous memory.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>⚠️ Important Guidelines</h3>
            <p>Please remember:</p>
            <ul>
                <li><b>Educational Only:</b> This app should NOT be used for self-diagnosis or self-treatment.</li>
                <li><b>Always consult a doctor:</b> If you feel unwell, please schedule a visit with a medical professional.</li>
                <li><b>Emergency Info:</b> If you experience severe symptoms like chest pain, breathing difficulties, or heavy bleeding, go to the nearest emergency room immediately.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# --- SYMPTOM CHECKER ---
elif app_mode == "🔍 Symptom Checker":
    st.markdown('<div class="title-text">🔍 Symptom Checker</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle-text">Explore potential health conditions based on symptoms.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="disclaimer-container">{prompts.GLOBAL_DISCLAIMER}</div>', unsafe_allow_html=True)
    
    symptoms_input = st.text_area(
        "Describe your symptoms in detail:",
        placeholder="e.g., I have had a mild headache and a runny nose for two days.",
        help="Please list all physical symptoms you are currently feeling."
    )
    
    if st.button("Analyze Symptoms", type="primary"):
        if not symptoms_input.strip():
            st.warning("Please enter your symptoms to analyze.")
        else:
            # Check for emergency phrases immediately
            if utils.check_for_emergencies(symptoms_input):
                display_emergency_alert()
            else:
                if not active_key:
                    st.error("Please configure your Gemini API key in the sidebar first.")
                else:
                    with st.spinner("Analyzing symptoms... Please wait."):
                        analysis = utils.generate_response(
                            system_prompt=prompts.SYMPTOM_CHECKER_SYSTEM_PROMPT,
                            user_prompt=symptoms_input,
                            api_key=active_key
                        )
                        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
                        st.markdown("### 📋 Analysis Results")
                        st.markdown(analysis)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        st.info("💡 **Recommendation:** Share this summary with your doctor to guide your discussion.")

# --- BMI CALCULATOR ---
elif app_mode == "⚖️ BMI Calculator":
    st.markdown('<div class="title-text">⚖️ BMI Calculator</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle-text">Calculate your Body Mass Index (BMI) and get healthy suggestions.</div>', unsafe_allow_html=True)
    
    # Unit System Selection
    unit_system = st.radio("Select unit system:", ["Metric (kg / cm)", "Imperial (lbs / ft-in)"])
    
    height_m = 0.0
    weight_kg = 0.0
    
    if unit_system == "Metric (kg / cm)":
        col1, col2 = st.columns(2)
        with col1:
            weight = st.number_input("Weight (kg):", min_value=1.0, max_value=300.0, value=70.0, step=0.1)
        with col2:
            height = st.number_input("Height (cm):", min_value=30.0, max_value=250.0, value=170.0, step=0.1)
        
        weight_kg = weight
        height_m = height / 100.0
    else:
        col1, col2 = st.columns(2)
        with col1:
            weight_lbs = st.number_input("Weight (lbs):", min_value=1.0, max_value=660.0, value=154.0, step=0.1)
        with col2:
            col_ft, col_in = st.columns(2)
            with col_ft:
                height_ft = st.number_input("Height (ft):", min_value=1, max_value=8, value=5, step=1)
            with col_in:
                height_in = st.number_input("Height (in):", min_value=0, max_value=11, value=7, step=1)
        
        weight_kg = weight_lbs * 0.45359237
        total_inches = (height_ft * 12) + height_in
        height_m = total_inches * 0.0254

    if st.button("Calculate BMI", type="primary"):
        if height_m <= 0:
            st.error("Height must be greater than zero.")
        else:
            bmi = weight_kg / (height_m ** 2)
            st.markdown("### 📊 Your Results")
            
            # Determine Category
            if bmi < 18.5:
                category = "Underweight"
                color = "orange"
                icon = "🟡"
                tips = [
                    "Focus on nutrient-dense foods.",
                    "Eat more frequent meals.",
                    "Incorporate strength training to build muscle mass.",
                    "Consult a nutritionist to establish healthy weight-gain goals."
                ]
            elif 18.5 <= bmi < 25.0:
                category = "Normal"
                color = "green"
                icon = "🟢"
                tips = [
                    "Maintain your current balanced diet.",
                    "Keep up with a mix of cardio and strength training.",
                    "Stay well-hydrated daily.",
                    "Get 7-8 hours of sleep per night."
                ]
            elif 25.0 <= bmi < 30.0:
                category = "Overweight"
                color = "orange"
                icon = "🟡"
                tips = [
                    "Incorporate more fiber and whole foods into your meals.",
                    "Engage in at least 150 minutes of moderate exercise per week.",
                    "Practice portion control.",
                    "Reduce intake of added sugars and processed foods."
                ]
            else:
                category = "Obese"
                color = "red"
                icon = "🔴"
                tips = [
                    "Consult a primary healthcare provider to build a safe weight management plan.",
                    "Begin with low-impact exercises like walking or swimming.",
                    "Monitor portion sizes and maintain a food journal.",
                    "Prioritize physical activity and limit sedentary habits."
                ]
                
            # Display results beautifully
            st.markdown(f"""
            <div class="feature-card">
                <h4>Body Mass Index (BMI): <span style="font-size:1.8rem; color:#00796b;">{bmi:.2f}</span></h4>
                <h5>Category: <span style="color:{color}; font-size:1.3rem;">{icon} {category}</span></h5>
            </div>
            """, unsafe_allow_html=True)
            
            # Display Expandable Health Tips
            with st.expander(f"📋 Personalized Recommendations for {category} Category", expanded=True):
                for tip in tips:
                    st.write(f"- {tip}")
            
            st.caption("Note: BMI is a general screening indicator. It does not account for muscle mass, bone density, or overall body composition. Talk to a health professional for a comprehensive evaluation.")

# --- MEDICINE INFORMATION ---
elif app_mode == "💊 Medicine Information":
    st.markdown('<div class="title-text">💊 Medicine Information</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle-text">Learn about uses, side effects, and warnings of medications.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="disclaimer-container">{prompts.GLOBAL_DISCLAIMER}</div>', unsafe_allow_html=True)
    
    medicine_name = st.text_input(
        "Enter medicine name:",
        placeholder="e.g., Paracetamol, Metformin, Lisinopril",
        help="Type the generic or brand name of the drug you want information about."
    )
    
    if st.button("Search Medicine", type="primary"):
        if not medicine_name.strip():
            st.warning("Please enter a medicine name.")
        else:
            # Check for emergencies
            if utils.check_for_emergencies(medicine_name):
                display_emergency_alert()
            else:
                if not active_key:
                    st.error("Please configure your Gemini API key in the sidebar first.")
                else:
                    with st.spinner(f"Retrieving information for {medicine_name}..."):
                        med_info = utils.generate_response(
                            system_prompt=prompts.MEDICINE_INFO_SYSTEM_PROMPT,
                            user_prompt=f"Provide detailed information about the medicine: {medicine_name}",
                            api_key=active_key
                        )
                        st.markdown('<div class="feature-card">', unsafe_allow_html=True)
                        st.markdown(f"### 🧪 Drug Guide: {medicine_name.capitalize()}")
                        st.markdown(med_info)
                        st.markdown('</div>', unsafe_allow_html=True)

# --- LIFESTYLE COACH ---
elif app_mode == "🥗 Lifestyle Coach":
    st.markdown('<div class="title-text">🥗 Lifestyle Coach</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle-text">Get customized guidelines for daily healthy living.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="disclaimer-container">{prompts.GLOBAL_DISCLAIMER}</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        age_group = st.selectbox("Age Group:", ["Children (under 12)", "Teenagers (12-18)", "Adults (19-64)", "Seniors (65+)"])
        activity_level = st.selectbox("Daily Activity Level:", ["Sedentary (little to no exercise)", "Moderate (active most days)", "Highly Active (regular intensive training)"])
    with col2:
        health_goals = st.multiselect("Select Health Goals (Select all that apply):", ["Weight Management", "Build Muscle", "Improve Sleep", "Reduce Stress", "Increase Energy", "Better Hydration"])
        custom_input = st.text_input("Any specific medical dietary needs or restrictions? (Optional):", placeholder="e.g., vegetarian, lactose intolerant, low-sodium")
        
    if st.button("Generate Lifestyle Plan", type="primary"):
        # Check emergency keywords in custom input
        if utils.check_for_emergencies(custom_input):
            display_emergency_alert()
        else:
            if not active_key:
                st.error("Please configure your Gemini API key in the sidebar first.")
            else:
                with st.spinner("Generating custom health tips..."):
                    # Assemble user profile prompt
                    user_profile_desc = f"""
                    User Profile Details:
                    - Age Group: {age_group}
                    - Activity Level: {activity_level}
                    - Primary Goals: {', '.join(health_goals) if health_goals else 'General Well-being'}
                    - Dietary/Health restrictions: {custom_input if custom_input else 'None'}
                    """
                    
                    lifestyle_plan = utils.generate_response(
                        system_prompt=prompts.LIFESTYLE_TIPS_SYSTEM_PROMPT,
                        user_prompt=user_profile_desc,
                        api_key=active_key
                    )
                    
                    st.markdown('<div class="feature-card">', unsafe_allow_html=True)
                    st.markdown(f"### 🌿 Lifestyle Recommendations for {st.session_state.user_name if st.session_state.user_name else 'Guest'}")
                    st.markdown(lifestyle_plan)
                    st.markdown('</div>', unsafe_allow_html=True)

# --- AI CHATBOT ---
elif app_mode == "💬 AI Chatbot":
    st.markdown('<div class="title-text">💬 MedAssist Chatbot</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle-text">Ask general medical or wellness questions.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="disclaimer-container">{prompts.GLOBAL_DISCLAIMER}</div>', unsafe_allow_html=True)
    
    # Initialize welcoming chat message if history is empty
    user_display_name = st.session_state.user_name.strip() if st.session_state.user_name.strip() else "Guest"
    if not st.session_state.chat_history:
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": f"Hello {user_display_name}! I am MedAssist AI. How can I help you today? Ask me any general health questions."
        })
        
    # Display message history
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if user_message := st.chat_input("Type your message here..."):
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(user_message)
            
        # Append user message to history
        st.session_state.chat_history.append({"role": "user", "content": user_message})

        # Check user message for emergencies
        if utils.check_for_emergencies(user_message):
            with st.chat_message("assistant"):
                st.markdown(
                    """
                    🚨 **Critical Warning:** This may be a medical emergency. 
                    Please call your local emergency services (like 911) or visit the nearest hospital immediately.
                    """
                )
            st.session_state.chat_history.append({
                "role": "assistant", 
                "content": "🚨 **Critical Warning:** This may be a medical emergency. Call local emergency services immediately."
            })
        else:
            if not active_key:
                st.error("Please configure your Gemini API key in the sidebar first.")
            else:
                with st.spinner("Thinking..."):
                    # Assemble dynamic system prompt for memory context
                    chatbot_prompt = f"{prompts.CHATBOT_SYSTEM_PROMPT}\nThe user's name is '{user_display_name}'. Please address them by their name where appropriate and natural."
                    
                    assistant_response = utils.get_chatbot_history_response(
                        system_prompt=chatbot_prompt,
                        chat_history=st.session_state.chat_history[:-1], # History excluding the new user message
                        user_message=user_message,
                        api_key=active_key
                    )
                    
                    # Display assistant response in chat message container
                    with st.chat_message("assistant"):
                        st.markdown(assistant_response)
                        
                    # Append assistant response to history
                    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})
                    st.rerun()
