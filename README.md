# RxShield: AI-Powered Prescription Safety & DDI Checker

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Kivy](https://img.shields.io/badge/Kivy-2.3.0-orange?style=for-the-badge&logo=kivy&logoColor=white)
![Gemini AI](https://img.shields.io/badge/AI-Gemini%202.0%20Flash-8E75B2?style=for-the-badge&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Prototype-yellow?style=for-the-badge)

**RxShield** is a desktop application designed to enhance medication safety by digitizing prescriptions and analyzing them for potential Drug-Drug Interactions (DDIs). Built with **Python** and **Kivy**, it leverages Google's **Gemini 2.0 Flash** model to interpret handwritten prescriptions (OCR) and provide detailed, context-aware safety analyses based on patient demographics.

## 🚀 Features

*   **AI-Powered OCR**: accurately extracts medication names and dosages from images of handwritten prescriptions using Google Gemini Vision.
*   **Intelligent Safety Analysis**: Checks for Drug-Drug Interactions (DDIs), side effects, and contraindications.
*   **Patient Context Awareness**: Considers patient details (Age, Gender, Weight, Body Type) to warn about dosage suitability.
*   **Text-to-Speech (TTS)**: auditory feedback of analysis results and disclaimers for better accessibility.
*   **Role-Based Access**:
    *   **User**: Scan prescriptions, view history, manage profile.
    *   **Doctor**: (Planned capabilities) Manage patient records.
    *   **Admin/RootAdmin**: User management, approval workflows, and system logs.
*   **Report Generation**: Export detailed analysis reports to **PDF**, **Word**, or **Markdown**.
*   **History Tracking**: Securely stores past analyses with images for future reference.
*   **Pharmacy Locator**: Interactive map to find nearby pharmacies (using OpenStreetMap).

## 🛠️ Tech Stack

*   **Core**: Python
*   **UI Framework**: Kivy (Touch-friendly NUI)
*   **AI Model**: Google Gemini 2.0 Flash (via `google-generativeai`)
*   **Database**: SQLite (local storage)
*   **Authentication**: bcrypt (secure password hashing)
*   **Utilities**:
    *   `gTTS` & `playsound`: Text-to-Speech
    *   `reportlab`: PDF Generation
    *   `python-docx`: Word Document Generation
    *   `kivy-garden.mapview`: Map rendering

## 📂 Project Structure

```text
Rx_Shield_PyApp_v2/
├── core/                   # Core business logic
│   ├── auth_manager.py     # Authentication checks
│   ├── database.py         # DB operations (SQLite)
│   ├── gemini_client.py    # AI integration (OCR & DDI)
│   ├── exporter.py         # Report generation (PDF/Docx/MD)
│   └── tts_manager.py      # Text-to-Speech handling
├── ui/                     # User Interface
│   ├── screens.py          # Kivy Screen definitions and logic
│   └── rx_shield.kv        # Kivy Layout file (Styles & Structure)
├── reports/                # Generated reports output directory
├── main.py                 # Application entry point
├── seed_data.py            # Database initialization script
├── requirements.txt        # Project dependencies
└── .env                    # Environment variables (API Key)
```

## 📦 Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/JayanthSD2003/Rx_Shield-A-Prescription-DDI-checker-v1.git
    cd Rx_Shield-A-Prescription-DDI-checker-v1
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**
    Create a `.env` file in the root directory and add your Google Gemini API key:
    ```env
    GEMINI_API_KEY=your_api_key_here
    ```

5.  **Initialize Database**
    Run the seed script to create the database and default users:
    ```bash
    python seed_data.py
    ```

## 🖥️ Usage

Run the application:
```bash
python main.py
```

### 🔐 Demo Credentials (Prototype)
The system comes pre-seeded with the following accounts for testing:

| Role | Username | Password | Notes |
| :--- | :--- | :--- | :--- |
| **Root Admin** | `root` | `root123` | Full system access |
| **Admin** | `admin1` | `admin1` | User management |
| **Doctor** | `doc1` | `doc1` | Approved doctor account |
| **User** | `user1` | `user123` | *(Example pattern)* |

> **⚠️ Security Note**: These credentials are for **development and demonstration purposes only**. Do not use them in a production environment.

### Workflow
1.  **Login**: Use one of the credentials above or register a new account.
2.  **Dashboard**:
    *   **Upload**: Select an image of a prescription.
    *   **Patient Details**: Fill in age, weight, etc., for accurate analysis.
    *   **Analyze**: The AI will extract text and perform safety checks.
3.  **Results**: Review the findings, listen to the summary, or export the report.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1.  Fork the project
2.  Create your feature branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
*Developed by Jayanth SD*
