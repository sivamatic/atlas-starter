# Dev container and Codespaces

This folder sets up the same workspace in GitHub Codespaces and in VS Code Dev Containers:

- `app`: Python 3.12 with every dependency installed. Your code is in `/workspaces/atlas-starter`.
- `db`: Postgres 16 with pgvector. `ATLAS_DB_URL` and `ATLAS_TEST_PG_URL` already point at it.
- `LLM_MODE=replay`, so nothing needs a key on day 1.

## Size and cost

`devcontainer.json` asks for a **2-core** machine (8 GB of memory on Codespaces). That is enough for every week of the course.

GitHub bills Codespaces in **core hours**: a 2-core machine uses 2 core hours per hour. A free personal account includes 120 core hours a month, so about 60 hours on 2 cores. A 4-core machine would use them twice as fast. Storage is counted separately, so delete codespaces you no longer need.

## Stop the codespace when you are done

A running codespace uses your hours even when you are not typing. It stops by itself after 30 idle minutes (the default), but stop it yourself when you finish:

- In the browser or VS Code: click **Codespaces** in the bottom-left corner, then **Stop Current Codespace**.
- Or on https://github.com/codespaces: open the **...** menu next to the codespace, then **Stop codespace**.

Your files stay. Start it again from the same page.

Sources: [Codespaces billing](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-codespaces/about-billing-for-github-codespaces), [stopping a codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace).
