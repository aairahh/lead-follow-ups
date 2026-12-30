# Lead follow-ups

An n8n workflow that messages quiet leads every day and records what really happened to each message.

**Recording of the live workflows (57 seconds):** https://drive.google.com/file/d/1QkWl4fH8sqKmU0Cq-NaUB4GLeeg2d5Y2/view

## Why it matters

An automation can report "follow-up done" when nothing was sent. This one saves one of three results for every message:

| Result | Meaning |
| --- | --- |
| `sent` | The sender confirmed it |
| `simulated` | Test mode was on, so nothing left the system |
| `not_sent` | Sending failed, and the reason is saved |

## How it works

```mermaid
flowchart LR
    A[Every day at 11 AM] --> B[Pick leads that are due]
    B --> C[Prepare the message]
    C --> D{Test mode?}
    D -->|yes| E[Mark as simulated]
    D -->|no| F[Send]
    F -->|worked| G[Record the result]
    F -->|failed| H[Mark as not sent]
    E --> G
    H --> G
```

WARM leads wait 2 days and COLD leads wait 7. HOT leads stay with the sales team, and people who opted out are never messaged.

## Results

The live system was built at Neovra AI for a property agency in Pune. It was set up as separate n8n workflows from 8 December 2026. On 16 December the n8n dashboard showed **1,338 production runs with no failures**, 2.15 seconds on average, across the whole workspace. The CRM dashboard showed **36 leads scored** and 2 site visits.

In the demo, three of six leads are due. With test mode on, all three are `simulated`. With it off, two are `sent` and one is `not_sent`, because the pretend sender fails for one number.

## Code

| File | What it does |
| --- | --- |
| [workflow.json](workflow.json) | The n8n workflow, ready to import |
| [follow_up.py](follow_up.py) | The same steps in Python |
| [test_follow_up.py](test_follow_up.py) | Tests |

## Try it

1. In n8n, create a workflow and choose **Import from file**.
2. Select `workflow.json`.
3. Press **Execute workflow**. No account or API key is needed.

`follow_up.py` holds the same rules in Python. It can also compare a claimed number of sent messages with the log:

```bash
python follow_up.py --live --claim-sent 3
python -m unittest
```

```text
Claimed sent: 3. Logged as sent: 2. The claim does not match the log.
```

## My role

I co-founded Neovra AI and work on n8n workflows, API connections, output testing and client scoping. The live system is team work.

## Limits

- This is a public rebuild with made-up data. The client's workflow and customer data stay private.
- The demo files were written with help from Claude and tested in n8n 1.123 in December 2026.
