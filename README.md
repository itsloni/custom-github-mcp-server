# Custom GitHub MCP Server

A custom, containerized Python Model Context Protocol (MCP) server for GitHub built with FastMCP, ready for Docker Desktop's MCP Toolkit, Claude Desktop, and Cursor.

## Tools Included
- **list_repositories**: Lists repositories the authenticated user has access to.
- **list_issues**: Lists open issues in a repository.
- **create_issue**: Creates a new issue in a repository.

## Setup
1. Copy \nv_template.txt\ to \.env\ and add your GitHub Personal Access Token (\GITHUB_TOKEN\).
2. Build the Docker image: \docker build -t my-github-mcp:latest .\
3. Register \custom-catalog.yaml\ in Docker Desktop's MCP Toolkit and connect your client.
