# Activate Hugging Face Spaces

A GitHub Action that wakes up sleeping Gradio Spaces on Hugging Face. It scans every Space owned by you and your organizations, and restarts the ones that are in `SLEEPING` stage.

## Inputs

| Input    | Description                                    | Required |
| -------- | ---------------------------------------------- | -------- |
| `tokens` | Hugging Face access token(s), separated by `;` | `true`   |

## Usage

```yaml
name: Wake up my Spaces

on:
  schedule:
    - cron: '0 */2 * * *' # every 2 hours
  workflow_dispatch:

jobs:
  activate:
    runs-on: ubuntu-latest
    steps:
      - name: Activate sleeping Spaces
        uses: worm-holes/activate-hf-spaces-action@main
        with:
          tokens: ${{ secrets.HF_TOKENS }}
```

### Setting up your token

1. Create a token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) (read permission is enough for your own Spaces; to restart Spaces owned by your organizations, make sure the token's user is a member).
2. Add it as a repository secret: **Settings → Secrets and variables → Actions → New repository secret**, name it `HF_TOKENS`.
3. To activate Spaces owned by multiple accounts, pass several tokens separated by `;`.

## How it works

The composite action runs directly on the GitHub-hosted runner and:

1. Resolves the identity of each token, including the organizations it belongs to.
2. Lists all Spaces for those authors and filters Gradio Spaces in `SLEEPING` stage.
3. Calls `restart_space` for each one. If the server responds with `403`, it falls back to renaming the Space back and forth, which forces a restart.

## Versions

Reference the action with `@main` to always use the latest commit on the main branch.

## License

This project is licensed under the terms of the LICENSE file.
