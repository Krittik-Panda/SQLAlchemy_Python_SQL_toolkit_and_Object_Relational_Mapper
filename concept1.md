# SQLAlchemy Layers — Quick Reference

SQLAlchemy has two separate layers, and Flask-SQLAlchemy wraps both.
This is why tutorials look different — they're using different layers.

---

## The Three Styles

### 1. Core (Low-level, SQL-like)
Manual and explicit. You manage everything yourself.

```python
engine       = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

student_club = Table(
    "student_club",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id")),
    Column("club_id",    Integer, ForeignKey("clubs.id"))
)
```

### 2. ORM (High-level, class-based)
You define models as Python classes. SQLAlchemy maps them to tables.

```python
Base = declarative_base()

class Branch(Base):
    __tablename__ = "branches"
    id   = Column(Integer, primary_key=True)
    name = Column(String, unique=True)

Base.metadata.create_all(engine)  # physically creates tables
```

### 3. Flask-SQLAlchemy (ORM wrapped for Flask)
Hides all the boilerplate. Recommended for Flask projects.

```python
app.config["SQLALCHEMY_DATABASE_URI"] = uri
db = SQLAlchemy(app)

class Prediction(db.Model):
    __tablename__ = "predictions"
    id         = db.Column(db.Integer, primary_key=True)
    input_text = db.Column(db.Text, nullable=False)
    result     = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

db.create_all()  # physically creates tables
```

---

## What Disappears in Flask-SQLAlchemy

| Plain SQLAlchemy | Flask-SQLAlchemy |
|---|---|
| `create_engine(...)` | handled internally by `db` |
| `declarative_base()` | replaced by `db.Model` |
| `sessionmaker(bind=engine)` | replaced by `db.session` |
| `Base.metadata.create_all(engine)` | replaced by `db.create_all()` |

---

## Rule of Thumb

| You are using... | Stick with... |
|---|---|
| Plain Python script | Core or ORM |
| Flask app | Flask-SQLAlchemy |