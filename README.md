<p align="center">
  <img src="./assets/ankit-orbit.svg" width="100%" alt="Ankit Chauhan · Applied AI and backend systems" />
</p>

[Selected work](#selected-work) · [My journey](#my-journey) · [Toolkit](#toolkit) · [LinkedIn](https://www.linkedin.com/in/workankitchauhan) · [Email](mailto:cse.ankitchauhan@gmail.com)

I’m **Ankit**, a final-year computer science student at VIPS-TC, GGSIPU. I build software for questions people actually ask at work. Which policy applies to this shipment? Where in the recording did we agree on that deadline? I like building the part that lets someone open the evidence and check the answer for themselves.

> “Depth over buzzwords. Implementation over claims. Understanding over memorization.”

## Selected work

### ORBIT 2.0 · Inside a shipment claim

A damaged shipment arrives. The reviewer needs the claim, the evidence and the policy that applies. I built ORBIT to put all three in one review flow. A rules engine explains each policy check, and SQLite keeps the decision history. The optional local AI assistant helps users look up policy details. The public demo uses fictional shipments and policies.

[![ORBIT administrator reviewing evidence for a fictional shipment claim](./assets/orbit-review.png)](https://github.com/whoankitchauhan/ORBIT-2.0#screenshots)

**Python · Streamlit · SQLite · Ollama**  
[Explore ORBIT](https://github.com/whoankitchauhan/ORBIT-2.0) · [Walk through the screens](https://github.com/whoankitchauhan/ORBIT-2.0#screenshots)

### Three other places to start

| Project | What you can follow through the code |
| --- | --- |
| [ResearchFlowAI](https://github.com/whoankitchauhan/ResearchFlowAI) | Follow one question through web search, source reading, report writing and critique. The browser and terminal run the same research pipeline. **FastAPI · LangChain · Tavily · Groq** |
| [VideoMind](https://github.com/whoankitchauhan/VideoMind) | Start with a recording, transcribe it locally, then search the transcript or ask what the speakers decided. **Whisper · ChromaDB · Mistral · Streamlit** |
| [LinkForge](https://github.com/whoankitchauhan/LinkForge) | Trace a short URL from creation to redirect, then see where caching and asynchronous click tracking fit. **Node.js · PostgreSQL · Redis · RabbitMQ** |

**On my desk** — [Sovereign AI Workbench](https://github.com/whoankitchauhan/sovereign-ai-workbench), a solo project in development. I’m exploring how far local models can take a document workflow when the files need to stay on the machine.

<details>
<summary><strong>More builds, from cache internals to tool calling</strong></summary>

- [CacheCore](https://github.com/whoankitchauhan/CacheCore) is my C++17 study of what happens inside a cache when keys expire, memory fills up or multiple threads reach for the same item.
- [basic-rag](https://github.com/whoankitchauhan/basic-rag) is the small PDF question-answering pipeline I used to explore chunk overlap, local embeddings and retrieval with Ollama and ChromaDB.
- [Telegram AI Executive Assistant](https://github.com/whoankitchauhan/telegram-ai-executive-assistant) connects a conversation in Telegram to Google Calendar through n8n and Groq.
- **DocuMind** explores document Q&A with FAISS, conversational context, tool calling and evaluation. **Voxora** explores transcription, summarization and semantic search over audio.
- My [DSA-A2Z journal](https://github.com/whoankitchauhan/DSA-A2Z) records C++ solutions, complexity and the steps from a brute-force idea to a better one.

[Browse all my repositories](https://github.com/whoankitchauhan?tab=repositories)

</details>

## My journey

| When | What I worked on |
| --- | --- |
| **2021–2024** | **DSEU** · Diploma in Computer Science and Engineering · **9.48/10**. |
| **2024–2027** | **VIPS-TC, GGSIPU** · B.Tech in Computer Science and Engineering, specializing in AI and ML · **9.49/10**. |
| **May–Jul 2025** | **Myforexeye Fintech** · Software Developer Intern. Worked with Node.js, PostgreSQL and APIs on the backend. |
| **Jul–Aug 2026** | **Holisol Logistics** · Business & Product Analyst internship. Worked on warehouse and delivery workflows, API testing, SQL verification and RAG assistant evaluation. |

My hands-on work includes validating **50+ REST APIs**, checking **10,000+ records with SQL** and testing a RAG assistant with **100+ queries**. Outside internships, I’ve solved **290+ DSA problems**, taken part in **8+ hackathons and competitions** with top-five and podium finishes, and served as class representative for **three consecutive years**.

## Toolkit

| What I’m building | Tools I reach for |
| --- | --- |
| Document search & AI workflows | Python, Ollama, ChromaDB, FAISS, LangChain, Whisper, Model Context Protocol (MCP) |
| APIs & interfaces | FastAPI, Flask, Node.js, Express, React, TypeScript, Streamlit |
| Storage & background work | PostgreSQL, SQLite, MongoDB, Redis, RabbitMQ |
| Testing & delivery | SQL, Postman, Git, Docker, Linux, Jira, user acceptance testing |

One experiment I enjoyed was changing how my PDF assistant splits text. Fixed-length chunks cut sentences in half. Switching to sentence boundaries and keeping a little overlap let me inspect what context carried over into the next result. [Explore the RAG project](https://github.com/whoankitchauhan/basic-rag)

---

If you’re working on document intelligence, agent tools or a backend problem with interesting edge cases, I’d love to hear about it. [Email me](mailto:cse.ankitchauhan@gmail.com) · [Connect on LinkedIn](https://www.linkedin.com/in/workankitchauhan) · [Find me on LeetCode](https://leetcode.com/u/whoankitchauhan/)
