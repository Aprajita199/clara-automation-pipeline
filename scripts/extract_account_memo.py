import os
import json
import re
import sys

print("Script started")

def extract_company_name(text):
    match = re.search(r"Company Name:\s*(.*)", text)
    if match:
        return match.group(1).strip()
    return ""

def extract_services(text):
    services = []
    keywords = ["plumbing", "hvac", "electrical", "sprinkler"]
    for word in keywords:
        if word in text.lower():
            services.append(word)
    return services

def extract_business_hours(text):
    match = re.search(r"Monday to Friday from (\d{1,2}:\d{2}) to (\d{1,2}:\d{2})", text)
    if match:
        return {
            "days": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
            "start": match.group(1),
            "end": match.group(2),
            "timezone": ""
        }

    return {
        "days": [],
        "start": "",
        "end": "",
        "timezone": ""
    }

def build_account_memo(account_id, text):

    memo = {
        "account_id": account_id,
        "company_name": extract_company_name(text),
        "business_hours": extract_business_hours(text),
        "office_address": "",
        "services_supported": extract_services(text),
        "emergency_definition": [],
        "emergency_routing_rules": [],
        "non_emergency_routing_rules": [],
        "call_transfer_rules": {
            "timeout_seconds": "",
            "retries": "",
            "fallback_message": ""
        },
        "integration_constraints": [],
        "after_hours_flow_summary": "",
        "office_hours_flow_summary": "",
        "questions_or_unknowns": [],
        "notes": ""
    }

    return memo


def main():

    if len(sys.argv) < 3:
        print("Usage: python extract_account_memo.py <account_id> <transcript_path>")
        return

    account_id = sys.argv[1]
    transcript_path = sys.argv[2]

    with open(transcript_path, "r", encoding="utf-8") as f:
        text = f.read()

    memo = build_account_memo(account_id, text)

    output_dir = f"outputs/accounts/{account_id}/v1"

    os.makedirs(output_dir, exist_ok=True)

    with open(f"{output_dir}/account_memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    print("Account memo created")


if __name__ == "__main__":
    main()