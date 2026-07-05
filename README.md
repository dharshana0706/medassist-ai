# MedAssist AI - Personal Health & Wellness Assistant

MedAssist AI is a conversational, educational wellness and medical assistant web application powered by **Streamlit** and the **Google Gemini API** (using the `gemini-1.5-flash` model).

It provides users with tools to analyze symptoms, calculate and categorize BMI, lookup pharmaceutical drug descriptions, receive custom healthy lifestyle coaching plans, and engage in natural health discussions.

> [!WARNING]
> **Educational and Informational Use Only:** MedAssist AI is **NOT** a replacement for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for any medical concerns. In case of an emergency, call your local emergency services immediately.

---

## 🌟 Key Features

1. **Symptom Checker**
   - Describe current symptoms to identify potential conditions.
   - Shows illustrative confidence ranges (Low, Medium, High).
   - Recommends tailored questions to ask a doctor.

2. **BMI Calculator**
   - Supports both Metric (kg/cm) and Imperial (lbs/ft-in) inputs.
   - Computes Body Mass Index and categorizes it (Underweight, Normal, Overweight, Obese).
   - Displays category-specific lifestyle and wellness recommendations.

3. **Medicine Information**
   - Lookup common or generic prescription drugs.
   - Explains primary uses, common side effects, and critical warnings.
   - Displays clear warning signs for dangerous drug reactions.

4. **Healthy Lifestyle Coach**
   - Generates personalized lifestyle guides for users based on age group, physical activity levels, diet constraints, and health targets.
   - Categorizes recommendations into Exercise, Hydration, Nutrition, Sleep, and Stress Management.

5. **AI Chatbot with Memory**
   - Remembers the user's name throughout the session.
   - Delivers natural, empathetic health education responses.

6. **Real-time Emergency Interceptor**
   - Actively checks all inputs for red-flag emergency symptoms (such as chest pain, breathing difficulties, unconsciousness, severe bleeding, or stroke indications).
   - Instantly intercepts and displays a high-priority, red warning instructing the user to contact local emergency services immediately.

---

## 📁 Project Structure

```text
medassist-ai/
│
├── app.py              # Main Streamlit web application
├── utils.py            # Gemini API wrappers & Emergency detection engine
├── prompts.py          # AI system prompts and disclaimers
├── requirements.txt    # Application dependencies
└── .env.example        # Reference file for API key configurations
```

---

## 🛠️ Installation & Setup

Follow these steps to run the application locally on your Windows environment:

### Step 1: Clone or Copy the Code
Create a directory named `medassist-ai` and save all files in their designated paths.

### Step 2: Set Up Virtual Environment (Recommended)
Open your PowerShell or Command Prompt, navigate to the project directory, and create a virtual environment:
```powershell
python -m venv venv
```

Activate the virtual environment:
- **PowerShell:**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Command Prompt:**
  ```cmd
  .\venv\Scripts\activate.bat
  ```

### Step 3: Install Dependencies
Install all required libraries using the package manager:
```powershell
pip install -r requirements.txt
```

### Step 4: Configure API Credentials
1. Copy the `.env.example` file to create a new file named `.env`:
   ```powershell
   copy .env.example .env
   ```
2. Open `.env` in a text editor and enter your Gemini API Key from Google AI Studio:
   ```env
   GEMINI_API_KEY=AIzaSy...your_actual_key_here
   ```
   *Alternative: If you do not configure a `.env` file, the application allows entering the API Key securely inside the web sidebar during runtime.*

---

## 🚀 Running the Application

Launch the Streamlit dev server:
```powershell
streamlit run app.py
```
A web page will automatically load at [http://localhost:8501](http://localhost:8501) inside your browser.

---

## 📸 Screenshots Section

Once you run the app, you can capture screenshots of:
- **Home Dashboard:** App introduction, greeting, and medical warnings.
- **Symptom Analysis:** Detailed condition explanations.
- **BMI Dashboard:** Category gauges and interactive slide inputs.
- **AI Consultation Chat:** Live chat history addressing you by your name.

---

## ⚖️ License & Disclaimer
This software is provided "as is", for educational and study purposes. It is **NOT** clinically validated or intended to diagnose patients in clinical workflows.
