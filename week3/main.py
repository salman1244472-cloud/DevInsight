from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from . import models, schemas
from .database import engine, get_db, SessionLocal

models.Base.metadata.create_all(bind=engine)

def create_default_user():
    db = SessionLocal()
    try:
        user = db.query(models.User).filter(
            models.User.user_id == 1
        ).first()

        if user is None:
            user = models.User(
                user_id=1,
                username="Demo User",
                email="demo@devinsight.local"
            )
            db.add(user)
            db.commit()

    finally:
        db.close()


create_default_user()

app = FastAPI(
    title="DevInsight AI Lite API",
    description="Issue Management Backend API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "DevInsight AI Lite API is running"}


@app.post("/issues/", response_model=schemas.IssueResponse)
def create_issue(issue: schemas.IssueCreate, db: Session = Depends(get_db)):
    try:
        # Check if user exists
        user = db.query(models.User).filter(
            models.User.user_id == issue.user_id
        ).first()

        if user is None:
            raise HTTPException(
                status_code=400,
                detail="User does not exist"
            )

        # Check if category exists
        if issue.category_id is not None:
            category = db.query(models.Category).filter(
                models.Category.category_id == issue.category_id
            ).first()

            if category is None:
                raise HTTPException(
                    status_code=400,
                    detail="Category does not exist"
                )

        # Create issue
        new_issue = models.Issue(**issue.model_dump())

        db.add(new_issue)
        db.commit()
        db.refresh(new_issue)

        return new_issue

    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not create issue"
        )

@app.get("/issues/", response_model=list[schemas.IssueResponse])
def get_issues(db: Session = Depends(get_db)):
    try:
        return db.query(models.Issue).all()

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve issues"
        )


@app.get("/issues/{issue_id}", response_model=schemas.IssueResponse)
def get_issue(issue_id: int, db: Session = Depends(get_db)):
    try:
        issue = db.query(models.Issue).filter(
            models.Issue.issue_id == issue_id
        ).first()

        if issue is None:
            raise HTTPException(
                status_code=404,
                detail="Issue not found"
            )

        return issue

    except HTTPException:
        raise

    except SQLAlchemyError:
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve issue"
        )


@app.put("/issues/{issue_id}", response_model=schemas.IssueResponse)
def update_issue(
    issue_id: int,
    issue_data: schemas.IssueUpdate,
    db: Session = Depends(get_db)
):
    try:
        issue = db.query(models.Issue).filter(
            models.Issue.issue_id == issue_id
        ).first()

        if issue is None:
            raise HTTPException(
                status_code=404,
                detail="Issue not found"
            )

        update_data = issue_data.model_dump(exclude_unset=True)

        # Check category if it is being updated
        if "category_id" in update_data and update_data["category_id"] is not None:
            category = db.query(models.Category).filter(
                models.Category.category_id == update_data["category_id"]
            ).first()

            if category is None:
                raise HTTPException(
                    status_code=400,
                    detail="Category does not exist"
                )

        # Apply updates
        for key, value in update_data.items():
            setattr(issue, key, value)

        db.commit()
        db.refresh(issue)

        return issue

    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not update issue"
        )

@app.delete("/issues/{issue_id}")
def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    try:
        issue = db.query(models.Issue).filter(
            models.Issue.issue_id == issue_id
        ).first()

        if issue is None:
            raise HTTPException(
                status_code=404,
                detail="Issue not found"
            )

        db.delete(issue)
        db.commit()

        return {"message": "Issue deleted successfully"}

    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not delete issue"
        )