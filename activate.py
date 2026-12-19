import time
import argparse
from tqdm import tqdm
from huggingface_hub import HfApi
from huggingface_hub.errors import HfHubHTTPError


class HFActivator:
    def __init__(self, tokens: str):
        self.tokens = tokens.split(";")
        self.api = HfApi()

    def _parse_authors(self, token: str):
        names = [self.api.whoami(token=token, cache=True)["name"]]
        orgs = self.api.get_user_overview(username=names[0]).orgs
        for org in orgs:
            names.append(org.name)

        return names

    def _list_sleeping_spaces(self, token: str):
        sleeping_spaces = []
        authors = self._parse_authors(token)
        for author in authors:
            spaces = self.api.list_spaces(author=author, token=token)
            for space in tqdm(spaces, desc=f"Filtering {author} spaces"):
                space_stage = self.api.get_space_runtime(space.id, token=token).stage
                if space.sdk == "gradio" and space_stage == "SLEEPING":
                    sleeping_spaces.append(space.id)

        return sleeping_spaces

    def _restart_space(self, space_id: str, token: str):
        try:
            self.api.restart_space(space_id, token=token)
        except HfHubHTTPError as e:
            if e.response.status_code == 403:
                owner, repo_name = space_id.split("/", 1)
                tmp_name = f"{owner}/{repo_name}_{int(time.time())}"
                self.api.move_repo(space_id, tmp_name, repo_type="space", token=token)
                time.sleep(2)
                self.api.move_repo(tmp_name, space_id, repo_type="space", token=token)

    def _activate_spaces(self):
        activated_spaces = []
        for token in self.tokens:
            sleeping_spaces = self._list_sleeping_spaces(token)
            for space_id in sleeping_spaces:
                self._restart_space(space_id, token)

            activated_spaces += sleeping_spaces

        if activated_spaces:
            print(", ".join(activated_spaces) + " activated!")
        else:
            print("No sleeping space found...")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Activate HF spaces")
    parser.add_argument("--tokens", required=True, help="Your HF Access Tokens")
    args = parser.parse_args()
    HFActivator(args.tokens)._activate_spaces()
