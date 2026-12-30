"""GitHub MCP server: list repositories, list issues, and create issues."""

import os
from typing import Any

import httpx
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()

GITHUB_API = "https://api.github.com"
mcp = FastMCP("github")


def _headers() -> dict[str, str]:
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        raise RuntimeError(
            "GITHUB_TOKEN is not set. Add your token to .env (see env_template.txt)."
        )
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def _request(method: str, path: str, **kwargs: Any) -> Any:
    with httpx.Client(base_url=GITHUB_API, headers=_headers(), timeout=30.0) as client:
        response = client.request(method, path, **kwargs)

    if response.is_success:
        if response.status_code == 204 or not response.content:
            return None
        return response.json()

    detail = response.text
    try:
        payload = response.json()
        if isinstance(payload, dict) and payload.get("message"):
            detail = str(payload["message"])
    except ValueError:
        pass
    raise RuntimeError(f"GitHub API error {response.status_code}: {detail}")


@mcp.tool()
def list_repositories(per_page: int = 30, page: int = 1) -> list[dict[str, Any]]:
    """List repositories the authenticated GitHub user has access to.

    Includes repositories the user owns, collaborates on, and can access
    through an organization. Results are ordered by most recently updated.
    """
    repos = _request(
        "GET",
        "/user/repos",
        params={
            "type": "all",
            "sort": "updated",
            "per_page": per_page,
            "page": page,
        },
    )
    return [
        {
            "name": repo.get("name"),
            "full_name": repo.get("full_name"),
            "private": repo.get("private"),
            "description": repo.get("description"),
            "html_url": repo.get("html_url"),
            "default_branch": repo.get("default_branch"),
        }
        for repo in repos
    ]


@mcp.tool()
def list_issues(
    owner: str,
    repo: str,
    per_page: int = 30,
    page: int = 1,
) -> list[dict[str, Any]]:
    """List open issues in a repository.

    Pull requests are omitted. owner is the user or organization, and repo
    is the repository name.
    """
    items = _request(
        "GET",
        f"/repos/{owner}/{repo}/issues",
        params={"state": "open", "per_page": per_page, "page": page},
    )
    return [
        {
            "number": item.get("number"),
            "title": item.get("title"),
            "state": item.get("state"),
            "html_url": item.get("html_url"),
            "user": (item.get("user") or {}).get("login"),
            "body": item.get("body"),
        }
        for item in items
        if "pull_request" not in item
    ]


@mcp.tool()
def create_issue(owner: str, repo: str, title: str, body: str = "") -> dict[str, Any]:
    """Create a new issue in a repository.

    owner is the user or organization, repo is the repository name, title is
    required, and body is the optional issue description.
    """
    created = _request(
        "POST",
        f"/repos/{owner}/{repo}/issues",
        json={"title": title, "body": body},
    )
    return {
        "number": created.get("number"),
        "title": created.get("title"),
        "state": created.get("state"),
        "html_url": created.get("html_url"),
        "body": created.get("body"),
    }


if __name__ == "__main__":
    mcp.run()
