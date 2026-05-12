from git import Repo
import os
import shutil
import stat


def remove_readonly(func, path, excinfo):

    os.chmod(path, stat.S_IWRITE)
    func(path)


def clone_repo(repo_url, target_dir="../data/cloned_repo"):

    # Remove old repo
    if os.path.exists(target_dir):

        shutil.rmtree(
            target_dir,
            onerror=remove_readonly
        )

    print("Cloning repository...")

    Repo.clone_from(repo_url, target_dir)

    print("Repository cloned successfully")

    return target_dir


repo_url = "https://github.com/expressjs/express.git"

clone_repo(repo_url)