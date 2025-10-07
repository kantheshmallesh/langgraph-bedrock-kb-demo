#!/usr/bin/env bash
set -euo pipefail
curl -sX POST "http://localhost:8000/chat"   -H "Content-Type: application/json"   -H "X-Session-Id: demo-session-1"   -d '{"tenant_id":"t1","user_id":"u1","message":"What does the runbook say about onboarding?"}' | jq
