# Social preview images

One image (1280×640) per repository. GitHub shows it when a link to the repository is shared, for example in forums, chats and social media.

## Upload

The image cannot be set by the API. In each repository: **Settings › General › Social preview › Edit › Upload an image**, then choose the PNG with the repository's name.

## Change

The SVGs are written by `make_previews.py` (texts per repository at the top) and use the pictures in `../profile/images/`. To render them as PNG with Edge:

```powershell
python make_previews.py .
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --hide-scrollbars --window-size=1280,640 --screenshot="$PWD\ambiback-ui.png" "file:///$PWD/ambiback-ui.svg"
```
