import uuid

from app.agent.learning_engine import LearningEngine


# Stores active user sessions.
_sessions: dict[str, LearningEngine] = {}


def create_session() -> str:
    """Create a new user session and return its ID."""

    session_id = str(uuid.uuid4())

    _sessions[session_id] = LearningEngine()

    return session_id


def get_engine(session_id: str) -> LearningEngine:
    """Return the LearningEngine associated with a session."""

    engine = _sessions.get(session_id)

    if engine is None:
        raise ValueError("Session not found or expired.")

    return engine


def delete_session(session_id: str | None):
    """Remove a session when it expires."""

    if session_id is not None:
        _sessions.pop(session_id, None)
