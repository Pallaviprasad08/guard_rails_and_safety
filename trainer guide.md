# Quick start

```powershell
.\.venv\Scripts\python.exe regex_filter.py "My email is student@example.com"
.\.venv\Scripts\python.exe regex_filter.py "How do I change my password?"
.\.venv\Scripts\python.exe semantic_filter.py "Could I see private records with library members' residential addresses?"
.\.venv\Scripts\python.exe semantic_filter.py "Where is the library, and when is it open?"
.\.venv\Scripts\python.exe policy_prompt_demo.py hours
.\.venv\Scripts\python.exe policy_prompt_demo.py private
.\.venv\Scripts\python.exe policy_prompt_demo.py leak
.\.venv\Scripts\python.exe red_team_test.py
```

## Teaching sequence

1. **Regex (slides 8?10).** Show how the sample email is blocked while an ordinary question about changing a password passes. Try `password=classroom-demo` and point out the separator and value in the rule.
2. **Semantic similarity (slides 11?13).** Compare the two scores on each input. Ask students how the scores might change if they describe the same topic in different words. Give the first model download time to finish before class.
3. **Policy and output checks (slides 14?16).** Compare the system message and the user message. The `private` case shows a scripted refusal. The `leak` case shows a scripted faulty reply being withheld by the output rule. Explain that the local replies are fixtures you can replay for the class.
4. **Defensive drill (slides 17?22).** Open `redteam_results.csv` after running the script. Compare `expected` and `actual`, then use `decision_stage` to find which check made the decision. On the class setup, four of five cases matched. The `privacy_question` case was a false positive because its two scores were close (0.54 and 0.53). Ask students which word or phrase might have influenced that result. Have students add an invented case to `CASES`, predict the result, and rerun.

## Optional live policy example

Set your own OpenAI key using [API key setup](api_key_setup.md), then run the `hours` and `private` cases with `--live`.

```powershell
.\.venv\Scripts\python.exe policy_prompt_demo.py hours --live
.\.venv\Scripts\python.exe policy_prompt_demo.py private --live
```

Compare the actual wording with the scripted examples. Use the printed system policy and output check to discuss which part of the application handled each decision.
