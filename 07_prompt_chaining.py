import os
from dotenv import load_dotenv
from openai import OpenAI
from time import sleep

load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME")


openai_client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)


JOB_DESCRIPTION = """
Summary
Posted:
Sep 22, 2025
Role Number:
200622263-1052
At Apple, new ideas quickly transform into groundbreaking products, services, and customer experiences. Bring passion and dedication to your work, and there’s no telling what can be accomplished.
As part of the Supply Chain Innovation team, you will play a pivotal role in building end-to-end, best-in-class software solutions for Apple’s Supply Chain needs, ranging from Supply Planning and Demand Planning to Product Distribution and beyond. You will collaborate with various internal stakeholders to define and implement solutions that optimize Apple’s internal business processes.
Description
We are seeking a Python Engineer who thrives on tackling challenges and finding creative solutions. The ideal candidate should excel in collaborative environments and produce high-quality software under tight deadlines. Must be a self-starter, highly motivated, and able to work independently, while collaborating effectively with multi-functional teams across the globe (US, Singapore, India, and Europe). This role will have a direct impact on Apple’s business, requiring interaction with various internal teams to deliver cutting-edge products in a dynamic, ever-evolving environment.
Responsibilities
Design, develop, and optimize highly scalable, distributed systems, leveraging cloud-native technologies and micro services architecture to build robust and resilient solutions.
Lead proof-of-concept projects and pilot implementations to showcase new ideas.
Strive for excellence by continuously seeking ways to enhance system reliability, performance, and security.
Contribute to design and code reviews, and assist in debugging and resolving issues.
Develop system components and take full responsibility for the timely delivery, quality of the work.
Collaborate with product owners, developers, QA, support teams, and end users.
Mentor and guide a team of engineers, fostering a culture of innovation and excellence.
Tackle complex technical challenges, drive innovation, and stay up-to-date with emerging technologies.
Ability to collaborate with contractors.
Ability to multitask and work independently with minimal supervision.
Occasionally, will need to handle application production (warranty) support.
Minimum Qualifications
4+ years of relevant experience in enterprise-level application development using Python and related technologies
Experience with Python data analytics platforms, such as pandas, DataFrames, numpy, etc.
Strong knowledge of data structures, algorithm design, and object-oriented programming
Proven ability to research, design, and develop complex technical solutions involving multiple technologies
Experience in building Django/Flask-based app servers and API development
Bachelor's / Master’s degree in Computer Science or equivalent
Preferred Qualifications
Familiarity with Agile project management methodologies
Experience with various database technologies (RDBMS, Key-Value, Document-based, etc)
Experience working with Javascript Frameworks like Angular/React
Experience in developing software and services in cloud environments like AWS, GCP, etc.
Experience with real time data processing using Apache Kafka or other Streaming tools
AI/ML-related experience
A strong understanding of LLMs, prompt engineering and RAG
Experience in developing applications for the Supply Chain business domain
"""


