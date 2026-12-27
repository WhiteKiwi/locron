#!/bin/sh
# Only a manually dispatched canonical stable tag can publish. Recheck remote
# tag identity immediately before each publication boundary; no tag mutation.
set -eu
[ "${GITHUB_EVENT_NAME:-}" = workflow_dispatch ]
[ "${GITHUB_REPOSITORY:-}" = WhiteKiwi/locron ]
[ "${GITHUB_REF_TYPE:-}" = tag ]
[ "${GITHUB_REF:-}" = "refs/tags/${GITHUB_REF_NAME:?}" ]
python3 -B scripts/release-assets.py plan "$GITHUB_REF_NAME"
sha=$(git rev-parse HEAD)
[ "$sha" = "$(git rev-parse "$GITHUB_SHA^{commit}")" ]
refs=$(git ls-remote --exit-code origin "$GITHUB_REF" "$GITHUB_REF^{}")
# An annotated tag contributes both object and peeled commit. A lightweight
# tag contributes exactly its commit. Reject missing, duplicate or extra rows.
remote_sha=$(printf '%s\n' "$refs" | awk -v ref="$GITHUB_REF" '
    $2 == ref { direct=$1; n++; next }
    $2 == ref "^{}" { peeled=$1; p++; next }
    { bad=1 }
    END { if (bad || n != 1 || p > 1) exit 1; print p ? peeled : direct }
')
[ "$sha" = "$remote_sha" ]
