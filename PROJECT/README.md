# ⚡ Power Sector Chat App

A Python and Streamlit-based chatbot that explains concepts related to the **power sector**, including planned outages, safety instructions, and general information.  
It uses **Google GenAI API** to generate human-like responses in real-time.

---

## Table of Contents
1. [Project Overview](#project-overview)  
2. [Features](#features)  
3. [Prerequisites](#prerequisites)  
4. [Setup & Installation](#setup--installation)  
5. [Running the Project](#running-the-project)  
6. [Project Structure](#project-structure)  
7. [Environment Variables](#environment-variables)  
8. [Usage](#usage)  
9. [Error Handling & Quotas](#error-handling--quotas)  
10. [Future Improvements](#future-improvements)

---

## Project Overview

This project provides:

- A **Python script** for terminal-based interaction with GenAI.
- A **Streamlit web app** for interactive Q&A.
- Explanations about power sector topics like **planned outages, safety tips, and general concepts**.
- Uses **Google GenAI (`google.genai` SDK)** for natural language generation.

---

## Features

- Interactive chatbot interface (Streamlit)
- Handles multiple user queries in a session
- Provides concise, safety-oriented explanations
- Environment-variable-based **API key handling** (secure)
- Works offline in the sense that no hard-coded API key is needed
- Simple terminal-based Python version available

---

## Prerequisites

1. **Python 3.10 or higher**  
2. **Google GenAI API access**  
3. **Streamlit** (for web app)  

Required Python packages:

- `google-genai` (`pip install google-genai`)
- `streamlit` (`pip install streamlit`)

---

## Setup & Installation

1. Clone or download the project folder:

```bash
cd Desktop
mkdir PowerSectorProject
cd PowerSectorProject
