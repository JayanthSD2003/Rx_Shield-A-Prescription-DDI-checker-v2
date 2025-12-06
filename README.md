# RxShield v2: Enhanced Prescription Safety & DDI Checker

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Kivy](https://img.shields.io/badge/Kivy-2.3.0-orange?style=for-the-badge&logo=kivy&logoColor=white)
![Gemini AI](https://img.shields.io/badge/AI-Gemini%202.0%20Flash-8E75B2?style=for-the-badge&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-v2%20Enhanced-brightgreen?style=for-the-badge)

**RxShield v2** is an advanced, AI-powered desktop application designed to digitize handwritten prescriptions and provide critical safety checks. Building upon the foundation of v1, this extended version integrates **Pharmacy Location Services**, enhanced **User Management**, and smarter **Patient-Aware Analysis** powered by Google's **Gemini 2.0 Flash** model.

## 🌟 What's New in v2 (Extended Version)

RxShield v2 introduces major upgrades over the original prototype:

1.  **📍 Pharmacy Locator**: A fully interactive map (via OpenStreetMap) that helps patients find the nearest pharmacies instantly.
2.  **🧠 Smarter AI Analysis**: Upgraded prompts now consider comprehensive patient details (Age, Gender, Weight, Body Type) to flag dosage contraindications specific to the individual, not just generic DDI.
3.  **👥 Role-Based Dashboard**: Distinct workflows for **Users** (Scan & Locate) and **Admins** (User Approval & System Logs).
4.  **📊 Enhanced History**: Visual history of all scans with one-click export to PDF/Word.

---

## 🚀 Key Features

*   **AI-Powered OCR**: Instantly converts handwritten prescriptions into digital text with high accuracy.
*   **Drug-Drug Interaction (DDI) Checker**: Detects dangerous interactions between prescribed meds.
*   **Patient Safety Checks**:  Warns if the dosage is too high for the patient's weight or age.
*   **Text-to-Speech (TTS)**: Reads out analysis results and safety warnings for accessibility.
*   **Secure Authentication**: Robust login system with `bcrypt` encryption and admin approval workflows.
*   **Report Generation**: Export professional safety reports in **PDF**, **Word**, or **Markdown**.

## 🛠️ Tech Stack

*   **Core**: Python 3.10+
*   **UI Framework**: Kivy (Natural User Interface)
*   **AI Model**: Google Gemini 2.0 Flash
*   **Database**: SQLite
*   **Mapping**: `kivy-garden.mapview` (OpenStreetMap)
*   **Utilities**: `gTTS` (Audio), `reportlab` (PDF), `requests` (Geo-location)

## 📂 Project Structure

```text
Rx_Shield_PyApp_v2/
├── core/                   # Backend Logic
│   ├── gemini_client.py    # AI Analysis
│   ├── database.py         # SQLite interactions
│   └── ...
├── ui/                     # Frontend
│   ├── screens.py          # Application Screens (Dashboard, Locator, History)
│   └── rx_shield.kv        # UI Layout
├── main.py                 # Entry Point
├── seed_data.py            # Database Seeder
└── requirements.txt        # Dependencies
```

## 📦 Installation

1.  **Clone the v2 repository**
    ```bash
    git clone https://github.com/JayanthSD2003/Rx_Shield-A-Prescription-DDI-checker-v2.git
    cd Rx_Shield-A-Prescription-DDI-checker-v2
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Key**
    Create a `.env` file and add your Google Gemini API key:
    ```env
    GEMINI_API_KEY=your_api_key_here
    ```

5.  **Initialize Database**
    ```bash
    python seed_data.py
    ```

## 🖥️ Usage

Run the application:
```bash
python main.py
```

### 🔐 Demo Credentials
The `seed_data.py` script creates these default accounts for testing `v2` features:

| Role | Username | Password | Access |
| :--- | :--- | :--- | :--- |
| **Root Admin** | `root` | `root123` | Full System Control |
| **Admin** | `admin1` | `admin1` | User Management |
| **Doctor** | `doc1` | `doc1` | Patient Management |
| **User** | `user1` | `user123` | Scanning & Locator |

## 🤝 Contributing

Contributions to v2 are welcome!
1. Fork the repo.
2. Create your feature branch.
3. Submit a Pull Request.

## 📄 License

MIT License.

---
*Developed by Jayanth SD*
