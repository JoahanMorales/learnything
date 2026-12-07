"""Validation of model output: a small JSON-schema subset, and the rule that the model never writes a URL."""
import re

# http(s)://..., www...., a domain followed by a path (malo.test/x), and a bare domain (malo.com). Two-letter
# endings that are also Spanish words count only in lower case, so "foto.Es" with a missing space is not a domain.
URL_RE = re.compile(
    r"https?://|\bwww\.|\b(?:[a-z0-9-]+\.)+[a-z]{2,}/\S"
    r"|\b(?:[a-z0-9-]+\.)+(?:com|org|net|edu|gov|gob|info|io|dev|app|xyz|site|online)\b"
    r"|(?-i:\b(?:[a-z0-9-]+\.)+(?:mx|es|ar|cl|pe|co|uk|us|tv|me|be|ly|ai|gg|to|cc)\b)", re.I)

_TYPES = {"object": dict, "array": list, "string": str, "integer": int, "boolean": bool}


def validate(obj, schema, where="output"):
    """Raises ValueError unless `obj` matches `schema`. Objects are closed: an unknown key is an error."""
    kind = schema["type"]
    if not isinstance(obj, _TYPES[kind]) or (kind == "integer" and isinstance(obj, bool)):
        raise ValueError(f"{where}: expected {kind}")
    if "enum" in schema and obj not in schema["enum"]:
        raise ValueError(f"{where}: not one of {schema['enum']}")
    if kind == "object":
        props = schema["properties"]
        extra = sorted(set(obj) - set(props))
        if extra:
            raise ValueError(f"{where}: keys outside the schema {extra}")
        for key, sub in props.items():
            if key not in obj:
                raise ValueError(f"{where}: missing '{key}'")
            validate(obj[key], sub, f"{where}.{key}")
    elif kind == "array":
        if not schema.get("minItems", 0) <= len(obj) <= schema.get("maxItems", 10_000):
            raise ValueError(f"{where}: {len(obj)} items")
        for i, item in enumerate(obj):
            validate(item, schema["items"], f"{where}[{i}]")
    elif kind == "string":
        if not obj.strip():
            raise ValueError(f"{where}: empty")
        if len(obj) > schema.get("maxLength", 4000):
            raise ValueError(f"{where}: {len(obj)} characters")
    elif kind == "integer":
        if not schema.get("minimum", obj) <= obj <= schema.get("maximum", obj):
            raise ValueError(f"{where}: {obj} out of range")


def reject_urls(obj, where="output"):
    """Raises ValueError if any string of `obj` holds a URL. Links enter a route only through candidate IDs."""
    if isinstance(obj, str):
        if URL_RE.search(obj):
            raise ValueError(f"{where}: the model wrote a URL")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            reject_urls(v, f"{where}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            reject_urls(v, f"{where}[{i}]")


def strip_urls(text):
    """Text from a search or video API, made safe to show to the model: it is never shown a URL."""
    return re.sub(r"\S*(?:" + URL_RE.pattern + r")\S*", "[enlace]", text, flags=re.I)
