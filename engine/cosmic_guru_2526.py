from engine.ai_router import OmniSupremeEngine

_guru_brain = OmniSupremeEngine()


def upgrade_infinite_memory(lesson: str):
    _guru_brain.remember("factory_history", lesson)


def run_cosmic_guru(prompt: str):
    return _guru_brain.design_visuals(prompt)
