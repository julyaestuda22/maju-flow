import os


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-only-maju-flow-key"
    )

    DATABASE = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "maju_flow.db"
    )

    DEBUG = os.environ.get("FLASK_DEBUG", "0") == "1"
