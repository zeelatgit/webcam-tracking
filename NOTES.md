# Webcam hand tracking: project notes

Claude keeps this file up to date. Zeel can edit it too.

**Goal:** learn how to build and train a model that finds a human hand in webcam video (a detector), then follow it from frame to frame (a tracker).

**How we work:** Zeel creates and codes. Claude explains, guides and checks. Claude gives a few steps at a time and checks each one is done before moving on.

## Where we are

Last updated: 30 December 2026

- [x] Create an empty git repo
- [x] Choose what to detect: a human hand
- [x] Open the project in VS Code with a Git Bash terminal
- [x] Create the virtual environment (`.venv`)
- [x] Switch it on and check it with `which python`
- [x] Tell git to ignore `.venv`
- [x] Set the git name and email, then make the first commit
- [x] Install OpenCV
- [x] Zeel writes a webcam script
- [x] Connect the repo to GitHub and push
- [x] Install PyTorch and check that it sees the graphics card
- [x] Install Ultralytics
- [x] Try a detector that someone else already trained
- [x] Experiment with the confidence limit
- [x] Download the hand pictures
- [x] Learn how the pictures are labelled
- [ ] Make box-only labels for training **(next)**
- [ ] Train a hand detector
- [ ] Add tracking

## Every time you open a new terminal

VS Code switches `.venv` on by itself. Check it before installing anything:

```bash
which python
```

It should end in `.venv/Scripts/python`. Seeing `(.venv)` in the prompt is not enough, because Anaconda can still take over. If it mentions `anaconda3`:

```bash
deactivate
export PATH="/usr/bin:$PATH"
source .venv/Scripts/activate
```

One-time fix, done on 25 December 2026: `export PATH="/usr/bin:$PATH"` at the end of `~/.bash_profile`, the file Git Bash reads when a terminal opens.

## Commands explained

| Command | What it does |
|---|---|
| `python.exe -m venv .venv` | Runs Python's environment maker (`-m venv`) and puts the result in a folder called `.venv`. Needed once. |
| `export PATH="/usr/bin:$PATH"` | `PATH` is the list of folders bash searches for programs, in order. This puts Git Bash's own tools first. Without it, a tool from Anaconda breaks the next command. |
| `source .venv/Scripts/activate` | Runs the `activate` script in this terminal, which puts the project's Python first in `PATH`. On Linux the folder is `bin`, not `Scripts`. |
| `echo 'text' >> file` | Adds a line to the end of a file. A single `>` would erase the file first. |
| `which python` | Shows which Python will run when you type `python`. |
| `deactivate` | Switches the environment off. |
| `echo ".venv/" > .gitignore` | Writes the line `.venv/` into a file called `.gitignore`. Git skips anything listed there. `>` replaces the whole file; `>>` adds to the end. |
| `git status --short` | Lists files that are new or changed. `??` means git sees the file but isn't tracking it yet. |
| `python -m pip install opencv-python` | `pip` is Python's package installer. This downloads OpenCV into `.venv` only. |
| `python webcam.py` | Runs the Python file `webcam.py`. |
| `python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu132` | Installs PyTorch from its own site, in the version built for CUDA 13.2. |
| `python -c "code"` | Runs a bit of Python without needing a file. |
| `python -m pip install ultralytics` | Installs Ultralytics, which has ready-trained detectors and training tools. |
| `mkdir -p FOLDER` | Makes a folder, plus any missing parent folders. |
| `curl -L -O URL` | Downloads a file. `-L` follows redirects, `-O` keeps its original name. |
| `unzip -q FILE -d FOLDER` | Unpacks a zip into a folder. `-q` means quiet. |
| `ls FOLDER \| wc -l` | Counts what is in a folder: `\|` passes the list to `wc -l`, which counts lines. |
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
- **Flip code:** the number in `cv2.flip(frame, 1)`. `1` swaps left and right, `0` swaps top and bottom, `-1` does both. It returns a new picture, so keep it with `frame =`.
- **Bounding box:** a rectangle around an object, stored as two opposite corners.
- **Detector:** looks at one frame and draws boxes around the objects it knows.
- **Tracker:** links boxes between frames, so the same hand keeps the same label. Simple trackers need no training.
- **Class:** a kind of object the model knows, such as "person" or "cup". A detector can only answer with classes it was trained on.
- **Training:** showing a model many example pictures with the right answers, so it learns to find the boxes itself.
- **Staging:** choosing what goes in the next snapshot with `git add`. `git commit` saves only what is staged.
- **Remote:** a saved link to a copy of the repo somewhere else, such as GitHub. Usually called `origin`.
- **Upstream:** the remote branch that your local branch is linked to, so `git push` knows where to send commits.
- **PyTorch:** the library that runs and trains models.
- **YOLO:** a family of fast detectors, short for "You Only Look Once". `yolo26n.pt` is a small one, already trained on 80 everyday objects. Hands are not one of them.
- **`.pt` file:** a saved model, holding what it learned in training.
- **`results[0]`:** everything the model found in the first picture. `results` has one entry per picture; the objects are in `results[0].boxes`.
- **Confidence:** a number from 0 to 1 for how sure the detector is about a box. It is good for comparing boxes, but it is not a true probability.
- **Sigmoid:** the function that squeezes a raw score of any size into the range 0 to 1.
- **False positive:** a box around something that is not there, or with the wrong name.
- **False negative:** a real object the detector misses.
- **`conf`:** the lowest confidence to accept, as in `model(frame, conf=0.5)`. The default is 0.25. Higher means fewer false positives but more misses.
- **CUDA:** what lets programs do calculations on an NVIDIA graphics card. Training is much faster with it.
- **Virtual environment:** a private folder of Python packages for one project.

