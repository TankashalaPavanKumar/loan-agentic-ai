import json
from datetime import datetime


def store_audit_log(data):

    filename = (
    f"audit_{datetime.now().timestamp()}.json"
)

    with open(filename, "w") as f:
     json.dump(data, f, indent=4)