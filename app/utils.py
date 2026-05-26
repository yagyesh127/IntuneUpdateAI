# Utility helpers for IntuneUpdateAI

import os


def load_env(env_path=".env"):
    from dotenv import load_dotenv

    load_dotenv(env_path)


def get_env_variable(name, default=None):
    return os.getenv(name, default)
