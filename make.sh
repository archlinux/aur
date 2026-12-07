#!/bin/sh
namcap PKGBUILD
makepkg
makepkg --printsrcinfo > .SRCINFO
