import json
import os
import re
import sys


def extract_updates(text):

    updates = {}

    hours = re.search(r"opens at (\d{1,2}:\d{2}) and closes at (\d{1,2}:\d{2})", text)
    if hours:
        updates["business_hours"] = {
            "start": hours.group(1),
            "end": hours.group(2)
        }

    if "electrical" in text.lower():
        updates["new_service"] = "electrical"

    if "senior technician" in text.lower():
        updates["emergency_routing"] = "senior technician first"

    return updates


def apply_updates(account_id, updates):

    v1_path = f"outputs/accounts/{account_id}/v1/account_memo.json"

    with open(v1_path) as f:
        memo = json.load(f)

    changelog = []

    if "business_hours" in updates:
        old_start = memo["business_hours"]["start"]
        old_end = memo["business_hours"]["end"]

        memo["business_hours"]["start"] = updates["business_hours"]["start"]
        memo["business_hours"]["end"] = updates["business_hours"]["end"]

        changelog.append(
            f"Business hours updated from {old_start}-{old_end} to {updates['business_hours']['start']}-{updates['business_hours']['end']}"
        )

    if "new_service" in updates:
        memo["services_supported"].append(updates["new_service"])
        changelog.append(f"Added service {updates['new_service']}")

    if "emergency_routing" in updates:
        memo["emergency_routing_rules"].append(updates["emergency_routing"])
        changelog.append("Updated emergency routing")

    v2_dir = f"outputs/accounts/{account_id}/v2"
    os.makedirs(v2_dir, exist_ok=True)

    with open(f"{v2_dir}/account_memo.json","w") as f:
        json.dump(memo,f,indent=4)

    with open(f"changelog/{account_id}_changes.md","w") as f:
        for change in changelog:
            f.write("- " + change + "\n")

    print("Account updated to v2")


def main():

    if len(sys.argv) < 3:
        print("Usage: python update_account_from_onboarding.py <account_id> <onboarding_file>")
        return

    account_id = sys.argv[1]
    onboarding_file = sys.argv[2]

    with open(onboarding_file) as f:
        text = f.read()

    updates = extract_updates(text)

    apply_updates(account_id, updates)


if __name__ == "__main__":
    main()