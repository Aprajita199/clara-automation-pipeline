import json
import sys

def build_prompt(memo):

    company = memo["company_name"]
    hours = memo["business_hours"]
    services = memo["services_supported"]

    prompt = f"""
You are the AI receptionist for {company}.

Business hours:
{hours["days"]} from {hours["start"]} to {hours["end"]}

Services supported:
{", ".join(services)}

During office hours:
- Greet the caller politely
- Ask how you can help
- Collect caller name and phone number
- Route or transfer the call
- If transfer fails collect details and assure callback

After hours:
- Greet caller
- Ask if it is an emergency
- If emergency collect name, number and address immediately
- Attempt emergency transfer
- If transfer fails assure quick follow-up

Do not ask unnecessary questions.
Do not mention internal tools or function calls.
Always end the call politely.
"""

    return prompt


def generate_agent_spec(account_id, version):

    memo_path = f"outputs/accounts/{account_id}/{version}/account_memo.json"

    with open(memo_path,"r") as f:
        memo = json.load(f)

    prompt = build_prompt(memo)

    agent_spec = {
        "agent_name": f"{memo['company_name']} Reception Agent",
        "voice_style": "Professional calm helpful",
        "system_prompt": prompt,
        "key_variables": {
            "business_hours": memo["business_hours"],
            "services_supported": memo["services_supported"]
        },
        "call_transfer_protocol": "Transfer caller to technician. If unavailable collect caller information.",
        "fallback_protocol": "If transfer fails collect name phone and issue and assure callback.",
        "version": version
    }

    output_path = f"outputs/accounts/{account_id}/{version}/agent_spec.json"

    with open(output_path,"w") as f:
        json.dump(agent_spec,f,indent=4)

    print("Agent spec generated for", version)

def main():

    if len(sys.argv) < 3:
        print("Usage: python generate_agent_spec.py <account_id> <version>")
        return

    account_id = sys.argv[1]
    version = sys.argv[2]

    generate_agent_spec(account_id, version)


if __name__ == "__main__":
    main()