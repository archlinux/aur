#!/bin/bash
set -e -u -o pipefail

VERSION=$1
PKGREL=${2:-1}
# pkgver may not contain '-' (pre-releases like 1.0.0-rc.1 become 1.0.0_rc.1).
PKGVER=${VERSION//-/_}
SOURCE="https://github.com/bomgar/querymoon/releases/download/v$VERSION/querymoon_${VERSION}_amd64.deb"
NAME="querymoon"
SHA256=$(curl -L --silent --fail $SOURCE  | sha256sum | awk '{print $1}')

rm -f $NAME*

sed -e "s#__VERSION__#$VERSION#g" \
    -e "s#__PKGVER__#$PKGVER#g" \
    -e "s#__SHA256__#$SHA256#g" \
    -e "s#__PKGREL__#$PKGREL#g" \
    PKGBUILD.tmpl > PKGBUILD

makepkg --printsrcinfo > .SRCINFO
makepkg
