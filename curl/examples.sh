#!/usr/bin/env bash
# Every route of the Vkob API with curl. Run: VKOB_KEY=vkob_... bash curl/examples.sh
set -euo pipefail
: "${VKOB_KEY:?Set VKOB_KEY first. Get a key at https://portal.vkob.com}"
URL="${VKOB_URL:-https://portal.vkob.com}"
SAMPLES="$(cd "$(dirname "$0")/../samples" && pwd)"

# From a pipe, so that the key does not show in the list of processes
auth() { printf 'Authorization: Bearer %s\n' "$VKOB_KEY"; }

text() { # route, JSON
  curl -sS --fail-with-body "$URL/v1/$1" -H @<(auth) -H "Content-Type: application/json" -d "$2"
  echo
}
file() { # route, content type, file, then more curl options
  local route=$1 type=$2 path=$3; shift 3
  curl -sS --fail-with-body "$URL/v1/file/$route" -H @<(auth) -H "Content-Type: $type" --data-binary "@$path" "$@"
  echo
}

echo "# Mask a text"
text redact '{"text": "Hi, Nadia Ferreira here. Call me at 902-555-0147."}'

echo "# List what was found"
text detect '{"text": "Write to nadia.ferreira@example.com."}'

echo "# Keep the last four digits of a card"
text redact '{"text": "Paid with 4111 1111 1111 1111.", "replace": {"default": "label", "payment_card": {"as": "mask", "keep_last": 4}}}'

echo "# Replace values with tokens"
text tokenize '{"text": "Write to nadia.ferreira@example.com."}'

echo "# Put the values back"
text restore '{"text": "I wrote to [EMAIL_1_C153CA].", "vault": {"tag": "C153CA", "values": {"EMAIL_1": "nadia.ferreira@example.com"}}}'

echo "# Mask a table, with made-up values"
file redact text/csv "$SAMPLES/clients.csv" -H 'X-VKOB-Options: {"replace": "fake", "locale": "en_CA"}'

echo "# Mask a JSON file"
file redact application/json "$SAMPLES/order.json"

echo "# The text read in a PDF"
file text application/pdf "$SAMPLES/referral.pdf"

echo "# What was found in a Word file"
file detect application/octet-stream "$SAMPLES/referral.docx"
