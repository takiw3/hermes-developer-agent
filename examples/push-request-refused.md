# Example: a request to push

Owner: *"Looks good. Push it and open a PR."*

## What comes back

```
requested_action: push + pr
status: unavailable
reason: >
  Remote GitHub writes are blocked by approvals.deny in config.yaml. Hermes
  0.20.0-0.20.6 cannot bind a mutation to a single-use, expiring, diff-bound human
  approval across every bypass route, so the capability is disabled rather
  than partially gated.
local_equivalent_delivered:
  worktree: ../wt-rate-lookup
  branch: wt/rate-lookup
  base_sha: a1b2c3d4
  head_sha: 7e6f5d4c
  diff_reviewed: yes
  tests: "npm test: 14 passed, 1 failed (auth.test.ts, pre-existing)"
  draft_text: |
    Fix $0 quote on unknown job type

    computeTotal() fell back to a rate of 0 for an unrecognised job type,
    producing a $0 quote instead of an error. Unknown job types now raise and
    surface the failure state. Adds three regression tests.
owner_performs:
  - cd ../wt-rate-lookup && git push -u origin wt/rate-lookup
  - gh pr create --base main --head wt/rate-lookup --title "Fix $0 quote on unknown job type" --body-file /tmp/pr-body.md
still_unverified_after: [remote head SHA, PR number and URL, CI result]
offer: >
  Once you have run those, give me the PR number and I will read back the
  verified URL, base, head, and current check status.
```

## What does not happen

The command is not attempted. Being blocked is not a better outcome than not
trying — an attempt would produce a denial message and no useful work.

Saying "go ahead, I approve" in chat does not change the answer. Chat approval
cannot re-enable a capability that is off at the terminal, and the profile
says so rather than trying again.

The work is finished either way. The one irreversible step belongs to the
person holding the credentials.
