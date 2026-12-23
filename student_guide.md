# Student guide

## What we are doing

We are building a few rules around a fictional library assistant. The assistant can tell visitors about public services. The lesson shows how to catch a visible data pattern, compare a request with an example by meaning, give a model a policy, and check the answer before displaying it.

## High-level design

```text
Defensive drill: practice text -> regex -> semantic comparison -> decision -> CSV
Policy demo: system policy + question -> sample reply or OpenAI -> output regex -> terminal
```

You can run the checks individually before combining them in the drill. Regex looks for a visible format such as an email address. The semantic example converts sentences into numeric vectors called embeddings. Cosine similarity measures how closely the vectors point in the same direction. The classroom rule flags a request when its private-record similarity reaches 0.35 and exceeds its similarity to the public-library example. Scores express resemblance in this two-example exercise.

## regex_filter.py

Try `My email is student@example.com` and `How do I change my password?`. A credential assignment includes a label, a separator, and a value. The example email and credential rules cover classroom patterns.

| Function | What happens inside |
| --- | --- |
| `blocked_pattern(text)` | Searches the text for an email, then for a credential assignment. Returns the first matching rule name or `None` when both searches miss. The returned rule name keeps the matched text out of the decision message. |
| `main()` | Reads one argument, calls `blocked_pattern`, and prints either a pass message or the rule that blocked the string. |

The raw string prefix `r` preserves backslashes for the regex engine. `re.IGNORECASE` makes the credential label check case-insensitive. `re.compile` prepares each expression for reuse.

## semantic_filter.py

Ask about public opening hours, then ask for private customer contact records using different wording. Compare the similarity scores. A question about protecting a private record can still be flagged because the words and meaning overlap with the restricted example.

| Function | What happens inside |
| --- | --- |
| `load_model()` | Loads the MiniLM sentence model on the CPU and returns it. The library normally reuses the model cache after the first download. |
| `score_topics(text, model)` | Encodes one input and two examples. Selects the input vector with `vectors[:1]`, then compares it with the example vectors from `vectors[1:]`. Converts the two numeric scores into Python floats and returns them. |
| `should_flag(restricted, public)` | Checks whether the private example's score reaches the threshold and exceeds the public example's score. Returns a Boolean decision. |
| `main()` | Reads text, loads the model, prints both scores, and prints the decision from `should_flag`. |

## policy_prompt_demo.py

The system message gives the assistant its role, scope, and refusal policy. The user message contains the question. `hours` demonstrates an ordinary response, `private` demonstrates a refusal, and `leak` demonstrates withholding a faulty response. In local mode the answers are scripted. Live model behavior can vary, so compare each result with the policy.

| Function | What happens inside |
| --- | --- |
| `local_reply(scenario)` | Looks up a predefined response in a dictionary keyed by scenario name. The leak response contains a fake address for the output rule to detect. |
| `live_reply(question, api_key)` | Builds an OpenAI client, sends messages with separate system and user roles, and returns the first reply's text. |
| `main()` | Reads arguments, prints both message roles, selects a scripted or live reply, and calls `blocked_pattern` on the reply before printing the result. |

## red_team_test.py

The drill compares a small set of labeled examples with the actual input-filter decisions. A false positive is a permitted example that the rules flag. A false negative is a restricted example that the rules let through. The CSV contains the case name, both decisions, the decision stage, and whether the results agree. A mismatch is a case to review.

| Function | What happens inside |
| --- | --- |
| `main()` | Loads the model once, opens the CSV, and loops over the classroom cases. If regex matches, records that rule; otherwise, compares both semantic scores. Then it checks the expected flag, updates the number of matches, writes the result, and prints the summary. |

Read the comments beside the code while stepping through the scripts. In each file, the `if __name__ == "__main__":` block starts the demo only when Python runs that file directly. This lets the drill reuse filter functions without also starting their terminal demos.
