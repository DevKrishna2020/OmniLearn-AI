# 🧠 OmniLearn-AI Study Assistant (Agentic AI)

An **AI-powered web application** that helps students study more effectively from PDFs by generating **summaries, important questions, adaptive MCQs**, and **performance analytics**.

Built as part of a hackathon to demonstrate **LLM-based reasoning**, **LangChain**, **LangGraph-style workflows**, and **full-stack development using FastAPI + HTML/CSS/JavaScript**.

---

## 🚀 Features

- 📄 **PDF-based studying**
  - Upload academic PDFs
  - Automatic text chunking & indexing
- 📌 **AI Summaries**
  - Quick revision notes generated from the PDF
- ⭐ **Important Questions**
  - Exam-focused questions extracted using AI
- 📝 **Adaptive MCQs**
  - Difficulty levels: Easy / Medium / Hard
  - Auto-grading
- 📊 **Student Progress Tracking**
  - Tracks attempts using a lightweight Student ID
- 📈 **Performance Analytics**
  - Accuracy & progress visualization
- ⏳ **Loading indicators & error handling**
- 🔑 **Tutor-provided OpenAI API key (runtime)**
  - No hardcoded secrets
  - Secure backend usage

---

## 🧠 Real-World Problem Solved

Students often struggle with:
- Revising large PDF notes
- Identifying important exam questions
- Assessing their understanding level
- Tracking learning progress

This project provides an **AI-powered study companion** that transforms static PDFs into an **interactive learning experience**.

---

## 🏗️ Tech Stack

### Backend
- **FastAPI** – API layer
- **LangChain** – Prompting, chains, vector store integration
- **LangGraph-style workflow** – Conditional & multi-step AI execution
- **FAISS** – Vector search
- **HuggingFace Embeddings** – Local, quota-free document indexing
- **OpenAI LLM API** – Content generation (MCQs, summaries, questions)

### Frontend
- **HTML**
- **CSS**
- **Vanilla JavaScript**

---

## 🔄 AI Workflow (High Level