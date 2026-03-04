import os
import subprocess

demo_folder = "dataset/demo"
onboarding_folder = "dataset/onboarding"

for file in os.listdir(demo_folder):

    account_id = file.replace(".txt", "")
    demo_path = f"{demo_folder}/{file}"

    print("Processing demo:", account_id)

    subprocess.run(["python", "scripts/extract_account_memo.py", account_id, demo_path])
    subprocess.run(["python", "scripts/generate_agent_spec.py", account_id, "v1"])


for file in os.listdir(onboarding_folder):

    account_id = file.replace(".txt", "")
    onboarding_path = f"{onboarding_folder}/{file}"

    print("Processing onboarding:", account_id)

    subprocess.run(["python", "scripts/update_account_from_onboarding.py", account_id, onboarding_path])
    subprocess.run(["python", "scripts/generate_agent_spec.py", account_id, "v2"])


print("Pipeline complete")