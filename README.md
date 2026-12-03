# AccuKnox Django Trainee Assignment

## Setup

Install uv and run these commands from the repository root. The project uses Python 3.12, Django 5.2 LTS, and SQLite. The migration creates the two tables used in Q3. [uv installation](https://docs.astral.sh/uv/getting-started/installation/)

```shell
uv sync
uv run python manage.py check
uv run python manage.py migrate
```

## Q1. Are Django signals executed synchronously?

Yes. With a synchronous receiver, `Signal.send()` waits for the receiver to return. Run `uv run python manage.py demo_q1`. The command asserts the event order below. The brief sleep makes the pause visible, but the assertion uses no elapsed-time threshold.

```text
Caller before send
Receiver started
Receiver finished
Caller after send
```

The assignment references Django 3.2, which called receivers synchronously. Django 5.0 added async receivers and `asend()`. Q1 and Q2 demonstrate the synchronous path on Django 5.2. [Django 3.2 signals](https://docs.djangoproject.com/en/3.2/topics/signals/) · [Django 5.2 signal dispatch](https://docs.djangoproject.com/en/5.2/topics/signals/#sending-signals)

## Q2. Does the receiver run in the caller's thread?

Yes. With `send()` and a synchronous receiver, the dispatcher calls the receiver directly on the caller's thread. Run `uv run python manage.py demo_q2`. The caller and receiver each call `threading.get_ident()`. The command compares the caller's ID with the ID returned by the receiver and prints both. They match within the run.

## Q3. Does the receiver share the caller's database transaction?

Yes, when a transaction is active and the receiver uses the same database connection. Saving a new `CallerRecord` sends `post_save`. The receiver writes a linked `AuditRecord` using the database alias supplied by the signal.

Run `uv run python manage.py demo_q3`. An exception escaping `atomic()` rolls back both inserts. A normal exit commits both. In default autocommit mode, each insert has already committed when the later exception occurs. The command removes its demonstration rows afterward.

```text
Inside atomic: caller=True, audit=True
After rollback: caller=False, audit=False
After commit: caller=True, audit=True
After autocommit exception: caller=True, audit=True
```

## Q4. How does iteration over a Rectangle work?

`Rectangle(length, width)` stores both dimensions. Each call to `iter(rectangle)` creates an independent generator that yields the length dictionary first and the width dictionary second. Run `uv run python -m custom_classes.rectangle` to iterate over `Rectangle(10, 5)`.

```text
{'length': 10}
{'width': 5}
```
