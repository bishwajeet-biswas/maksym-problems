import argparse
import requests

def fetch_issues(owner, repo):
    """
    Fetch and display open issues from a GitHub repository.
    
    Args:
        owner (str): GitHub username or organization name.
        repo (str): Repository name.
    
    Note:
        Candidates are expected to implement the following:
        - Make an HTTP GET request to the GitHub API for open issues.
        - Handle HTTP errors (e.g., repository not found).
        - Limit results to the first 20 issues.
        - Print each issue in the required format: 
          [#<number>] <title> (created at <date>)
    """
    # TODO: Implement API request, error handling, and output formatting
    pass

if __name__ == "__main__":
    # Parse command-line arguments for repository owner and name
    parser = argparse.ArgumentParser(
        description="Fetch open GitHub issues for a specified repository."
    )
    parser.add_argument("--owner", required=True, help="GitHub repo owner or organization")
    parser.add_argument("--repo", required=True, help="GitHub repository name")
    args = parser.parse_args()

    # Invoke the fetch_issues function with provided arguments
    fetch_issues(args.owner, args.repo)
