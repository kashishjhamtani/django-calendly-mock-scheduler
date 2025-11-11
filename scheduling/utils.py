from datetime import datetime, timedelta, time
from .constants import WORK_START, WORK_END, APPOINTMENT_TYPES, SLOT_STEP_MINUTES

def parse_hhmm(hhmm: str) -> time:
    return datetime.strptime(hhmm, "%H:%M").time()

def time_to_hhmm(t: time) -> str:
    return t.strftime("%H:%M")

def add_minutes(t: time, minutes: int) -> time:
    dt = datetime.combine(datetime.today().date(), t) + timedelta(minutes=minutes)
    return dt.time()

def overlaps(a_start: time, a_end: time, b_start: time, b_end: time) -> bool:
    return (a_start < b_end) and (a_end > b_start)

def valid_within_working_hours(start: time, end: time) -> bool:
    return (start >= WORK_START) and (end <= WORK_END) and (start < end)

def generate_candidate_starts(duration_min: int):
    # Every SLOT_STEP_MINUTES between WORK_START and (WORK_END - duration)
    def addm(t, m):
        return (datetime.combine(datetime.today().date(), t) + timedelta(minutes=m)).time()
    t = WORK_START
    latest_start = addm(WORK_END, -duration_min)
    while t <= latest_start:
        yield t
        t = addm(t, SLOT_STEP_MINUTES)
