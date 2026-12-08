from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies.auth import verify_token
from app.database import get_db
from app.schemas.task import (
    TaskCreate,
    TaskUpdate,
    TaskPatch,
    TaskResponse
)
from app.services import task_service

router = APIRouter(
    prefix="/api/v1/tasks",
    tags=["Tasks"],
    dependencies=[Depends(verify_token)]
)


@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db)
):
    return task_service.create_task(
        db,
        task_data.model_dump()
    )


@router.get(
    "",
    response_model=list[TaskResponse]
)
def get_tasks(db: Session = Depends(get_db)):
    return task_service.get_all_tasks(db)


@router.get(
    "/{task_id}",
    response_model=TaskResponse
)
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = task_service.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.put(
    "/{task_id}",
    response_model=TaskResponse
)
def replace_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db)
):
    task = task_service.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task_service.update_task(
        db,
        task,
        task_data.model_dump()
    )


@router.patch(
    "/{task_id}",
    response_model=TaskResponse
)
def partially_update_task(
    task_id: int,
    task_data: TaskPatch,
    db: Session = Depends(get_db)
):
    task = task_service.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    updates = task_data.model_dump(exclude_unset=True)

    if "title" in updates and updates["title"] is None:
        raise HTTPException(
            status_code=422,
            detail="Task title cannot be null"
        )

    return task_service.update_task(db, task, updates)


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = task_service.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task_service.delete_task(db, task)

    return None