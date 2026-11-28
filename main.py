from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Lista zadań")


# Model danych wysyłanych przez klienta (bez id, bo nadaje je serwer)
class TaskCreate(BaseModel):
    title: str
    done: bool = False


# Model zadania zwracanego przez API (z id)
class Task(TaskCreate):
    id: int


# Na razie "baza danych" to zwykły słownik w pamięci.
# Po restarcie serwera dane znikają - to naprawimy w kolejnym kroku.
tasks: dict[int, Task] = {}
next_id = 1


@app.get("/tasks", response_model=list[Task])
def list_tasks():
    """Zwraca wszystkie zadania."""
    return list(tasks.values())


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    """Zwraca jedno zadanie po id."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Nie znaleziono zadania")
    return tasks[task_id]


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(data: TaskCreate):
    """Dodaje nowe zadanie."""
    global next_id
    task = Task(id=next_id, **data.model_dump())
    tasks[next_id] = task
    next_id += 1
    return task


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, data: TaskCreate):
    """Zmienia istniejące zadanie."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Nie znaleziono zadania")
    task = Task(id=task_id, **data.model_dump())
    tasks[task_id] = task
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    """Usuwa zadanie."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Nie znaleziono zadania")
    del tasks[task_id]