# Shader Output

Houdini Python script which allows quickly connect shader nodes to output. Originally created by [Lewis Orton](https://github.com/LewisOrton/Houdini_Scripts/tree/master).
The original script's architecture was changed and Karma support was added.

## Installation
1. Download `shaderoutput.py` and put it into `houdinixx.x/scripts/python` folder.
2. In Houdini create a new shelftool.
3. Add the code below to the tool, then assign a hotkey to the tool (for example `Alt-S`).
```python
import shaderoutput
shaderoutput.connect()
```

## Usage
1. Select the node you want to connect to the output
2. Hit the hotkey you've assigned