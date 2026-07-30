<div align="center">

# 🤖 GIIAVA Backend

### AI-Powered Backend & Intelligent Lead Automation Platform

*FastAPI backend powering conversational AI, lead capture, and business workflow automation.*

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Gemini](https://img.shields.io/badge/Gemini-AI-4285F4?style=for-the-badge&logo=google-gemini)
![Make.com](https://img.shields.io/badge/Make.com-Workflow_Automation-6C63FF?style=for-the-badge)
![Google Sheets](https://img.shields.io/badge/Google_Sheets-34A853?style=for-the-badge&logo=googlesheets)
![Google Drive](https://img.shields.io/badge/Google_Drive-4285F4?style=for-the-badge&logo=googledrive)
![Gmail](https://img.shields.io/badge/Gmail-Automation-EA4335?style=for-the-badge&logo=gmail)

</div>

---

# 📖 Overview

GIIAVA Backend is a FastAPI-powered AI backend designed to support intelligent customer interactions and automated lead management for the GIIAVA website.

Inspired by enterprise platforms such as **Zoho CRM** and **Zoho HRM**, the backend streamlines customer engagement by combining AI-powered conversations with workflow automation for lead capture, communication, and business process management.

The system integrates **Google Gemini** for conversational AI while leveraging **Make.com** to orchestrate automated workflows across **Google Sheets**, **Google Drive**, and **Gmail**, creating a seamless end-to-end lead management pipeline.
---

# ✨ Features

## 🤖 AI Assistant

- Gemini-powered conversational AI
- Context-aware responses
- REST API interface
- Low-latency inference
- Stateless request processing

---

## 📋 Lead Management

- Lead capture endpoint
- Automated form processing
- Structured JSON validation
- CRM-ready lead pipeline
- Secure API communication

---

## ⚡ Workflow Automation

Automated business workflows powered by **Make.com**.

### Automation Pipeline

- 📥 Receive lead submission
- 📊 Store lead in Google Sheets
- 📁 Archive documents in Google Drive
- 📧 Trigger automated Gmail notifications
- 🔄 End-to-end workflow orchestration

---

# 🛠 Technology Stack

| Category | Technologies |
|-----------|--------------|
| Backend | FastAPI |
| Language | Python 3.11 |
| AI | Google Gemini API |
| Validation | Pydantic |
| ASGI Server | Uvicorn |
| Production | Gunicorn |
| Workflow Automation | Make.com |
| Cloud Integrations | Google Sheets, Google Drive, Gmail |

---

# 🏗 System Architecture

```text
                    Frontend Website
                           │
                     HTTP REST Requests
                           │
                           ▼
                    FastAPI Backend
                 ┌─────────┴──────────┐
                 │                    │
                 ▼                    ▼
          Gemini AI API         Lead Endpoint
                 │                    │
                 ▼                    ▼
         AI-generated Reply      Make.com
                                      │
              ┌───────────────────────┼────────────────────────┐
              ▼                       ▼                        ▼
      Google Sheets          Google Drive              Gmail
      Lead Database        Document Storage      Email Automation
```

---

# 📂 Project Structure

```text
giiava-backend/
│
├── main.py
├── requirements.txt
├── runtime.txt
├── Procfile
├── .env
└── README.md
```

---

# 🚀 API Endpoints

## 🤖 AI Chat

```http
POST /chat
```

Generates intelligent responses using **Google Gemini AI**.

### Sample Request

```json
{
    "message": "What products does GIIAVA manufacture?"
}
```

### Sample Response

```json
{
    "reply": "..."
}
```

---

## 📋 Lead Submission

```http
POST /lead
```

Receives customer inquiries and automatically triggers the workflow automation pipeline.

### Sample Request

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "message": "I would like more information."
}
```

### Response

```json
{
  "success": true,
  "message": "Lead sent successfully"
}
```

---

# ⚙️ Local Setup

## Clone Repository

```bash
git clone https://github.com/yourusername/giiava-backend.git
```

## Create Virtual Environment

```bash
python -m venv .venv
```

Windows

```bash
.\.venv\Scripts\Activate.ps1
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create `.env`

```env
GEMINI_API_KEY=your_api_key
```

Run the development server

```bash
uvicorn main:app --reload
```

API Documentation

```
http://localhost:8000/docs
```

---

# 🔄 Workflow Automation

The backend integrates with **Make.com** to automate lead management.

```text
Lead Submission
      │
      ▼
FastAPI API
      │
      ▼
Make.com Scenario
      │
      ├── Store Lead → Google Sheets
      ├── Upload Documents → Google Drive
      └── Send Email → Gmail
```

This eliminates manual lead handling by automatically recording inquiries, organizing documents, and notifying stakeholders in real time.

---

# 🔒 Security

- Environment-based API key management
- Request validation using Pydantic
- CORS configuration
- Stateless REST architecture
- Production-ready deployment with Gunicorn

---

# 🌟 Highlights

- 🤖 AI-powered conversational backend
- ⚡ FastAPI REST API
- 🔗 Google Gemini Integration
- 🔄 Workflow Automation using Make.com
- 📊 Google Sheets CRM Integration
- 📧 Automated Gmail Notifications
- 📁 Google Drive Integration
- 🚀 Production-ready architecture
- 📄 Interactive OpenAPI Documentation
- 🔒 Secure API design

---

# 🔮 Future Enhancements

- Multi-turn conversational memory
- Retrieval-Augmented Generation (RAG)
- CRM integrations (HubSpot, Salesforce)
- AI-powered lead qualification
- Analytics dashboard
- Authentication & Role-Based Access Control
- Docker deployment
- CI/CD pipeline
- WebSocket-based real-time chat

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a star!

Built with ❤️ using **FastAPI • Gemini AI • Make.com • Google Workspace APIs**

</div>
