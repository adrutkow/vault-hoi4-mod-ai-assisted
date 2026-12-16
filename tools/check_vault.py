"""Static checks for the eight Vault openings and focus trees. Run with Python 3.9+.

These checks cover this mod's data conventions. They don't execute HOI4 triggers,
load vanilla definitions, simulate the economy, or check non-1936 bookmarks.
"""
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
TAGS = {"BIT", "DUB", "GLO", "GOG", "SAL", "SLA", "SPE", "SPO"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8-sig")


def parse(path):
    # Keep repeated keys such as prerequisite and advisor. Only the values of
    # comparisons matter for the references and links we check here.
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|#[^\n]*|[{}]|[<>=!?]=?|[^\s"{}#<>=!?]+', read(path))
    tokens = [s for s in tokens if not s.startswith("#")]

    def block(nested=False):
        nonlocal index
        result = []
        while index < len(tokens):
            key = tokens[index]
            index += 1
            if key == "}":
                require(nested, f"{path} has an extra closing brace")
                return result
            value = None
            if index < len(tokens) and tokens[index][0] in "=<>!?":
                index += 1
                require(index < len(tokens) and tokens[index] != "}", f"{path} has no value for {key}")
                value = tokens[index]
                index += 1
                if value == "{":
                    value = block(True)
            result.append((key, value))
        require(not nested, f"{path} has an unclosed block")
        return result

    index = 0
    return block()


def records(folder):
    for path in sorted((ROOT / folder).glob("*.txt")):
        yield from parse(path)


def values(block, key):
    return [v for k, v in block if k == key]


def get(block, key, default=None):
    return next((v for k, v in block if k == key), default)


def check_tree(tag, tree, loc, seen, events):
    entries = values(tree, "focus")
    focuses = {get(f, "id"): f for f in entries}
    require(len(focuses) == len(entries), f"Duplicate focus ID in {tag}")
    require(not seen.intersection(focuses), f"Repeated focus IDs {seen.intersection(focuses)}")
    seen.update(focuses)
    for shortcut in values(tree, "shortcut"):
        require(get(shortcut, "target") in focuses and get(shortcut, "name") in loc,
                f"Broken {tag} shortcut {shortcut}")

    excluded = {k: {v for b in values(f, "mutually_exclusive") for v in values(b, "focus")}
                for k, f in focuses.items()}

    @cache
    def position(key):
        focus = focuses[key]
        parent = get(focus, "relative_position_id")
        x, y = position(parent) if parent else (0, 0)
        return x + int(get(focus, "x")), y + int(get(focus, "y"))

    @cache
    def paths(key):
        # Repeated prerequisite blocks are AND. Focuses in each block are OR.
        # Also include the simple cross-branch checks on the proclamation.
        focus = focuses[key]
        choices = [values(b, "focus") for b in values(focus, "prerequisite")]
        if key.startswith(tag + "_proclaim_"):
            conditions = get(focus, "available")
            choices.extend([v] for v in values(conditions, "has_completed_focus"))
            choices.extend(values(b, "has_completed_focus") for b in values(conditions, "OR"))
        routes = {frozenset([key])}
        for options in choices:
            candidates = {path | sub for parent in options for sub in paths(parent) for path in routes}
            routes = {r for r in candidates if all(excluded[k].isdisjoint(r) for k in r)}
        return routes

    occupied = {}
    for key, focus in focuses.items():
        require(key in loc and key + "_desc" in loc, f"Missing English text for {key}")
        require(get(focus, "completion_reward"), f"Empty reward for {key}")
        for other in excluded[key]:
            require(key in excluded.get(other, ()), f"Asymmetric exclusion {key} / {other}")
        try:
            x, y = position(key)
            require(paths(key), f"No compatible prerequisite path for {key}")
        except (RecursionError, KeyError) as exc:
            raise ValueError(f"Cycle or missing focus linked to {key}") from exc
        for near in ((x - 1, y), (x, y), (x + 1, y)):
            require(near not in occupied, f"Focus overlap {key} / {occupied.get(near)}")
        occupied[x, y] = key

    proclamation, = [k for k in focuses if k.startswith(tag + "_proclaim_")]
    form = proclamation.replace("_proclaim_", "_")
    endowment = proclamation.replace("_proclaim_", "_endow_")
    delegation, = [k for k in focuses if re.fullmatch(tag + "_welcome_[A-Z]{3}", k)]
    for followup in (endowment, delegation):
        require(get(get(focuses[followup], "prerequisite"), "focus") == proclamation,
                f"Disconnected proclamation reward {followup}")
    ceremony = get(get(focuses[proclamation], "completion_reward"), "country_event")
    event = events[get(ceremony, "id")]
    require(get(get(event, "trigger"), "tag") == tag, f"Wrong event recipient for {proclamation}")
    require(any(get(o, "set_cosmetic_tag") == form for o in values(event, "option")),
            f"Missing flag choice for {form}")
    for folder, size in [("", (82, 52)), ("medium", (41, 26)), ("small", (10, 7))]:
        flag = ROOT / "gfx/flags" / folder / (form + ".tga")
        require(struct.unpack_from("<HH", flag.read_bytes(), 12) == size, f"Wrong flag size {flag}")
    return len(entries)


def check_staff(tag, history, characters, effects):
    # Follow the tag-specific registration blocks for a fresh game. Ignore
    # later unlocks and count only advisors without availability/visibility gates.
    staff = set()

    def register(block):
        for key, value in block:
            if key == "recruit_character":
                staff.add(value)
            elif "_register_" in key and value == "yes":
                register(effects[key])
            elif key in ("if", "else_if"):
                limit = get(value, "limit", [])
                if get(limit, "tag", tag) == tag and not get(limit, "has_completed_focus"):
                    register(value)

    register(history)
    eligible = defaultdict(set)
    commands = {"field_marshal": "army", "corps_commander": "army",
                "navy_leader": "navy", "scientist": "civilian"}
    for person in sorted(staff):
        character = characters[person]
        for role, portrait in commands.items():
            if get(character, role):
                eligible[role].add(person)
                pictures = get(get(character, "portraits", []), portrait, [])
                require(get(pictures, "large"), f"Missing {role} portrait for {person}")
        for leader in values(character, "country_leader"):
            require(get(leader, "traits"), f"Empty leadership traits for {person}")
        for advisor in values(character, "advisor"):
            allowed = get(advisor, "allowed", [])
            if (get(allowed, "original_tag", tag) == tag and not get(advisor, "available")
                    and not get(advisor, "visible")):
                eligible[get(advisor, "slot")].add(person)

    for role in commands:
        require(eligible[role], f"{tag} has no starting {role}")
    seats = ["army_chief", "navy_chief", "air_chief", "theorist"]
    seats += ["political_advisor"] * 3 + ["high_command"] * 3
    seats.sort(key=lambda slot: len(eligible[slot]))

    def can_fill(taken):
        if len(taken) == len(seats):
            return True
        return any(can_fill(taken | {p}) for p in eligible[seats[len(taken)]] - taken)

    require(can_fill(set()), f"{tag} lacks ten distinct eligible cabinet and staff candidates")


def check_opening(tag, history, states):
    owned = {get(s, "id"): s for s in states if get(get(s, "history"), "owner") == tag}
    require(get(history, "capital") in owned, f"{tag} does not own its starting capital")
    provinces = {p for s in owned.values() for p, _ in get(s, "provinces")}
    buildings = [get(get(s, "history"), "buildings", []) for s in owned.values()]
    military, docks = [sum(int(get(b, k, 0)) for b in buildings) for k in ("arms_factory", "dockyard")]
    oob = parse(ROOT / "history/units" / (get(history, "oob").strip('"') + ".txt"))
    templates = {get(t, "name") for t in values(oob, "division_template")}
    for d in values(get(oob, "units"), "division"):
        require(get(d, "location") in provinces, f"{tag} has a division outside its territory")
        require(get(d, "division_template") in templates, f"Missing template for {get(d, 'name')}")
    orders = Counter()
    for line in values(get(oob, "instant_effect"), "add_equipment_production"):
        # All starting dockyards in the current bookmark are assigned to convoys.
        equipment = get(get(line, "equipment"), "type")
        orders[equipment] += int(get(line, "requested_factories"))
    require(orders["convoy_1"] == docks and sum(orders.values()) == military + docks,
            f"{tag} production orders {orders} disagree with {military} factories and {docks} dockyards")


def main():
    loc = {key for f in (ROOT / "localisation/english").rglob("*.yml")
           for key in re.findall(r'^\s*([^ :\n]+):\d*\s+"', read(f), re.M)}
    characters = {key: c for _, group in records("common/characters") for key, c in group}
    effects = dict(records("common/scripted_effects"))
    states = values(records("history/states"), "state")
    events = {}
    for kind, event in records("events"):
        if kind.endswith("_event"):
            key = get(event, "id")
            require(key and key not in events, f"Missing or duplicate event ID {key}")
            events[key] = event
    seen, tags = set(), set()
    for _, tree in records("common/national_focus"):
        selection = get(get(tree, "country"), "modifier")
        tag = get(selection, "tag", get(selection, "original_tag"))
        require(tag in TAGS and tag not in tags, f"Unexpected or repeated tree for {tag}")
        tags.add(tag)
        country, = (ROOT / "history/countries").glob(tag + " - *.txt")
        history = parse(country)
        count = check_tree(tag, tree, loc, seen, events)
        check_staff(tag, history, characters, effects)
        check_opening(tag, history, states)
        print(f"{tag} passed, {count} focuses")
    require(tags == TAGS, f"Missing countries {TAGS - tags}")
    print(f"Checked {len(seen)} focuses and {len(tags)} starting rosters and production queues.")


if __name__ == "__main__":
    main()
