# Webcam hand tracking: project notes

Claude keeps this file up to date. Zeel can edit it too.

**Goal:** learn how to build and train a model that finds a human hand in webcam video (a detector), then follow it from frame to frame (a tracker).

**How we work:** Zeel creates and codes. Claude explains, guides and checks.

## Where we are

Last updated: 24 December 2026

- [x] Create an empty git repo
- [x] Choose what to detect: a human hand
- [x] Open the project in VS Code with a Git Bash terminal
- [x] Create the virtual environment (`.venv`)
- [x] Switch it on and check it with `which python`
- [x] Tell git to ignore `.venv`
- [ ] Set the git name and email, then make the first commit **(we are here)**
- [x] Install OpenCV
- [x] Zeel writes a webcam script
- [ ] Connect the repo to GitHub and push
- [ ] Try a detector that someone else already trained
- [ ] Train a hand detector
- [ ] Add tracking

## Every time you open a new terminal

```bash
export PATH="/usr/bin:$PATH"
source .venv/Scripts/activate
which python
```

The last line should end in `.venv/Scripts/python`.

## Commands explained

| Command | What it does |
|---|---|
| `python.exe -m venv .venv` | Runs Python's environment maker (`-m venv`) and puts the result in a folder called `.venv`. Needed once. |
| `export PATH="/usr/bin:$PATH"` | `PATH` is the list of folders bash searches for programs, in order. This puts Git Bash's own tools first. Without it, a tool from Anaconda breaks the next command. |
| `source .venv/Scripts/activate` | Runs the `activate` script in this terminal, which puts the project's Python first in `PATH`. On Linux the folder is `bin`, not `Scripts`. |
| `which python` | Shows which Python will run when you type `python`. |
| `deactivate` | Switches the environment off. |
| `echo ".venv/" > .gitignore` | Writes the line `.venv/` into a file called `.gitignore`. Git skips anything listed there. `>` replaces the whole file; `>>` adds to the end. |
| `git status --short` | Lists files that are new or changed. `??` means git sees the file but isn't tracking it yet. |
| `python -m pip install opencv-python` | `pip` is Python's package installer. This downloads OpenCV into `.venv` only. |
| `python webcam.py` | Runs the Python file `webcam.py`. |
| `git config user.name "..."` | Sets the name on your commits, for this project only. `user.email` does the same for the email. |
| `git add FILE` | Chooses which files go in the next snapshot. |
| `git commit -m "message"` | Saves the snapshot with a short message. |
| `git log --oneline` | Lists the snapshots, one per line. |
| `git remote add origin URL` | Saves the GitHub address under the name `origin`. |
| `git push -u origin main` | Uploads commits and sets the upstream. After that, `git push` is enough. |
| `git status -sb` | Short status, including the branch and its upstream. |

## Words to know

- **Frame:** one picture from a video.
- **Frame shape:** `(height, width, channels)`, so `(480, 640, 3)` is 480 rows, 640 columns and 3 colours.
- **BGR:** the colour order OpenCV uses: blue, green, red. Many other tools use RGB.
- **Bounding box:** a rectangle around an object, stored as two opposite corners.
- **Detector:** looks at one frame and draws boxes around the objects it knows.
- **Tracker:** links boxes between frames, so the same hand keeps the same label. Simple trackers need no training.
- **Training:** showing a model many example pictures with the right answers, so it learns to find the boxes itself.
- **Staging:** choosing what goes in the next snapshot with `git add`. `git commit` saves only what is staged.
- **Remote:** a saved link to a copy of the repo somewhere else, such as GitHub. Usually called `origin`.
- **Upstream:** the remote branch that your local branch is linked to, so `git push` knows where to send commits.
- **Virtual environment:** a private folder of Python packages for one project.

## Decisions

- **Virtual environment, not Docker or Anaconda's base:** it is simpler, and it keeps this project's packages separate.
- **Git Bash inside VS Code:** Zeel is used to Linux commands.
- **GitHub account:** `zeelatgit`. There is no GitHub repo for this project yet.
- **Training pictures (planned):** the [Ultralytics hand keypoints dataset](https://docs.ultralytics.com/datasets/pose/hand-keypoints), 26,768 pictures, about 369 MB. Not downloaded yet.

## The computer

- NVIDIA RTX 4060 Laptop graphics card with 8 GB of memory, used for training
- Built-in webcam, plus Camo
- Python 3.12.3 in `.venv`

## Log

### 24 December 2026

- Created the repo and chose hands as the object.
- Claude wrote `01_webcam.py` as an example and tested it with a simulated camera. It hasn't been tried on the real webcam yet, as far as we know.
- Agreed that Zeel will write the code from here on.
- Set up Git Bash in VS Code and created `.venv` with Python 3.12.
- Zeel switched the environment on, checked it with `which python`, and told git to ignore `.venv`.
- Zeel installed OpenCV 5.1.0.95 and NumPy 2.5.5 in `.venv`.
- Zeel wrote and ran `webcam.py`: one real webcam picture, shape `(480, 640, 3)`, and worked out what the numbers mean.
- Zeel turned `webcam.py` into live video with a loop and added `cv2.flip` to mirror it. Lesson: use a frame only after checking that `read()` worked.
- Zeel connected `origin` to GitHub. The first commit attempt saved nothing because no files were staged with `git add`.
- Next: stage, commit and push, then try a detector that is already trained.
