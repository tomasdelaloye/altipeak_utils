import json
import base64
import os
from typing import Any, Literal, overload


@overload
def eval_base64(target: Any, default: None = ..., *, required: Literal[True], environment: bool = ...) -> str: ...


@overload
def eval_base64(target: Any, default: str, required: bool = ..., environment: bool = ...) -> str: ...


@overload
def eval_base64(target: Any, default: None = ..., required: bool = ..., environment: bool = ...) -> str | None: ...


def eval_base64(target: Any, default: Any | None = None, required: bool = False, environment: bool = False) -> Any | None:
    name = f"'{target}'" if environment else ''

    if environment:
        target = os.environ.get(target)

    if isinstance(target, str):
        target = target.strip()

    try:
        return base64.b64decode(target, validate=True).decode('utf-8')
    except Exception:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default


@overload
def eval_bool(target: Any, default: None = ..., *, required: Literal[True], environment: bool = ...) -> bool: ...


@overload
def eval_bool(target: Any, default: bool, required: bool = ..., environment: bool = ...) -> bool: ...


@overload
def eval_bool(target: Any, default: None = ..., required: bool = ..., environment: bool = ...) -> bool | None: ...


def eval_bool(target: Any, default: bool | None = None, required: bool = False, environment: bool = False) -> bool | None:
    name = f"'{target}'" if environment else ''

    if environment:
        target = os.environ.get(target)

    if target is None:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, bool):
        return target

    if not isinstance(target, str):
        target = str(target)

    if target.strip().lower() in ["true", "yes", "1"]:
        return True

    if target.strip().lower() in ["false", "no", "0"]:
        return False

    if required:
        raise ValueError(f"Required setting {name} is missing or invalid.")
    return default


@overload
def eval_list(target: Any, default: None = ..., *, required: Literal[True], environment: bool = ...) -> list: ...


@overload
def eval_list(target: Any, default: list, required: bool = ..., environment: bool = ...) -> list: ...


@overload
def eval_list(target: Any, default: None = ..., required: bool = ..., environment: bool = ...) -> list | None: ...


def eval_list(target: Any, default: list | None = None, required: bool = False, environment: bool = False) -> list | None:
    name = f"'{target}'" if environment else ''

    if environment:
        target = os.environ.get(target)

    if target is None:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, list):
        return target

    if isinstance(target, tuple):
        return list(target)

    try:
        value = json.loads(target)
        if isinstance(value, list):
            return value

        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default
    except Exception:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default


@overload
def eval_int(target: Any, default: None = ..., *, required: Literal[True], environment: bool = ...) -> int: ...


@overload
def eval_int(target: Any, default: int, required: bool = ..., environment: bool = ...) -> int: ...


@overload
def eval_int(target: Any, default: None = ..., required: bool = ..., environment: bool = ...) -> int | None: ...


def eval_int(target: Any, default: int | None = None, required: bool = False, environment: bool = False) -> int | None:
    name = f"'{target}'" if environment else ''
    if environment:
        target = os.environ.get(target)

    if target is None:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, bool):
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, int):
        return target

    try:
        value = json.loads(target)
        if isinstance(value, int) and not isinstance(value, bool):
            return value

        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default
    except Exception:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default


@overload
def eval_float(target: Any, default: None = ..., *, required: Literal[True], environment: bool = ...) -> float: ...


@overload
def eval_float(target: Any, default: float, required: bool = ..., environment: bool = ...) -> float: ...


@overload
def eval_float(target: Any, default: None = ..., required: bool = ..., environment: bool = ...) -> float | None: ...


def eval_float(target: Any, default: float | None = None, required: bool = False, environment: bool = False) -> float | None:
    name = f"'{target}'" if environment else ''
    if environment:
        target = os.environ.get(target)

    if target is None:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, bool):
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, (int, float)):
        return float(target)

    try:
        value = json.loads(target)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)

        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default
    except Exception:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default


@overload
def eval_string(target: Any, default: None = ..., allow_blank: bool = ..., *, required: Literal[True], environment: bool = ...) -> str: ...


@overload
def eval_string(target: Any, default: str, allow_blank: bool = ..., required: bool = ..., environment: bool = ...) -> str: ...


@overload
def eval_string(target: Any, default: None = ..., allow_blank: bool = ..., required: bool = ..., environment: bool = ...) -> str | None: ...


def eval_string(target: Any, default: str | None = None, allow_blank: bool = False, required: bool = False, environment: bool = False) -> str | None:
    name = f"'{target}'" if environment else ''
    if environment:
        target = os.environ.get(target)

    if target is None:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, str):
        target = target.strip()
        if target == "" and (required or not allow_blank):
            if required:
                raise ValueError(f"Required setting {name} is missing or invalid.")
            return default
        return target

    try:
        value = str(target).strip()
        if isinstance(value, str):
            if value == "" and (required or not allow_blank):
                if required:
                    raise ValueError(f"Required setting {name} is missing or invalid.")
                return default
            return value

        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default
    except Exception:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default


@overload
def eval_json(target: Any, default: None = ..., *, required: Literal[True], environment: bool = ...) -> list | dict: ...


@overload
def eval_json(target: Any, default: list | dict, required: bool = ..., environment: bool = ...) -> list | dict: ...


@overload
def eval_json(target: Any, default: None = ..., required: bool = ..., environment: bool = ...) -> list | dict | None: ...


def eval_json(target: Any, default: list | dict | None = None, required: bool = False, environment: bool = False) -> list | dict | None:
    name = f"'{target}'" if environment else ''
    if environment:
        target = os.environ.get(target)

    if isinstance(target, (list, dict)):
        return target

    try:
        return json.loads(target)
    except Exception:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default


@overload
def eval_comma_separated(target: Any, default: None = ..., *, required: Literal[True], environment: bool = ...) -> list: ...


@overload
def eval_comma_separated(target: Any, default: list, required: bool = ..., environment: bool = ...) -> list: ...


@overload
def eval_comma_separated(target: Any, default: None = ..., required: bool = ..., environment: bool = ...) -> list | None: ...


def eval_comma_separated(target: Any, default: list | None = None, required: bool = False, environment: bool = False) -> list | None:
    name = f"'{target}'" if environment else ''
    if environment:
        target = os.environ.get(target)

    if target is None:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if isinstance(target, list):
        return target

    try:
        value = [x.strip() for x in str(target).split(",") if x.strip()]
        if not value and required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return value
    except Exception:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default


@overload
def eval_choices(target: Any, choices: list | dict, default: None = ..., *, required: Literal[True], environment: bool = ...) -> Any: ...


@overload
def eval_choices(target: Any, choices: list | dict, default: Any = ..., required: bool = ..., environment: bool = ...) -> Any: ...


def eval_choices(target: Any, choices: list | dict, default: Any | None = None, required: bool = False, environment: bool = False) -> Any | None:
    name = f"'{target}'" if environment else ''
    if environment:
        target = os.environ.get(target)

    if target is None:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    if target not in choices:
        if required:
            raise ValueError(f"Required setting {name} is missing or invalid.")
        return default

    return target
