# Clara Automation Pipeline

Zero-Cost Demo Call → Retell Agent → Onboarding Update Automation

## Overview

This project implements an automated pipeline that converts customer demo calls into a structured AI agent configuration and then updates that configuration when onboarding information arrives.

The system extracts structured business data from call transcripts, generates a Retell agent specification, and updates that agent when onboarding changes occur.

The entire pipeline runs locally using free tools and produces versioned outputs with clear change tracking.

---

# Problem Statement

Companies often conduct a **demo call** to understand a client’s business and configure an AI receptionist or voice agent.

Later, during **onboarding**, additional business rules or updates are provided.

Manually updating agent configurations is error-prone and time-consuming.

This project automates the process by:

1. Extracting structured data from demo transcripts
2. Generating an AI agent configuration
3. Applying onboarding updates
4. Creating versioned outputs and visual change tracking

---

# Key Features

### Automated Pipeline

Demo transcripts automatically generate a structured account memo and Retell agent configuration.

### Versioned Agent Configurations

Each account maintains separate versions:

```
v1 → Generated from demo call
v2 → Updated after onboarding
```

### Batch Dataset Processing

The pipeline automatically processes multiple accounts from the dataset.

```
dataset/demo/
dataset/onboarding/
```

### Structured JSON Outputs

Each account produces:

```
account_memo.json
agent_spec.json
```

### Changelog Tracking

All onboarding updates are tracked in changelog files.

### Visual Diff Viewer

A web-based viewer highlights differences between:

```
v1 account configuration
v2 updated configuration
```

---

# System Architecture

```
Demo Transcript
        │
        ▼
extract_account_memo.py
        │
        ▼
Account Memo JSON (v1)
        │
        ▼
generate_agent_spec.py
        │
        ▼
Agent Spec (v1)
        │
        ▼
Stored in Outputs
        │
        ▼
Onboarding Transcript
        │
        ▼
update_account_from_onboarding.py
        │
        ▼
Updated Account Memo (v2)
        │
        ▼
generate_agent_spec.py
        │
        ▼
Agent Spec (v2)
        │
        ▼
Changelog + Diff Viewer
```

---

# Project Structure

```
clara-automation-pipeline
│
├── dataset
│   ├── demo
│   │   ├── account_001.txt
│   │   ├── account_002.txt
│   │   ├── account_003.txt
│   │   ├── account_004.txt
│   │   └── account_005.txt
│   │
│   └── onboarding
│       ├── account_001.txt
│       ├── account_002.txt
│       ├── account_003.txt
│       ├── account_004.txt
│       └── account_005.txt
│
├── scripts
│   ├── extract_account_memo.py
│   ├── generate_agent_spec.py
│   ├── update_account_from_onboarding.py
│   └── run_full_pipeline.py
│
├── outputs
│   └── accounts
│       └── account_x
│           ├── v1
│           │   ├── account_memo.json
│           │   └── agent_spec.json
│           └── v2
│               ├── account_memo.json
│               └── agent_spec.json
│
├── changelog
│   └── account_changes.md
│
├── dashboard
│   └── diff_viewer.html
│
├── workflows
└── README.md
```

---

# Running the Pipeline

Run the entire pipeline with one command.

```
python scripts/run_full_pipeline.py
```

The pipeline will:

1. Process demo transcripts
2. Generate account memo JSON
3. Generate Retell agent specification (v1)
4. Process onboarding transcripts
5. Update account memo
6. Generate updated agent specification (v2)
7. Create changelog entries

Example output:

```
Processing demo: account_001
Account memo created
Agent spec generated for v1

Processing onboarding: account_001
Account updated to v2
Agent spec generated for v2

Pipeline complete
```

---

# Viewing Version Differences

Start a local server:

```
python -m http.server 8000
```

Open in browser:

```
http://localhost:8000/dashboard/diff_viewer.html
```

Enter an account ID to view differences between:

```
v1 configuration
v2 updated configuration
```

The viewer highlights all fields that changed after onboarding.

---

# Zero-Cost Design

This system complies with the assignment’s **zero-spend requirement**.

No paid APIs or services are used.

The pipeline uses:

* Python scripts
* rule-based data extraction
* JSON file storage
* local browser visualization

---

# Limitations

The extraction logic is currently rule-based and assumes semi-structured transcripts.

In a production system this could be improved using:

* local open-source LLMs
* advanced NLP extraction
* automated speech-to-text

---

# Future Improvements

Possible extensions include:

* n8n orchestration workflows
* database-backed account storage
* automatic transcript ingestion
* interactive admin dashboard
* real-time agent configuration deployment

---

# Demo Video

A Loom video demonstrates:

1. Running the full pipeline
2. Generated outputs
3. Version updates
4. Diff viewer functionality
