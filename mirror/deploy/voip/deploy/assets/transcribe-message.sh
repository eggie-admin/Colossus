#!/usr/bin/env bash
# transcribe-message.sh — RUNG 1 WORKER STUB (honest placeholder).
#
# extensions.conf [lum-takemessage] calls this with the recorded
# message wav. The real worker (on-box transcription -> transcript
# + summary files -> call_messages pointers in MariaDB) ships with
# the answering build, NOT with this package — see BUILD-STATUS.md.
#
# Until it lands, this stub does the only honest things available:
# leaves a marker beside the recording saying transcription is
# pending, and exits 0 so the call completes (the greeting already
# promised the message is in Geoffrey's hands; the recording IS
# saved, only the transcript waits).
set -u
wav="${1:-}"
[ -n "$wav" ] && [ -f "$wav" ] || exit 0
marker="${wav%.wav}.TRANSCRIPTION-PENDING.txt"
{
  echo "Transcription pending — Rung 1 worker not yet installed."
  echo "Recording: $wav"
  echo "Marked: $(date -Is)"
} > "$marker" 2>/dev/null || true
exit 0
