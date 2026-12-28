"""Daily follow-up demo: pick leads that are due, then record what really happened.

Every message ends with one status:
    sent       the sender confirmed it
    simulated  test mode was on, so nothing left the system
    not_sent   the sender failed, and the reason is saved
"""
import argparse

# Days to wait before a follow-up. HOT leads are left to the sales team.
WAIT_DAYS = {"WARM": 2, "COLD": 7}

# Made-up leads: name, phone, level, days since contact, opted out
LEADS = [
    ("Asha Demo", "910000000001", "WARM", 2, False),
    ("Ravi Demo", "910000000002", "WARM", 5, False),
    ("Meera Demo", "910000000003", "COLD", 8, False),
    ("Kabir Demo", "910000000004", "HOT", 3, False),
    ("Tara Demo", "910000000005", "WARM", 4, True),
    ("Dev Demo", "910000000006", "COLD", 1, False),
]


def is_due(lead):
    """A lead is due if it has not opted out and has waited long enough."""
    _, _, level, days, opted_out = lead
    return not opted_out and level in WAIT_DAYS and days >= WAIT_DAYS[level]


def fake_sender(phone, text):
    """Stands in for the WhatsApp API. It fails for one number on purpose."""
    if phone.endswith("2"):
        raise ConnectionError("number not reachable")


def run(leads, live=False, sender=fake_sender):
    """Return one log row for each lead that is due."""
    log = []
    for lead in filter(is_due, leads):
        name, phone = lead[:2]
        text = f"Hello {name}, are you still looking for a property?"
        row = {"name": name, "status": "simulated", "reason": "test mode"}
        if live:
            try:
                sender(phone, text)
                row.update(status="sent", reason="")
            except Exception as error:
                row.update(status="not_sent", reason=str(error))
        log.append(row)
    return log


def check_claim(log, claimed_sent):
    """Compare a claimed number of sent messages with the log."""
    actual = sum(row["status"] == "sent" for row in log)
    return claimed_sent == actual, actual


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--live", action="store_true", help="use the fake sender")
    parser.add_argument("--claim-sent", type=int, help="check a claimed number")
    args = parser.parse_args()

    log = run(LEADS, live=args.live)
    for row in log:
        print(f"{row['name']:<12}{row['status']:<11}{row['reason']}")
    if args.claim_sent is not None:
        ok, actual = check_claim(log, args.claim_sent)
        verdict = "matches the log" if ok else "does not match the log"
        print(f"\nClaimed sent: {args.claim_sent}. Logged as sent: {actual}. The claim {verdict}.")


if __name__ == "__main__":
    main()
