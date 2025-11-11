from datetime import time

APPOINTMENT_TYPES = {
    "consultation": 30,
    "followup": 15,
    "physical": 45,
    "specialist": 60,
}

WORK_START = time(9, 0)
WORK_END = time(17, 0)

SLOT_STEP_MINUTES = 15
