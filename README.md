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
        uses: worm-holes/activate-hf-spaces-action@v1
        with:
          tokens: ${{ secrets.HF_TOKEN }}
```

### Setting up your token

1. Create a token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) (read permission is enough for your own Spaces; to restart Spaces owned by your organizations, make sure the token's user is a member).
2. Add it as a repository secret: **Settings → Secrets and variables → Actions → New repository secret**, name it `HF_TOKEN`.
3. To activate Spaces owned by multiple accounts, pass several tokens separated by `;`:
   `tokens: ${{ secrets.HF_TOKEN_1 }};${{ secrets.HF_TOKEN_2 }}`

## How it works

The action runs in a Docker container and:

1. Resolves the identity of each token, including the organizations it belongs to.
2. Lists all Spaces for those authors and filters Gradio Spaces in `SLEEPING` stage.
3. Calls `restart_space` for each one. If the server responds with `403`, it falls back to renaming the Space back and forth, which forces a restart.

## Versions

Use a specific tag to pin the action version, e.g. `@v1` or `@v1.0.0`. We recommend tagging a `v1` major tag on the commit you want to release:

```sh
git tag -a v1 -m "v1"
git push origin v1
```

## License

This project is licensed under the terms of the LICENSE file.
