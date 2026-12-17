"""
Project Robot 2 | Task 3 | Desktop SHA-256 verification
Run with Python 3.9 or later: python face_hash.py
Use --log to append synthetic test results to a local JSON Lines file.
No camera, real face data or external packages are needed.
"""

import argparse
import hashlib
import hmac
import json
import struct
from datetime import datetime, timezone
from pathlib import Path


def face_digest(data):
    """Return a lowercase SHA-256 digest for exact input bytes."""
    return hashlib.sha256(data).hexdigest()


def verify_digest(data, expected):
    """Compare exact data against a trusted reference digest."""
    return hmac.compare_digest(face_digest(data), expected)


def feature_bytes(values):
    # Match the K210's little-endian float32 representation.
    return struct.pack("<%df" % len(values), *values)


def main():
    parser = argparse.ArgumentParser(description="Verify synthetic SHA-256 samples.")
    parser.add_argument("--log", action="store_true", help="Save a local test summary.")
    args = parser.parse_args()
    sample = feature_bytes([0.25, -0.5, 1.0, 0.125])
    changed = bytes([sample[0] ^ 1]) + sample[1:]
    digest = face_digest(sample)
    checks = {
        "Known SHA-256 vector": verify_digest(
            b"abc", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        ),
        "Identical bytes": verify_digest(sample, digest),
        "Changed byte detected": not verify_digest(changed, digest),
        "64 hex characters": len(digest) == 64 and len(bytes.fromhex(digest)) == 32,
    }
    print("SHA-256 verification | Synthetic input")
    print("Original:", digest)
    print("Modified:", face_digest(changed))
    for name, ok in checks.items():
        print("PASS" if ok else "FAIL", "-", name)
    print("Passed %d of %d checks" % (sum(checks.values()), len(checks)))
    if args.log:
        # Keep the log free of facial features, identities and real digests.
        record = {"utc": datetime.now(timezone.utc).isoformat(), "checks": checks}
        with Path("sha256_checks.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps(record) + "\n")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
