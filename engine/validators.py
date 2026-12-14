"""Small validators for model JSON and packed Cheat Sheets."""

import re


def _error(message):
    raise ValueError(message)


def _mapping(value, label):
    if not isinstance(value, dict):
        _error(f"{label} must be an object")
    return value


def _required(obj, fields, label="object"):
    _mapping(obj, label)
    for field in fields:
        if field not in obj:
            _error(f"{label}.{field} is missing")
        value = obj[field]
        if value is None or (isinstance(value, str) and not value.strip()):
            _error(f"{label}.{field} is empty")


def _string_list(value, label, minimum=1, maximum=None, exact=None):
    if not isinstance(value, list):
        _error(f"{label} must be a list")
    if exact is not None and len(value) != exact:
        _error(f"{label} must contain exactly {exact} entries")
    if len(value) < minimum:
        _error(f"{label} must contain at least {minimum} entries")
    if maximum is not None and len(value) > maximum:
        _error(f"{label} must contain at most {maximum} entries")
    for index, item in enumerate(value):
        if not isinstance(item, str) or not item.strip():
            _error(f"{label}[{index}] must be non-empty text")
    return value


def _word_limit(value, limit, label):
    if not isinstance(value, str) or not value.strip():
        _error(f"{label} must be non-empty text")
    if len(value.split()) > limit:
        _error(f"{label} has {len(value.split())} words; maximum is {limit}")


def validate_digest(obj):
    _required(obj, ["notes"], "digest")
    return True


def validate_sheets(obj):
    _required(obj, ["setting", "our_guy", "persons"], "sheets")
    _required(obj["setting"], ["title", "where_when", "at_stake", "likely_agenda"], "setting")
    _string_list(obj["setting"]["likely_agenda"], "setting.likely_agenda")
    _required(obj["our_guy"], [
        "name", "role", "interest", "must_get", "must_avoid", "strengths", "weak_spots", "facts",
    ], "our_guy")
    for field in ["must_get", "must_avoid", "strengths", "weak_spots", "facts"]:
        _string_list(obj["our_guy"][field], f"our_guy.{field}")
    persons = obj["persons"]
    if not isinstance(persons, list) or not persons:
        _error("persons must be a non-empty list")
    ids = []
    for index, person in enumerate(persons):
        _required(person, [
            "id", "name", "role", "wants", "hides", "style", "attitude_to_our_guy",
            "pressure_points", "likely_moves", "sample_phrases",
        ], f"persons[{index}]")
        ids.append(person["id"])
        _string_list(person["pressure_points"], f"persons[{index}].pressure_points")
        _string_list(person["likely_moves"], f"persons[{index}].likely_moves")
        _string_list(person["sample_phrases"], f"persons[{index}].sample_phrases", exact=3)
    if len(set(ids)) != len(ids):
        _error("person ids must be unique")
    return True


def validate_variations(count, person_ids):
    def validate(obj):
        _required(obj, ["variations"], "variations")
        variations = obj["variations"]
        if not isinstance(variations, list) or len(variations) != count:
            _error(f"variations must contain exactly {count} entries")
        for index, variation in enumerate(variations):
            _required(variation, ["title", "twist", "opening", "moods", "trouble"], f"variations[{index}]")
            moods = variation["moods"]
            if not isinstance(moods, list) or not moods:
                _error(f"variations[{index}].moods must be a non-empty list")
            for mood in moods:
                _required(mood, ["id", "mood", "secret_plan"], f"variations[{index}].moods")
                if mood["id"] not in person_ids:
                    _error(f"unknown person id in variation: {mood['id']}")
        return True
    return validate


def validate_stage(known_ids):
    def validate(obj):
        _required(obj, ["next", "direction", "end"], "stage")
        if obj["next"] not in known_ids | {"OUR_GUY"}:
            _error(f"stage.next is not a known id: {obj['next']}")
        if not isinstance(obj["end"], bool):
            _error("stage.end must be true or false")
        return True
    return validate


def validate_speech(names, speaker):
    def validate(obj):
        _required(obj, ["says"], "speech")
        _word_limit(obj["says"], 60, "speech.says")
        for name in names:
            if name != speaker and re.search(rf"\b{re.escape(name)}\s*:", obj["says"], re.IGNORECASE):
                _error(f"speech.says speaks for another person: {name}")
        return True
    return validate


def validate_coach(obj):
    _required(obj, ["outcome", "turning_points", "lessons", "surprises"], "coach")
    if not isinstance(obj["turning_points"], list):
        _error("coach.turning_points must be a list")
    for point in obj["turning_points"]:
        _required(point, ["turn", "what_happened", "better"], "turning_point")
        if not isinstance(point["turn"], int) or isinstance(point["turn"], bool) or point["turn"] < 1:
            _error("turning_point.turn must be a positive integer")
    _string_list(obj["lessons"], "coach.lessons", maximum=6)
    _string_list(obj["surprises"], "coach.surprises", minimum=0)
    return True


