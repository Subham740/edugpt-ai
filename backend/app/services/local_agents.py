from dataclasses import dataclass


@dataclass(frozen=True)
class AgentProfile:
    name: str
    purpose: str
    tools: list[str]


AGENTS = [
    AgentProfile("Tutor Agent", "Explains concepts and adapts lesson plans.", ["RAG", "local LLM", "student memory"]),
    AgentProfile("Research Agent", "Reads local papers and builds evidence maps.", ["RAG", "citations", "research graph"]),
    AgentProfile("Coding Mentor Agent", "Guides programming practice and reviews code offline.", ["Monaco", "Docker sandbox", "local LLM"]),
    AgentProfile("Quiz Generator Agent", "Creates adaptive quizzes, answer keys, and explanations.", ["question bank", "rubrics", "weak-topic memory"]),
    AgentProfile("Assignment Checker Agent", "Grades assignments with local rubrics and audit logs.", ["rubric engine", "RAG", "local storage"]),
    AgentProfile("Career Advisor Agent", "Maps learning progress to local career pathways.", ["student twin", "curriculum graph"]),
    AgentProfile("Curriculum Planner Agent", "Builds course plans and prerequisite maps.", ["knowledge graph", "planner", "LMS"]),
    AgentProfile("Classroom Monitoring Agent", "Summarizes attendance, engagement, and classroom signals locally.", ["OpenCV", "consent policy", "analytics"]),
]


def registry() -> list[dict]:
    return [agent.__dict__ for agent in AGENTS]
