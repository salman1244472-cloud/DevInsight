from pathlib import Path

from fastapi import FastAPI, Request, Depends, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from pydantic import ValidationError

from week3.database import get_db
from week3 import models, schemas


# Project paths
BASE_DIR = Path(__file__).resolve().parent


# Create FastAPI application
app = FastAPI(
    title="DevInsight AI Lite",
    description="Full-Stack Issue Management System",
    version="1.0.0"
)


# Static files and templates
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

templates = Jinja2Templates(
    directory=BASE_DIR / "templates"
)


# Home page
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# Display issues with search and filtering
@app.get("/issues")
def list_issues(
    request: Request,
    search: str = "",
    status: str = "",
    message: str = "",
    db: Session = Depends(get_db)
):
    query = db.query(models.Issue)

    if search:
        query = query.filter(
            models.Issue.title.contains(search)
        )

    if status:
        query = query.filter(
            models.Issue.status == status
        )

    issues = query.order_by(
        models.Issue.issue_id.desc()
    ).all()

    return templates.TemplateResponse(
        request=request,
        name="issues.html",
        context={
            "issues": issues,
            "search": search,
            "status": status,
            "message": message
        }
    )


# Display create issue form
@app.get("/issues/new")
def create_issue_page(
    request: Request,
    error: str = ""
):
    return templates.TemplateResponse(
        request=request,
        name="create_issue.html",
        context={"error": error}
    )


# Save a new issue
@app.post("/issues/new")
def create_issue(
    title: str = Form(...),
    description: str = Form(...),
    priority: str = Form("Medium"),
    status: str = Form("Open"),
    db: Session = Depends(get_db)
):
    try:
        issue_data = schemas.IssueCreate(
            user_id=1,
            title=title,
            description=description,
            priority=priority,
            status=status,
            category_id=None
        )

        issue = models.Issue(**issue_data.model_dump())

        db.add(issue)
        db.commit()

        return RedirectResponse(
           url="/issues?message=created",
            status_code=303
        )

    except ValidationError:
        db.rollback()
        return RedirectResponse(
            url="/issues/new?error=invalid",
            status_code=303
        )

    except Exception:
        db.rollback()
        raise


# Display edit issue form
@app.get("/issues/{issue_id}/edit")
def edit_issue_page(
    issue_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    issue = db.query(models.Issue).filter(
        models.Issue.issue_id == issue_id
    ).first()

    if issue is None:
        return RedirectResponse(
            url="/issues",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="edit_issue.html",
        context={"issue": issue}
    )


# Update an existing issue
@app.post("/issues/{issue_id}/edit")
def update_issue(
    issue_id: int,
    title: str = Form(...),
    description: str = Form(...),
    priority: str = Form(...),
    status: str = Form(...),
    db: Session = Depends(get_db)
):
    issue = db.query(models.Issue).filter(
        models.Issue.issue_id == issue_id
    ).first()

    if issue is None:
        return RedirectResponse(
            url="/issues",
            status_code=303
        )

    try:
        issue_data = schemas.IssueUpdate(
            title=title,
            description=description,
            priority=priority,
            status=status
        )

        update_data = issue_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(issue, key, value)

        db.commit()

        return RedirectResponse(
            url="/issues?message=updated",
            status_code=303
        )

    except ValidationError:
        db.rollback()
        return RedirectResponse(
            url=f"/issues/{issue_id}/edit?error=invalid",
            status_code=303
        )

    except Exception:
        db.rollback()
        raise