#!/bin/sh

app=/opt/github-copilot-app-appimage
export PATH="$app/bin:$PATH"
exec "$app/github-copilot-app-appimage.AppImage" "$@"
