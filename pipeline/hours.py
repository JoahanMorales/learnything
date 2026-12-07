"""Hours by the table of playbook rule 50 and the fit of rule 51. The model never states a time."""
from . import config
from .contracts import PipelineError


def study_minutes(minutes, modo):
    return minutes * config.STUDY_FACTOR[modo]


def study_hours(minutes, modo):
    return round(study_minutes(minutes, modo) / 60, 2)


def practice_range_minutes(actividades):
    """(low, high) minutes of a step's practice, from the activities the model named."""
    lo = sum(config.PRACTICE_MINUTES[a["tipo"]][0] * a["cantidad"] for a in actividades)
    hi = sum(config.PRACTICE_MINUTES[a["tipo"]][1] * a["cantidad"] for a in actividades)
    return (lo, hi)


def _trim_once(actividades_por_paso):
    """Removes one unit of practice from the step with the most; False when nothing is left to remove."""
    for acts in sorted(actividades_por_paso, key=lambda a: -practice_range_minutes(a)[0]):
        for a in reversed(acts):
            if a["cantidad"] > 1:
                a["cantidad"] -= 1
                return True
        if len(acts) > 1:
            acts.pop()
            return True
    return False


def fit(study_per_step, actividades_por_paso, requested_hours, stage="s8_practice"):
    """Practice minutes per step so that study + practice lands within 90-100 % of the request (rule 51).

    Too much practice is trimmed (fewer exercises). Content that still does not fit, or too little content, raises:
    the total is never declared below what the table measures. Returns (minutes per step, trimmed?).
    `actividades_por_paso` is edited in place when it is trimmed.
    """
    study = sum(study_per_step)
    low, high = config.FIT_LOW * requested_hours * 60, config.FIT_HIGH * requested_hours * 60
    trimmed = False
    while study + sum(practice_range_minutes(a)[0] for a in actividades_por_paso) > high:
        if not _trim_once(actividades_por_paso):
            raise PipelineError(stage, f"the route does not fit: at least "
                                f"{(study + sum(practice_range_minutes(a)[0] for a in actividades_por_paso)) / 60:.2f} h "
                                f"measured for {requested_hours:g} h requested")
        trimmed = True
    ranges = [practice_range_minutes(a) for a in actividades_por_paso]
    lo, hi = sum(r[0] for r in ranges), sum(r[1] for r in ranges)
    if study + hi < low:
        raise PipelineError(stage, f"too little content: at most {(study + hi) / 60:.2f} h measured, "
                            f"{low / 60:g} h needed")
    target = min(max(config.FIT_TARGET * requested_hours * 60 - study, lo), hi)
    share = (target - lo) / (hi - lo) if hi > lo else 0.0
    return [int(round(r[0] + share * (r[1] - r[0]))) for r in ranges], trimmed
