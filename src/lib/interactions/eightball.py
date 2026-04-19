from dataclasses import dataclass
from logging import Logger
from typing import List

def shake(message: str, logger: Logger):
    logger.info("Shaking magic 8-ball...")
    message = message.lower()

    scores = {}

    for rule in INTERACTION_RULES:
        score = 0

        for word in rule.keywords:
            if word in message:
                score += 1

        scores[rule.name] = score

    best = max(INTERACTION_RULES, key=lambda r: scores[r.name])

    logger.info(f"The winner is {best.name}! Weights are {best.weight}:{100 - best.weight}")

    return best

@dataclass
class InteractionRule:
    name: str
    keywords: List[str]
    weight: int

INTERACTION_RULES = [
    InteractionRule(
        name="GROK",
        keywords=["is", "this", "true", "false", "what", "do", "you", "think"],
        weight=50
    ),
    InteractionRule(
        name="LIBE_FEMBOY",
        keywords=["libe", "lollo", "femboy", "femboy", "femboy", "fem", "gay", "cute", "maid"],
        weight=98
    )
]