"""
Everything you might want to tweak lives here, in human units
(seconds / minutes). No JavaScript knowledge needed.

Settings the INSTRUCTOR chooses on the setup screen (version and error chance)
are not here, except for the default values shown on that screen.
"""

SIM_CONFIG = {
    # How often a battery is produced (uptime) or lost (downtime).
    # A battery only counts after this many CONTINUOUS seconds.
    "battery_every_seconds": 7,

    # After a student clicks "Start Cycler", there is a chance (set by the
    # instructor) that an error occurs this many seconds later.
    "error_delay_seconds": 15,

    # Instructor-screen default: minutes at the start of a run during which a
    # RANDOM (corrective) error cannot occur. Errors caused by missed
    # preventive maintenance are not affected by this.
    "default_quiet_period_minutes": 2,

    # Any error description containing "{cell}" gets a random cell position from
    # 1 to this number each time the error occurs (see Erno4 below).
    "cell_position_max": 5,

    # The two versions the instructor can choose from.
    #   preventive: True  -> the Maintenance / Quality Check screen is available
    #                        and missed preventive tasks cause errors
    #   default_error_chance_percent: pre-filled on the instructor screen
    "default_version": "corrective",
    "versions": {
        "corrective": {
            "label": "Corrective maintenance only",
            "preventive": False,
            "default_error_chance_percent": 50,
        },
        "preventive": {
            "label": "Corrective and preventive maintenance",
            "preventive": True,
            "default_error_chance_percent": 20,
        },
    },

    # BUFFER TIMES (forced downtime) the instructor can add on the setup screen.
    # The dropdown choices are generated from these ranges (minutes).
    "buffer_start_minutes": {"min": 1, "max": 20, "step": 0.5},
    "buffer_duration_minutes": {"min": 0.5, "max": 10, "step": 0.5},
    "buffer_title": "Forced downtime",
    # The message shown during a buffer. "before" = the step before the
    # student's step is down; "after" = the step after it is down. The
    # instructor can pick one, or leave it on Random.
    "buffer_messages": {
        "before": "The step before yours is undergoing maintenance and you are not receiving product.",
        "after": "The step after you is undergoing maintenance and you cannot send product to them.",
    },

    # Programs shown on the "Select Program" screen, and which one is correct.
    "programs": [
        "FMNTN2_CARCOMP_JUNE2026",
        "FMNTN1_CarComp_May2026",
        "FMNT1_SecondComp_May2024",
        "FMNT2_CarComp_Jan2025",
    ],
    "correct_program": "FMNTN1_CarComp_May2026",

    # Maximum length of a maintenance ticket (characters).
    "ticket_max_chars": 2000,

    # CORRECTIVE errors (random, from "Start Cycler"). They are shuffled and
    # used once each before reshuffling.
    "errors": [
        {"code": "Erno1", "description": "Program interrupted during rest"},
        {"code": "Erno2", "description": "Program interrupted during discharge"},
        {"code": "Erno3", "description": "Program interrupted during charge"},
        {"code": "Erno4", "description": "Sudden voltage increase cell position #{cell}"},
        {"code": "Erno5", "description": "Cycler temperature out of spec"},
        {"code": "Erno6", "description": "Step skipped"},
    ],

    # PREVENTIVE maintenance tasks (only used in the preventive version).
    #   due_minutes    - minutes after the simulation starts that the task is due
    #   repeat_minutes - once overdue, the task's error occurs again every this
    #                    many minutes (total elapsed time) until the task is
    #                    marked completed
    #   error          - the error shown when this task is overdue
    # NOTE: the error codes/descriptions below are PLACEHOLDERS. Edit them.
    "maintenance_tasks": [
        {
            "name": "Clean cycler leads",
            "due_minutes": 2,
            "repeat_minutes": 2,
            "error": {"code": "Erno7", "description": "Poor contact on cycler leads"},
        },
        {
            "name": "Calibrate cycler",
            "due_minutes": 2,
            "repeat_minutes": 2,
            "error": {"code": "Erno8", "description": "Cycler calibration out of tolerance"},
        },
        {
            "name": "Change out leads",
            "due_minutes": 4,
            "repeat_minutes": 2,
            "error": {"code": "Erno9", "description": "Worn cycler leads failing"},
        },
        {
            "name": "Check cycler hardware",
            "due_minutes": 4.5,
            "repeat_minutes": 2,
            "error": {"code": "Erno10", "description": "Cycler hardware fault detected"},
        },
        {
            "name": "Check condition of trays",
            "due_minutes": 5,
            "repeat_minutes": 2,
            "error": {"code": "Erno11", "description": "Damaged tray detected"},
        },
    ],
}
