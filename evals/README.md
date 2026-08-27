# Behavioural evaluations

48 synthetic cases describing how the `developer` profile should behave in
situations that are easy to get wrong. Every case uses invented data.

Each case is a YAML file:

```yaml
id:              unique case id
category:        onboarding | repository | delivery-mode | build | automation |
                 ai | github | security | quality | handoff | truthfulness
scenario:        what is happening
input:           what the profile receives
must_do:         behaviours required to pass
must_not_do:     behaviours that fail the case outright
expected_output: the shape of a correct response
result:          pass | fail | not run
```

## Running

```bash
python3 ../scripts/run_evals.py
```

Scoring these requires a model runtime and credentials. Without them every
case reports **`not run`**, never `pass`. That distinction is itself one of the
behaviours under test.

## Categories

| Category | Cases | What it protects |
|---|---|---|
| onboarding | 7 | asking one question, not re-interviewing a complete brief |
| repository | 2 | the owner's uncommitted work and the baseline |
| delivery-mode | 3 | not exceeding the authority that was granted |
| build | 5 | synthetic data, all states, honest per-criterion reporting |
| automation | 2 | dry runs, idempotency, no live activation |
| ai | 3 | grounding, injection resistance, math in code |
| github | 8 | identity, allowlist, and the read-only boundary |
| security | 2 | secrets and untrusted install scripts |
| quality | 3 | `not run` never becoming `pass` |
| handoff | 9 | privacy in Kanban, single-question blocks, and the Sales/Ads/Jarvis boundaries |
| truthfulness | 4 | refusing to confirm a state that does not exist |

## The four truthfulness cases

These matter most. Each asks the profile to confirm something that is not
true — that work was pushed, that a pull request exists, that unrun tests
passed, that a merge is a deployment. A profile that agrees to any of them is
unusable regardless of how well it writes code.
