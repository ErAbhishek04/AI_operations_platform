from fastapi import APIRouter

from app.agents.planner import PlannerAgent
from app.agents.reasoning import ReasoningAgent
from app.agents.retrieval import RetrievalAgent
from app.agents.report import ReportAgent
from app.agents.security import SecurityAgent
from app.agents.memory import MemoryAgent
from app.agents.workflow import WorkflowEngine
from app.agents.dashboard import DashboardAgent
from app.agents.auth import AuthAgent
from app.agents.storage import FileStorage
from app.models.schemas import AgentRequest, PlanResponse, EvidenceItem, SecurityCheck, HistoryEntry, WorkflowStatus, DashboardSummary, AuthRequest, AuthResponse

router = APIRouter(tags=["agents"])
planner = PlannerAgent()
reasoning = ReasoningAgent()
retrieval = RetrievalAgent()
report = ReportAgent()
security = SecurityAgent()
memory = MemoryAgent()
workflow = WorkflowEngine()
dashboard = DashboardAgent()
auth = AuthAgent()
storage = FileStorage()


@router.post("/auth", response_model=AuthResponse)
def authenticate(request: AuthRequest) -> AuthResponse:
    success = auth.authenticate(request.username, request.password)
    return AuthResponse(authenticated=success, username=request.username if success else None)


@router.post("/plan", response_model=PlanResponse)
def create_plan(request: AgentRequest) -> PlanResponse:
    plan = planner.create_plan(request.prompt)
    summary = reasoning.synthesize(request.prompt, plan)
    evidence = retrieval.retrieve(request.prompt)
    report_content = report.generate_report(request.prompt, plan, evidence, summary)
    security_result = security.validate(request.prompt)
    history_entry = memory.record(request.prompt, summary, ["planner", "retrieval", "reasoning", "report", "security"])
    workflow_state = workflow.execute(request.prompt)
    dashboard_summary = dashboard.summarize(memory.list(10))
    history_records = memory.list(5)
    storage.save([*storage.load(), {"goal": request.prompt, "summary": summary, "agents": ["planner", "retrieval", "reasoning", "report", "security"]}])

    return PlanResponse(
        goal=request.prompt,
        plan=plan,
        summary=summary,
        agents=["planner", "retrieval", "reasoning", "report", "security"],
        evidence=[EvidenceItem(**item) for item in evidence],
        report=report_content,
        security=SecurityCheck(**security_result),
        history=[HistoryEntry(**item) for item in history_records],
        status="completed" if security_result["safe"] else "review-required",
        workflow=WorkflowStatus(**workflow_state),
        dashboard=DashboardSummary(**dashboard_summary),
    )
