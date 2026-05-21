# SQLAlchemy ORM — Complete Beginner Guide

---

## 1. What is ORM ?

ORM stands for **Object Relational Mapper**.

It is a technique that lets you talk to a database using
**Python code instead of writing raw SQL queries**.

Without ORM you write:
```sql
INSERT INTO predictions (input_text, result) VALUES ('hello', 'positive');
```

With ORM you write:
```python
pred = Prediction(input_text="hello", result="positive")
db.session.add(pred)
db.session.commit()
```

Both do the exact same thing. ORM just lets you stay in Python.

---

## 2. What is a Table ?

A **table** is where data is stored in a database.
Think of it exactly like a spreadsheet.

- Every **row** is one record
- Every **column** is one field/attribute

---

## 3. What is a Column ?

A **column** is a single field in a table — like one header in a spreadsheet.

```python
id         = db.Column(db.Integer,     primary_key=True)
input_text = db.Column(db.Text,        nullable=False)
result     = db.Column(db.String(100), nullable=False)
created_at = db.Column(db.DateTime,    default=datetime.utcnow)
```

Each `db.Column(...)` tells SQLAlchemy:
- What the column is named
- What data type it holds (`Integer`, `Text`, `String`, `DateTime`)
- Any rules (`primary_key`, `nullable`, `unique`, `default`)

---

## 4. What is Treated as a Class and Object ?

In ORM, **a table becomes a class** and **a row becomes an object**.

```python
# The CLASS represents the entire table
class Prediction(db.Model):
    __tablename__ = "predictions"
    id         = db.Column(db.Integer, primary_key=True)
    input_text = db.Column(db.Text, nullable=False)
    result     = db.Column(db.String(100), nullable=False)
```

```python
# Each OBJECT represents one row in that table
pred = Prediction(input_text="I love this", result="positive")
#     ^^^^^^^^^^^ one row being created as a Python object
```

Simple mapping:

| Database concept | Python concept |
|---|---|
| Table | Class |
| Row | Object (instance of that class) |
| Column | Attribute of the class |

---

## 5. SQLAlchemy Core vs ORM vs Flask-SQLAlchemy

These are three ways to do the same thing.

---

### SQLAlchemy Core
Low level. You write SQL-like expressions manually.
You manage the engine and session yourself.

```python
from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData

engine   = create_engine("postgresql://user:pass@localhost/db")
metadata = MetaData()

# Define table manually
predictions = Table(
    "predictions", metadata,
    Column("id",         Integer, primary_key=True),
    Column("input_text", String),
    Column("result",     String),
)

metadata.create_all(engine)  # creates the table in database

# Insert a row — still feels like SQL
with engine.connect() as conn:
    conn.execute(predictions.insert().values(
        input_text="hello", result="positive"
    ))
    conn.commit()
```

---

### SQLAlchemy ORM (without Flask)
Higher level. Tables become classes. Rows become objects.
You still manage engine and session yourself.

```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("postgresql://user:pass@localhost/db")
Base   = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# Define table as a class
class Prediction(Base):
    __tablename__ = "predictions"
    id         = Column(Integer, primary_key=True)
    input_text = Column(String)
    result     = Column(String)

Base.metadata.create_all(engine)  # creates the table

# Insert a row as a Python object
pred = Prediction(input_text="hello", result="positive")
session.add(pred)
session.commit()

# Query rows
all_preds = session.query(Prediction).all()
for p in all_preds:
    print(p.input_text, p.result)
```

---

### Flask-SQLAlchemy (ORM wrapped for Flask)
Highest level. Flask handles engine, Base, and session for you.
This is the simplest and recommended for Flask apps.

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://user:pass@localhost/db"
db = SQLAlchemy(app)  # engine + Base + session all created internally

# Define table as a class
class Prediction(db.Model):
    __tablename__ = "predictions"
    id         = db.Column(db.Integer, primary_key=True)
    input_text = db.Column(db.Text, nullable=False)
    result     = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()  # creates the table

# Insert a row
pred = Prediction(input_text="hello", result="positive")
db.session.add(pred)
db.session.commit()

# Query rows
all_preds = Prediction.query.all()
for p in all_preds:
    print(p.input_text, p.result)
```

---

### Side by Side Comparison

| Task | Core | ORM | Flask-SQLAlchemy |
|---|---|---|---|
| Setup engine | `create_engine()` | `create_engine()` | automatic via `db` |
| Define Base | `MetaData()` | `declarative_base()` | automatic via `db.Model` |
| Define table | `Table(...)` | `class Model(Base)` | `class Model(db.Model)` |
| Create session | `sessionmaker()` | `sessionmaker()` | automatic via `db.session` |
| Insert row | `conn.execute(table.insert())` | `session.add(obj)` | `db.session.add(obj)` |
| Query rows | `conn.execute(select(table))` | `session.query(Model).all()` | `Model.query.all()` |
| Create tables | `metadata.create_all(engine)` | `Base.metadata.create_all(engine)` | `db.create_all()` |

---

## 6. How Does ORM Convert Python to SQL ?

When you write Python, SQLAlchemy silently translates it to SQL
before sending it to the database. You never see this happen.

### Insert
```python
# You write this Python
pred = Prediction(input_text="hello", result="positive")
db.session.add(pred)
db.session.commit()
```
```sql
-- SQLAlchemy sends this SQL
INSERT INTO predictions (input_text, result)
VALUES ('hello', 'positive');
```

### Query all
```python
# You write this Python
Prediction.query.all()
```
```sql
-- SQLAlchemy sends this SQL
SELECT * FROM predictions;
```

### Query with filter
```python
# You write this Python
Prediction.query.filter_by(result="positive").all()
```
```sql
-- SQLAlchemy sends this SQL
SELECT * FROM predictions WHERE result = 'positive';
```

### Order by
```python
# You write this Python
Prediction.query.order_by(Prediction.created_at.desc()).all()
```
```sql
-- SQLAlchemy sends this SQL
SELECT * FROM predictions ORDER BY created_at DESC;
```

### Delete all
```python
# You write this Python
Prediction.query.delete()
db.session.commit()
```
```sql
-- SQLAlchemy sends this SQL
DELETE FROM predictions;
```

---

## Summary

- **ORM** — write Python, get SQL automatically
- **Table** — like a spreadsheet stored in the database
- **Column** — one field/header in that spreadsheet
- **Class** — represents the whole table
- **Object** — represents one single row
- **Core** — manual and low level, you control everything
- **ORM** — class-based, cleaner, SQLAlchemy handles translation
- **Flask-SQLAlchemy** — ORM + all boilerplate hidden, best for Flask



```python
# Plain ORM
pred = Prediction(input_text="hello", result="positive")
session.add(pred)
session.commit()

# Flask-SQLAlchemy
pred = Prediction(input_text="hello", result="positive")
db.session.add(pred)
db.session.commit()
```

Yes, **almost identical** — the only difference is `session` vs `db.session`.

The real difference is in the **setup**, not the usage:

| | Plain ORM | Flask-SQLAlchemy |
|---|---|---|
| Setup | 5-6 lines of boilerplate | just `db = SQLAlchemy(app)` |
| Base | you create manually | built into `db.Model` |
| Engine | you create manually | built into `db` |
| Session | you create manually | built into `db.session` |
| **Day to day usage** | **almost same** | **almost same** |

Think of it this way — Flask-SQLAlchemy is not a different tool, it is just **plain ORM with the boring setup done for you**. Once setup is done, the code you write every day looks nearly the same.