def validate_moments(tones, run_turns=None, maximum=None):
    def validate(obj):
        _required(obj, ["moments"], "moments")
        moments = obj["moments"]
        if not isinstance(moments, list):
            _error("moments must be a list")
        if maximum is not None and len(moments) > maximum:
            _error(f"moments must contain at most {maximum} entries")
        if run_turns and not moments:
            _error("moments must not be empty when turns were requested")
        for index, moment in enumerate(moments):
            label = f"moments[{index}]"
            if run_turns is not None:
                _required(moment, ["turn"], label)
                if moment["turn"] not in run_turns:
                    _error(f"{label}.turn was not requested: {moment['turn']}")
            else:
                _required(moment, ["cue"], label)
            _required(moment, ["situation", "also_heard_as", "lines", "best"], label)
            _string_list(moment["also_heard_as"], f"{label}.also_heard_as", exact=2)
            _mapping(moment["lines"], f"{label}.lines")
            if set(moment["lines"]) != set(tones):
                _error(f"{label}.lines keys must be exactly {sorted(tones)}")
            for tone, line in moment["lines"].items():
                _word_limit(line, 14, f"{label}.lines.{tone}")
            if moment["best"] not in tones:
                _error(f"{label}.best must be one of {sorted(tones)}")
        if run_turns is not None:
            returned = [moment["turn"] for moment in moments]
            if len(set(returned)) != len(returned):
                _error("moments contain a turn more than once")
            if set(returned) != set(run_turns):
                _error("moments must answer every requested turn exactly once")
        return True
    return validate


def validate_merge(obj):
    _required(obj, ["lessons", "live_brief"], "merge")
    _string_list(obj["lessons"], "merge.lessons", maximum=12)
    _word_limit(obj["live_brief"], 250, "merge.live_brief")
    return True


def validate_forecast(obj):
    _required(obj, ["reasoning", "headline", "tldr", "forecast", "people", "do", "dont", "opening"], "forecast")
    _word_limit(obj["headline"], 12, "forecast.headline")
    if not isinstance(obj["people"], list) or not obj["people"]:
        _error("forecast.people must be a non-empty list")
    for person in obj["people"]:
        _required(person, ["id", "expect"], "forecast.people")
    _string_list(obj["do"], "forecast.do", exact=3)
    _string_list(obj["dont"], "forecast.dont", exact=3)
    return True


def validate_last_resort(tones):
    def validate(obj):
        _required(obj, ["last_resort"], "last_resort")
        lines = obj["last_resort"]
        _mapping(lines, "last_resort")
        if set(lines) != set(tones):
            _error(f"last_resort keys must be exactly {sorted(tones)}")
        for tone, entries in lines.items():
            _string_list(entries, f"last_resort.{tone}", exact=3)
            for index, line in enumerate(entries):
                _word_limit(line, 12, f"last_resort.{tone}[{index}]")
        return True
    return validate


def _no_hidden_fields(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "hides":
                _error("cheatsheet must not contain hidden sheets")
            _no_hidden_fields(child)
    elif isinstance(value, list):
        for child in value:
            _no_hidden_fields(child)


def validate_cheatsheet(obj):
    _required(obj, [
        "schema_version", "event", "tones", "live_brief", "lessons", "forecast",
        "people", "moments", "last_resort", "made_with",
    ], "cheatsheet")
    if obj["schema_version"] != 1:
        _error("cheatsheet.schema_version must be 1")
    _required(obj["event"], ["id", "title", "created_at"], "event")
    tone_keys = set()
    for tone in obj["tones"]:
        _required(tone, ["key", "meaning"], "tones")
        tone_keys.add(tone["key"])
    _string_list(obj["lessons"], "cheatsheet.lessons", maximum=12)
    _word_limit(obj["live_brief"], 250, "cheatsheet.live_brief")
    if "reasoning" in obj["forecast"]:
        _error("cheatsheet.forecast must not contain reasoning")
    for person in obj["people"]:
        _required(person, ["id", "name", "role", "expect"], "cheatsheet.people")
    seen = set()
    for index, moment in enumerate(obj["moments"]):
        _required(moment, ["id", "source", "cue", "also_heard_as", "situation", "lines", "best"], f"moments[{index}]")
        if set(moment["lines"]) != tone_keys or moment["best"] not in tone_keys:
            _error(f"moments[{index}] has incorrect tone keys")
        for tone, line in moment["lines"].items():
            _word_limit(line, 14, f"moments[{index}].lines.{tone}")
        signature = (moment["cue"], tuple(sorted(moment["lines"].items())))
        if signature in seen:
            _error(f"moments[{index}] is an exact duplicate")
        seen.add(signature)
    validate_last_resort(tone_keys)({"last_resort": obj["last_resort"]})
    _required(obj["made_with"], ["models", "rounds", "runs", "calls"], "made_with")
    _no_hidden_fields(obj)
    return True
