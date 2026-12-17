import os
import streamlit as st
from PIL import Image
from google import genai

st.set_page_config(page_title="LabGuard AI", page_icon="🧪", layout="wide")

st.title("🧪 LabGuard AI — Chemical Safety & Reactivity Checker")
st.caption("Instant lab hazard detection, chemical compatibility checks, and PPE recommendations.")

with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input(
        "Gemini API Key (Optional for Demo)",
        type="password",
        value=os.getenv("GEMINI_API_KEY", ""),
        help="Leave blank to use built-in preset safety scenarios."
    )
    st.info("Tip: Test preset scenarios below or enter your Gemini API key for custom chemicals and bottle label photos.")

OFFLINE_DB = {
    ("Sodium Hypochlorite (Bleach)", "Ammonia"): {
        "risk": "DANGER — TOXIC GAS RELEASE",
        "color": "error",
        "hazard": "Produces toxic chloramine vapors and hydrazine. Causes severe respiratory distress, chemical burns, and pulmonary edema.",
        "ppe": ["Chemical splash goggles", "Nitrile gloves (thick)", "Lab coat", "Fume hood / NIOSH-approved respirator"],
        "storage": "Store oxidizers (bleach) and bases/amines (ammonia) in separate, ventilated secondary containment cabinets."
    },
    ("Hydrochloric Acid (HCl)", "Sodium Hydroxide (NaOH)"): {
        "risk": "CAUTION — EXOTHERMIC NEUTRALIZATION",
        "color": "warning",
        "hazard": "Violent exothermic reaction generating rapid heat and splattering of corrosive liquids.",
        "ppe": ["Face shield + safety goggles", "Acid-resistant gloves", "Lab apron"],
        "storage": "Segregate concentrated mineral acids from strong bases in dedicated corrosive cabinets."
    },
    ("Acetone", "Hydrogen Peroxide"): {
        "risk": "DANGER — EXPLOSIVE PEROXIDE FORMATION",
        "color": "error",
        "hazard": "Forms acetone peroxide (TATP), an unstable primary explosive sensitive to heat, friction, and shock.",
        "ppe": ["Blast shield", "Impact-resistant goggles", "Flame-resistant lab coat", "Nitrile gloves"],
        "storage": "Keep organic solvents away from strong oxidizers; store in flammable safety cabinets."
    }
}

tab1, tab2 = st.tabs(["⚗️ Two-Chemical Compatibility", "📸 Bottle Label Scanner"])

with tab1:
    st.subheader("Check Chemical Compatibility")
    preset = st.selectbox(
        "Quick Test Scenarios:",
        [
            "Custom Input",
            "Sodium Hypochlorite (Bleach) + Ammonia",
            "Hydrochloric Acid (HCl) + Sodium Hydroxide (NaOH)",
            "Acetone + Hydrogen Peroxide"
        ]
    )

    col1, col2 = st.columns(2)
    if preset != "Custom Input":
        c1_default, c2_default = preset.split(" + ")
    else:
        c1_default, c2_default = "", ""

    with col1:
        chem1 = st.text_input("Chemical 1", value=c1_default, placeholder="e.g., Sulfuric Acid")
    with col2:
        chem2 = st.text_input("Chemical 2", value=c2_default, placeholder="e.g., Potassium Permanganate")

    if st.button("Analyze Reactivity", type="primary"):
        if not chem1 or not chem2:
            st.warning("Please enter both chemical names.")
        elif (chem1, chem2) in OFFLINE_DB and not api_key:
            data = OFFLINE_DB[(chem1, chem2)]
            getattr(st, data["color"])(f"### {data['risk']}")
            st.markdown(f"**Hazard Summary:** {data['hazard']}")
            st.markdown("**Required PPE:**")
            for item in data["ppe"]:
                st.markdown(f"- {item}")
            st.info(f"**Storage Rule:** {data['storage']}")
        elif api_key:
            with st.spinner("Analyzing chemical reactivity and safety protocols..."):
                try:
                    client = genai.Client(api_key=api_key)
                    prompt = f"""
                    Act as a senior chemical safety officer. Analyze mixing or storing '{chem1}' and '{chem2}' together.
                    Provide a concise, structured safety report with:
                    1. Risk Level (SAFE, CAUTION, or DANGER)
                    2. Potential Chemical Reaction & Hazards
                    3. Required PPE (bullet list)
                    4. Safe Storage & Handling Rule
                    """
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=prompt
                    )
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"API Error: {e}")
        else:
            st.warning("Enter your Gemini API key in the sidebar to analyze custom chemical pairs, or select a Quick Test Scenario above.")

with tab2:
    st.subheader("Scan Chemical Bottle Label")
    uploaded_file = st.file_uploader("Upload a photo of a chemical container or GHS hazard label", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Uploaded Label", width=350)
        if st.button("Extract Hazards & PPE"):
            if not api_key:
                st.warning("Please enter your Gemini API key in the sidebar to analyze label images.")
            else:
                with st.spinner("Reading GHS symbols and safety data..."):
                    try:
                        client = genai.Client(api_key=api_key)
                        response = client.models.generate_content(
                            model="gemini-2.5-flash",
                            contents=[
                                img,
                                "Identify the chemical on this label, list its GHS hazard classes, required PPE, incompatible substances, and first-aid actions in a clean structured format."
                            ]
                        )
                        st.markdown(response.text)
                    except Exception as e:
                        st.error(f"API Error: {e}")
