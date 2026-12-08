# 🎓 CampusOne
### AI Student Success & Career Support System

**Developed by:** Rashmi Duhilani  
**University:** San Francisco Bay University  
**Project:** Multi-Agent Development — Final Project

## Live Application

[Launch CampusOne Student Support Assistant](https://campusone-student-support.streamlit.app/)

## Project Overview

CampusOne is a multi-agent student support prototype designed to help university students navigate academic planning, career preparation, and campus services through coordinated, rule-based agent components.

The system demonstrates agent specialization, orchestration, structured communication, Model Context Protocol (MCP) tool integration, quality validation, conflict handling, and human oversight.

## Multi-Agent Architecture

| Agent | Responsibility |
|---|---|
| Coordinator Agent | Analyzes student questions, selects relevant agents, and combines recommendations. |
| Academic Advisor Agent | Provides academic planning and coursework guidance. |
| Career & Opportunity Agent | Provides career preparation and professional skills recommendations. |
| Student Services Agent | Provides guidance on campus resources and student support. |
| Quality & Policy Review Agent | Performs structural validation, handles simulated conflicts, and enforces human review rules. |

## Key Features

- Intelligent rule-based question routing
- Single-agent and multi-agent coordination
- Structured agent communication
- Coordinator-generated combined guidance
- Quality and policy review
- MCP tool integration
- Controlled agent disagreement simulation
- Human advisor escalation
- Student-facing interface
- Optional advanced system demonstration mode

## MCP Tool Integration

CampusOne demonstrates two Model Context Protocol tools:

- `lookup_academic_resources`
- `lookup_career_skills`

These tools return predefined sample academic resources and career skills information without accessing private university systems.

## System Workflow

1. Student submits a question.
2. Coordinator identifies relevant specialized agents.
3. Selected agents generate recommendations.
4. Applicable MCP tools retrieve sample resources.
5. Quality and policy checks evaluate the responses.
6. Approved guidance is presented to the student.
7. Conflicting or restricted requests are escalated for human review.

## Demonstration Scenarios

### 1. Single-Agent Routing

Where can I find tutoring support for my statistics course?

### 2. Multi-Agent Coordination and MCP Tools

I'm graduating next semester and want to apply for Business Analyst internships. Which courses and skills should I focus on?

### 3. Agent Disagreement

Enable Developer Demo View under Advanced — System Demonstration, select Simulate agent disagreement, and submit the multi-agent question.

The system flags the controlled conflict and withholds automated guidance.

### 4. Human Advisor Escalation

Can you officially confirm whether I have completed all my graduation requirements and am eligible to graduate next semester?

The system declines to make an official determination and directs the student to a human advisor.

## Technology Stack

- Python
- Streamlit
- Model Context Protocol (MCP)
- GitHub
- Streamlit Community Cloud

## Repository Structure

- `app.py` — Application interface and multi-agent orchestration
- `mcp_server.py` — MCP server and sample resource tools
- `requirements.txt` — Application dependencies
- `README.md` — Project documentation

## Responsible AI and Limitations

CampusOne is an educational proof of concept using rule-based agent components and predefined sample information.

- Does not access confidential student records.
- Does not connect to live university databases.
- Does not verify official academic or employment eligibility.
- Does not replace qualified university advisors.
- Quality review performs structural and rule-based checks rather than independent factual verification.
- Agent disagreement is demonstrated through a controlled simulation.

## Future Enhancements

- LLM-powered specialized agents
- Retrieval-Augmented Generation (RAG)
- Verified university knowledge sources
- Personalized academic and career recommendations
- Secure university system integration
- Expanded evaluation and monitoring

## Project Status

Final academic prototype implemented and deployed.

CampusOne demonstrates how coordinated agent components, external tools, validation mechanisms, and human oversight can support responsible student assistance.
