# from github import Github
import requests
import json

def github_openissues(repo, owner):
    # print(f"https://api.github.com/repos/{owner}/{repo}/issues")
    custom_repo = f"https://api.github.com/repos/{owner}/{repo}/issues"
    my_repo_issues = requests.get(custom_repo)
    for iss in my_repo_issues.json():
        
        print(iss["number"], iss["title"], iss["created_at"])
    

# print("python-style-guide", "kenshoo")    

# print(github_openissues("python-style-guide", "kenshoo"))


