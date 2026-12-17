# SupportFlow AI 🤖

An intelligent customer support system powered by multiple AI agents.

## Introduction

SupportFlow AI is an AI-powered customer support chatbot that handles different types of customer queries through specialised AI agents.

Instead of relying on a single chatbot for every request, it uses a supervisor agent to understand the user's question and route it to the right agent, such as FAQ, Order, or Customer Support.

It also uses conversation memory to maintain context and provide more relevant responses.

## Problem

Traditional customer support systems often face challenges such as:

- Handling large numbers of customer queries.
- Finding the correct information from different sources.
- Managing order-related and customer-related questions separately.
- Providing consistent responses while maintaining conversation context.
- Requiring human support for repetitive and frequently asked questions.

These challenges can make customer support slower and less efficient.

## Solution

SupportFlow AI addresses these challenges using a multi-agent architecture.

A supervisor agent understands the user's query and directs it to the appropriate specialised agent.

### Key Features

- **Multi-Agent Support:** Separate agents handle FAQ, order, and customer-related queries.
- **Intelligent Routing:** A supervisor agent identifies the user's intent and selects the relevant agents.
- **FAQ-Based Responses:** Uses Retrieval-Augmented Generation (RAG) to find relevant information from FAQ documents.
- **Customer Information:** Retrieves customer details and related order information.
- **Conversation Memory:** Maintains conversation context to support follow-up questions.
- **Workflow Visibility:** Displays the agents involved in processing each query.
- **Interactive Chat Interface:** Provides a simple chat experience using Streamlit.

## Screenshots

### Home Screen

![SupportFlow AI Home Screen](assets/SupportFlowAI-home.png)

### Chat Interface

![SupportFlow AI Chat Interface](assets/SupportFlowAI-ChatUI.png)

### System Architecture

![SupportFlow AI Architecture](assets/architecture-diagram.png)

## Setup Guide

Follow these steps to run SupportFlow AI on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/SakshiDethe03/SupportFlow-AI.git
```

### 2. Navigate to the Project Folder

```bash
cd SupportFlow-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

You can get your API key from [Groq Console](https://console.groq.com/).

### 6. Initialize the Database

Run the following command to create and populate the sample customer and order databases:

```bash
python -m app.database.init_db
```

### 7. Prepare the FAQ Knowledge Base

Run the document ingestion script to create the ChromaDB vector database:

```bash
python -m app.rag.ingest
```

### 8. Run the Application

Start the Streamlit application:

```bash
streamlit run streamlit_app.py
```

The application will open in your browser.

## Conclusion

SupportFlow AI demonstrates how multiple specialised AI agents can work together to automate customer support tasks.

By combining intelligent routing, FAQ-based retrieval, database tools, and conversational memory, the project provides a more organised and context-aware approach to handling customer queries.

**Built with Python, LangGraph, LangChain, ChromaDB, SQLite, Groq, and Streamlit.**

If you find this project useful, feel free to ⭐ the repository!