## Decisions

- **Virtual environment, not Docker or Anaconda's base:** it is simpler, and it keeps this project's packages separate.
- **A fresh PyTorch in `.venv`:** the conda environment `torch_cuda128` already has PyTorch 2.7.1, but a separate copy keeps older projects safe.
- **Git Bash inside VS Code:** Zeel is used to Linux commands.
- **GitHub account:** `zeelatgit`. The repo is [zeelatgit/webcam-tracking](https://github.com/zeelatgit/webcam-tracking), and `main` is linked to it.
- **Training pictures:** the [Ultralytics hand keypoints dataset](https://docs.ultralytics.com/datasets/pose/hand-keypoints), 26,768 pictures, about 369 MB. They are in `Perception/datasets/hand-keypoints`, next to this repo and not inside it, so git never sees them.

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
- Zeel made the first commit. The first push failed because the GitHub sign-in saved on the laptop was no longer valid.
- The second push got past the sign-in but GitHub could not find the repo. `git push` does not create a repo on GitHub, so it has to be made on the website first.
- Zeel created the GitHub repo and pushed the first commit (`46f4b97`). `main` now has an upstream.
- Zeel moved the `cv2.flip` line to after the `if not worked` check.
- Next: try a detector that is already trained on the webcam. This needs new software, so agree on the download first.


### 25 December 2026

- Went over how `cv2.flip` works and why flipping is useful in training.
- Zeel worked out where a pixel lands after a mirror flip: `new column = (width - 1) - old column`, because columns are numbered from 0. Boxes must be flipped the same way as the picture.
- Found that VS Code's automatic activation still left Anaconda's Python in charge. Zeel fixed it with one line in `~/.bash_profile`.
- Zeel installed PyTorch 2.16.0 (`+cu132`) in `.venv`, and it can use the graphics card. Lesson: options need their dashes, as in `--index-url`.
- Zeel installed Ultralytics 8.4.257.
- Zeel added a ready-trained YOLO detector (`yolov8n.pt`) to `webcam.py`. It found a person, bottle, phone and cup, with some false positives.
- Zeel compared `conf` values: 0.5 worked best, and 0.88 showed nothing. The model always called a hand "person", and Zeel worked out that it has no "hand" class. That is why we need to train our own.
- Claude committed and pushed this milestone at Zeel's request. `.gitignore` now skips `.pt` model files too.

### 30 December 2026

- Zeel downloaded and unpacked the hand pictures: 18,776 for training and 7,992 for checking (`val`).
- Each label line has 68 numbers: 1 class, 4 for the box, then 21 hand points with 3 numbers each.
- The 4 box numbers are the centre (x, y), width and height, as fractions of the picture size. To get an edge, move half the width or height from the centre.
- Zeel wrote `show_label.py`, which draws a label's box on its picture. It fits the hand.
- Every training label has exactly one hand. Ultralytics would misread the 63 extra numbers when training a box-only detector, so the next step is to make labels with only the first 5 numbers.

## Saving your work

```bash
git add NOTES.md webcam.py show_label.py
git commit -m "Say what changed"
git push
```
