
# 🧪 LabGuard AI — Chemical Safety & Reactivity Checker

An AI-powered chemical safety assistant designed to prevent accidental hazardous reactions in laboratories, classrooms, and industrial workplaces.

## Key Features
- **Two-Chemical Compatibility Analyzer:** Detects toxic gas releases, exothermic neutralizations, and explosive peroxide formations before mixing or storing chemicals.
- **Bottle Label & GHS Scanner:** Multimodal vision analysis to extract GHS hazard classes, incompatible substances, and first-aid protocols from container photos.
- **Actionable PPE & Storage Rules:** Recommends exact personal protective equipment and chemical cabinet segregation guidelines.
- **Offline Preset Mode + Gemini AI Mode:** Works out-of-the-box with built-in critical reactivity scenarios and scales to any custom chemical pair using Google Gemini.

## Tech Stack
- **Frontend & UI:** Python, Streamlit
- **AI & Vision Engine:** Google GenAI SDK (`gemini-2.5-flash`), Pillow (PIL)
