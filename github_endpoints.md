# GitHub REST API Endpoints
Base URL: https://api.github.com
Headers required for all requests:
- Authorization: Bearer <GITHUB_TOKEN>
- Accept: application/vnd.github+json
- X-GitHub-Api-Version: 2022-11-28

## Endpoint 1: List Repositories
- Method: GET
- Path: /user/repos
- Description: Lists repositories that the authenticated user has access to.

## Endpoint 2: List Repository Issues
- Method: GET
- Path: /repos/{owner}/{repo}/issues
- Description: Lists open issues in a specific repository.

## Endpoint 3: Create an Issue
- Method: POST
- Path: /repos/{owner}/{repo}/issues
- Body JSON: {"title": "string", "body": "string"}
- Description: Creates a new issue in a specific repository.
