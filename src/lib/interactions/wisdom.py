import random
from typing import TypeVar, Dict

ROBOT_MAP = {
    "o": "0",
    "e": "3",
    "i": "1"
}

async def spread(medium, interaction_rule, is_robot, reply = False):
    text = translate(weighted_choice(
            {
                true: interaction_rule.weight,
                false: 100 - interaction_rule.weight
            }
        )(reply, interaction_rule.name == "LIBE_FEMBOY"), is_robot)

    if reply:
        await medium.reply(text)
    else:
        await medium.channel.send(text)

def translate(what: str, is_robot) -> str:
    if not is_robot: return what

    wha = what.lower()

    for k, v in ROBOT_MAP.items():
        wha = wha.replace(k, v)

    return wha.upper()

def true(unsolicited = False, femboy = False):
    return weighted_choice({
        "By the way, this is true." : 100,
        "Fun fact, this is true." : 40,
        "Yeah, this is true." : 60,
        "Yep." : 20 if not unsolicited else 0,
        "Don't feel like answering that one." : 10 if not unsolicited else 0,
        "Can you not figure it out yourself? Leave me out of it for once." : 5 if not unsolicited else 0
    })

def false(unsolicited = False, femboy = False):
    return weighted_choice({
        "By the way, this is false." : 100,
        "Fun fact, this is false." : 40,
        "Nope, this is false." : 60,
        "Nah." : 20 if not unsolicited else 0,
        "Don't feel like answering that one." : 10 if not unsolicited else 0,
        f"Can you not figure it out yourself? Leave me out of it for once.{'\n(Dev note: This is the rarest message to get! It has a 0.04% chance of appearing.)' if femboy else ''}" : 5 if not unsolicited else 0
    })

T = TypeVar("T")
def weighted_choice(options: Dict[T, int]) -> T:
    if not options:
        raise ValueError("options dict cannot be empty")

    values = list(options.keys())
    weights = list(options.values())

    return random.choices(values, weights=weights, k=1)[0]