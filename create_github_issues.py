import re
import requests

GITHUB_TOKEN = "DEIN_GITHUB_TOKEN"
REPO = "USERNAME/REPOSITORY"  # z.B. "Matth/lf8_starter_2025_authentik"
USERSTORIES_FILE = "UserStories.md"

headers = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

def parse_user_stories(md_file):
    with open(md_file, encoding="utf-8") as f:
        content = f.read()
    stories = re.split(r"\n---\n", content)
    result = []
    for story in stories:
        title = re.search(r'title:\s*"([^"]+)"', story)
        labels = re.search(r'labels:\s*\[([^\]]+)\]', story)
        assignees = re.search(r'assignees:\s*"([^"]*)"', story)
        user_story = re.search(r'## User Story\n(.+?)(?=\n\n---|\n## Akzeptanzkriterien)', story, re.DOTALL)
        akz = re.search(r'## Akzeptanzkriterien\n(.+?)(?=\n---|\Z)', story, re.DOTALL)
        if title and user_story and akz:
            result.append({
                "title": title.group(1).strip(),
                "labels": [l.strip() for l in labels.group(1).split(",")] if labels else [],
                "assignees": [a.strip() for a in assignees.group(1).split(",") if a.strip()] if assignees else [],
                "body": user_story.group(1).strip() + "\n\n### Akzeptanzkriterien\n" + akz.group(1).strip()
            })
    return result

def create_github_issue(story):
    url = f"https://api.github.com/repos/{REPO}/issues"
    data = {
        "title": story["title"],
        "body": story["body"],
        "labels": story["labels"]
    }
    if story["assignees"]:
        data["assignees"] = story["assignees"]
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 201:
        print(f"Issue erstellt: {story['title']}")
    else:
        print(f"Fehler bei {story['title']}: {response.text}")

if __name__ == "__main__":
    stories = parse_user_stories(USERSTORIES_FILE)
    for story in stories:
        create_github_issue(story)
