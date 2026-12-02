
import json
import hashlib
import sys
from pathlib import Path

ZERO_HASH = "0" * 64

def calculate_hash(record):
    payload = {
        key: value
        for key, value in record.items()
        if key != "record_hash"
    }

    canonical_json = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )

    return hashlib.sha256(
        canonical_json.encode("utf-8")
    ).hexdigest()


def verify_chain():
    file_path = (
        Path(__file__).parent
        / "examples"
        / "synthetic-evidence-chain.json"
    )

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: Cannot read evidence file: {error}")
        return False

    ledger = data.get("ledger")

    if not isinstance(ledger, list) or not ledger:
        print("ERROR: Ledger is missing or empty.")
        return False

    previous_hash = ZERO_HASH

    for expected_sequence, record in enumerate(ledger, start=1):

        if record.get("sequence") != expected_sequence:
            print(f"ERROR: Invalid sequence at record {expected_sequence}.")
            return False

        if record.get("prev_hash") != previous_hash:
            print(f"ERROR: Previous hash mismatch at record {expected_sequence}.")
            return False

        stored_hash = record.get("record_hash")

        if not isinstance(stored_hash, str):
            print(f"ERROR: Missing record hash at record {expected_sequence}.")
            return False

        calculated_hash = calculate_hash(record)

        if calculated_hash != stored_hash:
            print(f"ERROR: SHA-256 mismatch at record {expected_sequence}.")
            return False

        print(f"Record {expected_sequence}: VERIFIED")

        previous_hash = stored_hash

    print("\nSUCCESS: All evidence records and chain links are valid.")
    return True


if __name__ == "__main__":
    sys.exit(0 if verify_chain() else 1)
