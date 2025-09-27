# Git Push Script

This script allows you to push the current directory to any Git repository by providing the repository URL.

## Usage

```bash
python scripts/git_push.py <repository_url> [--branch BRANCH_NAME]
```

### Examples:

- Push to a GitHub repository:
```bash
python scripts/git_push.py https://github.com/username/repository.git
```

- Push to a specific branch:
```bash
python scripts/git_push.py https://github.com/username/repository.git --branch develop
```

- Using SSH URL:
```bash
python scripts/git_push.py git@github.com:username/repository.git
```

## Features

- Automatically initializes a Git repository if one doesn't exist
- Configures git user name and email if not already set
- Adds all files in the current directory
- Commits with "Initial commit" message
- Handles remote repository setup (adds or updates origin)
- Attempts to handle merge conflicts by pulling first if needed
- Provides detailed status messages during the process
- Works with GitHub, GitLab, and Bitbucket repositories

## Requirements

- Git must be installed and accessible from the command line
- Appropriate permissions to push to the target repository
- Valid Git repository URL

## Notes

- The script will configure a default git user name ("Automated Push Script") and email ("automated@example.com") if none are set
- If there are uncommitted changes in the remote repository, the script will attempt to pull them before pushing
- The script uses `git push -u origin <branch>` to set up tracking for the branch