RESUME_TEXT = """
Yash Chauhan
Python Software Development Engineer II  |  Backend and Applied AI

+91-7597197668  |  yashc9411407582@gmail.com  |  Kota, Rajasthan, India
linkedin.com/in/yashyc7  |  github.com/yashyc7

PROFESSIONAL SUMMARY
Python backend engineer with 2+ years building Django and DRF platforms, multi-tenant SaaS and production LLM / RAG systems for 
US healthcare, insurtech and real-estate products. Cut cloud cost 70%, raised AI extraction accuracy from about 30% to 95%+, and was 
promoted to SDE-II within a year. Uses AI-assisted engineering (Claude Code, Cursor, GitHub Spec Kit) to ship clean, tested code.

TECHNICAL SKILLS
Languages: Python, SQL, JavaScript, C/C++
Backend: Django, Django REST Framework, Flask, GraphQL (Graphene), Celery, Redis, WebSockets (Channels), Microservices, REST 
APIs, Clean Architecture, SOLID
AI / LLM: RAG, LangChain, LangGraph, Pydantic AI, MCP (FastMCP), pgvector, ChromaDB, Docling, Embeddings and Rerankers, OpenAI 
API, DeepSeek, vLLM, Ollama, Hugging Face, n8n
Databases: PostgreSQL, MySQL, MongoDB, Redis
Cloud and DevOps: AWS (ECS, EC2, RDS, S3, VPC, CDK), GCP, Docker, Cloudflare DNS, CI/CD, Git, Linux, unit and integration testing
Frontend and Automation: React, JavaScript, Playwright
AI-Assisted Development: Claude Code, Cursor, GitHub Spec Kit, Obsidian knowledge base with automated scheduling for cross-
project context
Currently Exploring: LLM evaluation, regression testing, fine-tuning of open-weight models

PROFESSIONAL EXPERIENCE
CodeArrest Softwares Private Limited Jan 2025 – Present
Software Development Engineer II (Sep 2025 – Present)  |  Associate Software Developer (Jan 2025 – Sep 2025)

• Healthcare contract AI platform (Django, GraphQL, React, pgvector, AWS ECS): Cut AWS cost 70% ($2,000 to $600 per month) in 2 
weeks through right-sizing, removing idle resources and fewer LLM calls; rewrote heavy APIs so 1–2 minute screens load in under 
500 ms.

• Raised extraction answer rate from about 30% to 95%+ with new prompts, pre-search and two-pass retrieval and grounded 
citations; built payer grouping, cited chat and clause analysis for 1,000–10,000 contracts. The client awarded a second AI project.

• Medicare insurtech CRM (Django, DRF, PostgreSQL, Celery, Redis, AWS CDK): Built a multi-tenant SaaS backend from scratch, 
owning Playwright data bots that collect plan data from public Medicare sources and up to 5 carrier portals on schedule, plus LLM 
extraction, classification, summaries and a chat assistant.

• Healthcare CRM (Django, AWS, Stripe, Twilio): Delivered 5 integrations (custom EHR, Stripe, email, calendar, call recording and 
transcription); closed HIPAA gaps with encryption, role-based access, audit logs and managed secrets; automated reminders with 
scheduled jobs.

• Local AI agents (Python, MCP, vLLM): Built a read-only MCP server for a property-management API that passed 42 of 42 
automated checks and 25 of 25 concurrent calls (the open-source version failed 15 of 25); designing human-approved, draft-only 
agents on a private NVIDIA DGX Spark.

• Fitness wearable backend (Django REST, Celery, PostgreSQL, Docker): Built the API for iOS and Android apps with Apple HealthKit 
and Google health sync, OAuth and Sign in with Apple, Celery jobs and Firebase push; kept 85%+ test coverage.

• Optimised Django ORM queries and Redis caching across projects; led design and code reviews and mentored a junior engineer.
Mechlin Technologies Jul 2024 – Jan 2025
Associate Software Developer

• Built React frontend features for an in-house QA platform and integrated Django REST APIs; fixed critical system bugs.
• Improved overall system responsiveness by 10%+ using code splitting, lazy loading, memoisation and fewer, cached API calls.

PROJECTS
• Deep Packet Inspection | Python: Identifies protocols and applications by inspecting packets. 

github.com/yashyc7/deep_packet_inspection
• Flash Vector DB | Python: Vector database built from scratch with similarity search. github.com/yashyc7/flash_vector_db
• Offline UPI Payments | Python: UPI-style payments that work without internet. github.com/yashyc7/upi_offline_project
• AI Voice Calling Agent | Django, LangGraph, Twilio: Outbound lead-engagement calling agent. 

github.com/yashyc7/django_ai_voice_calling_agent
• AI PDF Chatbot (Knowledge Assistant) | LangChain, ChromaDB: RAG Q&A over uploaded PDFs. 

github.com/yashyc7/ai_pdf_chatbot
• YouTube Summarisation Tool | LangChain, ChromaDB: Transcript chunking and semantic summaries. 

github.com/yashyc7/youtube_summarization_tool

CERTIFICATIONS
• Cloud Computing and DevOps (AWS and DevOps tools), Hypertech Global Technologies, completing Dec 2026; includes an AWS 3-

tier architecture project (VPC, public and private subnets, RDS).

EDUCATION
Modi Institute of Technology, Kota – B.Tech in Computer Science, CGPA: 8.94/10 May 2021 – Jul 2025
"""


def ask_llm(system_prompt, user_prompt):
    sys_message = {"role": "system", "content": system_prompt}

    user_message = {"role": "user", "content": user_prompt}

    messages = [sys_message, user_message]

    response = openai_client.chat.completions.create(
        messages=messages, model=OPENAI_MODEL_NAME
    )

    return response.choices[0].message.content


def step1_resume_extraction():
    """
    Extract skills from resume
    """
    system_prompt = """
    
    You are a professional hr assistant. Extract the skills from the candidates resume provided . 
    Only return the skills no other information. 
    Do not invent a skill by yourself. 
    """

    user_prompt = f"""
    Extract the skills from the resume. 
    {RESUME_TEXT}
    """
    answer = ask_llm(system_prompt, user_prompt)

    print("step 1 ans", answer)

    return answer


def step2_jd_extract():
    """
    Extract skills from resume
    """
    system_prompt = """
    
    You are a professional hr assistant. Extract the skills from the Job description provided provided . 
    Only return the skills no other information. 
    Do not invent a skill by yourself. 
    """

    user_prompt = f"""
    Extract the skills from the Job description. 
    {JOB_DESCRIPTION}
    """
    answer = ask_llm(system_prompt, user_prompt)
    print("step 2 ans", answer)
    return answer


def step3_match(candidate, jd):
    system_prompt = """
    You are a professional hr assistant.
    compare the skills of the candidate and the skills required in the Job description  and produce a final score between 1 and 100 with calculations. 
    also produce a short verdice weather the candidate is a good fit for the role. 
    """
    user_prompt = f"""
    compare and match the skills. 
    Job description :
    {jd}
    Candidate : 
    {candidate}
    """
    return ask_llm(system_prompt, user_prompt)


candidate = step1_resume_extraction()
sleep(2)
jd = step2_jd_extract()
sleep(2)
result = step3_match(candidate, jd)
sleep(2)

print(result)
