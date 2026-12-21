from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.models import Task


class TaskRepository:
    def owned(self, db: Session, user_id: int):
        return db.query(Task).filter(Task.user_id == user_id)

    def get_by_id(self, db: Session, task_id: int, user_id: int):
        return self.owned(db, user_id).filter(Task.id == task_id).first()

    def search_tasks(self, db: Session, user_id: int, search=None, task_status=None,
                     priority=None, page=1, page_size=20, sort_by="created_at", sort_order="desc"):
        query = self.owned(db, user_id)
        if search:
            escaped = search.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
            term = f"%{escaped}%"
            query = query.filter(or_(Task.title.ilike(term, escape="\\"), Task.description.ilike(term, escape="\\")))
        if task_status:
            query = query.filter(Task.status == task_status)
        if priority:
            query = query.filter(Task.priority == priority)
        columns = {name: getattr(Task, name) for name in ("created_at", "due_date", "title", "priority", "status")}
        column = columns[sort_by]
        order = column.desc() if sort_order == "desc" else column.asc()
        total = query.count()
        return dict(items=query.order_by(order.nulls_last(), Task.id.asc()).offset(
            (page - 1) * page_size).limit(page_size).all(), total=total,
            page=page, page_size=page_size, total_pages=(total + page_size - 1) // page_size)


task_repository = TaskRepository()
