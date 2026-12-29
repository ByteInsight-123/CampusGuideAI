"""Placement eligibility rules. Plain Python, so the result never depends on the AI."""
import json

import config

LABELS = {"cgpa": "CGPA (out of 10)",
          "active_backlogs": "number of active backlogs",
          "attendance_percent": "attendance percentage"}


def check(cgpa=None, active_backlogs=None, attendance_percent=None):
    values = {"cgpa": cgpa, "active_backlogs": active_backlogs,
              "attendance_percent": attendance_percent}
    missing = [LABELS[k] for k, v in values.items() if v is None]
    if missing:
        return {"status": "missing",
                "message": "To check your eligibility, please tell me your " + ", ".join(missing) + "."}
    if not (0 <= cgpa <= 10 and active_backlogs >= 0 and 0 <= attendance_percent <= 100):
        return {"status": "invalid", "message": "Those values look out of range. Please check them."}

    rules = json.loads(config.RULES_PATH.read_text(encoding="utf-8"))
    checks = [
        ("CGPA", cgpa >= rules["min_cgpa"], cgpa, f"at least {rules['min_cgpa']}"),
        ("Active backlogs", active_backlogs <= rules["max_active_backlogs"], active_backlogs,
         f"at most {rules['max_active_backlogs']}"),
        ("Attendance", attendance_percent >= rules["min_attendance_percent"], attendance_percent,
         f"at least {rules['min_attendance_percent']}%"),
    ]
    ok = all(passed for _, passed, _, _ in checks)
    lines = [f"- {'✅' if p else '❌'} {n}: {v} (required {r})" for n, p, v, r in checks]
    verdict = "You are **eligible**" if ok else "You are **not eligible**"
    return {"status": "eligible" if ok else "not_eligible",
            "message": f"{verdict} for placements.\n\n" + "\n".join(lines) +
                       "\n\nCriteria from eligibility.json (not an official GAT document). Confirm with the Training and Placement Cell."}
