from pydantic import BaseModel


class AgentRequest(BaseModel):
    prompt: str
    context: str | None = None


class EvidenceItem(BaseModel):
    title: str
    content: str
    source: str


class SecurityCheck(BaseModel):
    safe: bool
    risk: str
    message: str


class HistoryEntry(BaseModel):
    goal: str
    summary: str
    agents: list[str]
    timestamp: str


class WorkflowStatus(BaseModel):
    prompt: str
    plan: list[str]
    steps_completed: list[str]
    status: str


class DashboardSummary(BaseModel):
    total_requests: int
    recent_topics: list[str]
    status: str


class AuthRequest(BaseModel):
    username: str
    password: str


class AuthResponse(BaseModel):
    authenticated: bool
    username: str | None = None


class PlanResponse(BaseModel):
    goal: str
    plan: list[str]
    summary: str
    agents: list[str]
    evidence: list[EvidenceItem]
    report: str
    security: SecurityCheck
    history: list[HistoryEntry]
    status: str
    workflow: WorkflowStatus
    dashboard: DashboardSummary
