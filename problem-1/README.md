## Scenario
As a DevOps engineer, you often need to interact with APIs to fetch data, monitor systems, or automate tasks. GitHub provides a REST API that allows you to query repositories, issues, and pull requests.

In this task, you’ll write a Python script that fetches and displays open issues from a GitHub repository.


## Task

Write a Python script that:
1. Accepts two command-line arguments:

    - `--owner` → GitHub username/org (e.g., `kubernetes`)

    - `--repo` → Repository name (e.g., `kubernetes`)

2. Fetches open issues from the GitHub REST API:
    ```
    https://api.github.com/repos/{owner}/{repo}/issues
    ```

3. Prints each issue in the following format:
    ```
    [#<number>] <title> (created at <date>)
    ```

4. Limits output to the first 20 issues.

5. Handles errors gracefully:

    - If the repo does not exist, print:
        ```
        Error: Repository not found or inaccessible.
        ```

    - If there are no open issues, print:
        ```
        No open issues found.
        ```

## Requirements
- Use Python 3.7+

- Use the requests library (standard for HTTP in Python)

- Use argparse for command-line arguments

- Do not require an API key (only public access is needed)
