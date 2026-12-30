#!/bin/bash
# ciz.sh cikti en boy ornek kamera
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 3 --python "$(dirname "$0")/sahne.py" -- "$(dirname "$0")" "$@" 2>&1 | /usr/bin/grep "Error\|KONTROL\|sigmadi\|BITTI\|Traceback"
