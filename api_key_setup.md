# API key for the optional live policy demo

The default exercises need zero API keys. The semantic lesson downloads [the public MiniLM model](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) on first use and performs comparisons locally. The optional `policy_prompt_demo.py --live` exercise requires your own OpenAI API key.

1. Sign in to the OpenAI API platform and select the project used for class. Ask the instructor for access if the class provides a project.
2. Open the project's **API Keys** settings and choose **Create new secret key**. Give it a lesson-specific name and copy the secret. [OpenAI project key instructions](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform)
3. In your own copy of `code`, run `Copy-Item .env.example .env` if `.env` is absent. In an editor, paste the key after `OPENAI_API_KEY=` and save the file. Keep the key private. The key can be the same personal OpenAI project key you use for the Observability lesson.
4. Confirm that the project has API usage available and can use the model in `OPENAI_MODEL`. Live calls consume API usage. Try `.\.venv\Scripts\python.exe policy_prompt_demo.py hours --live`.
