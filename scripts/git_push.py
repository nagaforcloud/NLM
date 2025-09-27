#!/usr/bin/env python3
"""
Script to push current directory to a Git repository.
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path


def run_command(cmd, cwd=None):
    """
    Run a shell command and return its output.
    """
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip(), result.stderr.strip(), 0
    except subprocess.CalledProcessError as e:
        return e.stdout.strip(), e.stderr.strip(), e.returncode


def is_git_repo(path):
    """Check if the given path is a git repository."""
    git_path = Path(path) / '.git'
    return git_path.exists()


def init_git_repo():
    """Initialize a git repository if one doesn't exist."""
    print("Initializing git repository...")
    stdout, stderr, code = run_command('git init')
    
    if code != 0:
        print(f"Error initializing git repository: {stderr}")
        return False
    else:
        print("Git repository initialized successfully.")
        return True


def add_git_remote(remote_url):
    """Add or update the origin remote."""
    # Check if origin remote already exists
    stdout, stderr, code = run_command('git remote get-url origin')
    
    if code == 0:
        # Remote exists, update it
        print(f"Updating existing remote origin with URL: {remote_url}")
        stdout, stderr, code = run_command(f'git remote set-url origin {remote_url}')
        if code != 0:
            print(f"Error updating remote: {stderr}")
            return False
    else:
        # Remote doesn't exist, add it
        print(f"Adding remote origin with URL: {remote_url}")
        stdout, stderr, code = run_command(f'git remote add origin {remote_url}')
        if code != 0:
            print(f"Error adding remote: {stderr}")
            return False
    
    return True


def add_and_commit():
    """Add all files and commit them."""
    print("Adding all files...")
    stdout, stderr, code = run_command('git add .')
    if code != 0:
        print(f"Error adding files: {stderr}")
        return False

    print("Committing changes...")
    stdout, stderr, code = run_command('git commit -m "Initial commit"')
    if code != 0:
        if "nothing to commit" in stderr.lower() or code == 0:
            print("No changes to commit, proceeding...")
        else:
            print(f"Error committing changes: {stderr}")
            return False

    return True


def push_to_remote(branch='main'):
    """Push to the remote repository."""
    print(f"Pushing to remote branch '{branch}'...")
    stdout, stderr, code = run_command(f'git push -u origin {branch}')
    
    if code != 0:
        if "Updates were rejected" in stderr or "non-fast-forward" in stderr:
            print("Remote branch has changes. Attempting to pull first...")
            stdout, stderr, code = run_command(f'git pull origin {branch} --rebase')
            if code == 0:
                print("Pulled remote changes successfully, pushing again...")
                stdout, stderr, code = run_command(f'git push -u origin {branch}')
            else:
                print(f"Error during pull: {stderr}")
                return False
        else:
            print(f"Error pushing to remote: {stderr}")
            return False

    return True


def configure_git_user():
    """Configure git user name and email if not set."""
    stdout, stderr, code = run_command('git config user.name')
    if code != 0 or not stdout.strip():
        print("Setting git user name...")
        run_command('git config user.name "Automated Push Script"')

    stdout, stderr, code = run_command('git config user.email')
    if code != 0 or not stdout.strip():
        print("Setting git user email...")
        run_command('git config user.email "automated@example.com"')


def main():
    parser = argparse.ArgumentParser(description='Push current directory to a Git repository')
    parser.add_argument('repo_url', help='The URL of the Git repository to push to')
    parser.add_argument('--branch', default='main', help='The branch to push to (default: main)')
    
    args = parser.parse_args()
    
    repo_url = args.repo_url
    branch = args.branch
    
    # Validate repository URL format
    if not (repo_url.startswith(('http://', 'https://', 'git@')) and ('github.com' in repo_url or 'gitlab.com' in repo_url or 'bitbucket.org' in repo_url)):
        print(f"Warning: '{repo_url}' doesn't look like a standard Git URL, but continuing anyway...")
    
    current_dir = os.getcwd()
    
    # Check if this is already a git repo
    if not is_git_repo(current_dir):
        print("No git repository found in current directory.")
        if not init_git_repo():
            sys.exit(1)
    else:
        print("Git repository found in current directory.")
    
    # Configure git user if needed
    configure_git_user()
    
    # Add or update the remote
    if not add_git_remote(repo_url):
        sys.exit(1)
    
    # Add and commit files
    if not add_and_commit():
        print("Continuing with push attempt even with commit issues...")
    
    # Push to remote
    if push_to_remote(branch):
        print(f"Successfully pushed to {repo_url} on branch {branch}")
    else:
        print("Failed to push to remote repository.")
        sys.exit(1)


if __name__ == "__main__":
    main()