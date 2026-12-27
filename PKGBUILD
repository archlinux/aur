# Copyright (c) 2026 Scott Shumate
# SPDX-License-Identifier: GPL-3.0-or-later

# Maintainer: Scott Shumate

# wiimplay built from the release's source. Published to the AUR as
# `wiimplay`.

pkgname=wiimplay
pkgver=0.3
pkgrel=1
pkgdesc='UPnP control point for WiiM music streamers, with a GTK3 UI, tray icon and MPRIS'
arch=('x86_64' 'aarch64')
url='https://github.com/shumatech/wiimplay'
license=('GPL-3.0-or-later')
depends=('cairo' 'fontconfig' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'pango')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'com.shumatech.wiimplay.desktop')
sha256sums=('3e09bc5e7f2c7ae33f06e7dd831d96f5056d44ffa65986f7b494651db32ea738'
            '639fb91b29db10eaa1de60f5fcc4e2d261e1822e55e774421741a6eeb50a063e')

prepare() {
    cd "$pkgname-$pkgver"
    export GOPATH="$srcdir/gopath" GOMODCACHE="$srcdir/gopath/pkg/mod"
    go mod download -modcacherw
}

build() {
    cd "$pkgname-$pkgver"
    export GOPATH="$srcdir/gopath" GOMODCACHE="$srcdir/gopath/pkg/mod"
    export CGO_CPPFLAGS="$CPPFLAGS"
    export CGO_CFLAGS="$CFLAGS"
    export CGO_CXXFLAGS="$CXXFLAGS"
    export CGO_LDFLAGS="$LDFLAGS"
    export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
    # The upstream Makefile also strips and UPX-compresses the binary; makepkg
    # strips it here, and UPX is left out. The build stamp comes from
    # SOURCE_DATE_EPOCH so that the build is reproducible.
    local build_time
    build_time=$(date -u -d "@$SOURCE_DATE_EPOCH" +%FT%T)
    go build -tags=gtk_3_10 -o wiimplay \
        -ldflags "-linkmode=external -X main.Version=v$pkgver -X main.Build=$build_time" .
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 wiimplay -t "$pkgdir/usr/bin"
    install -Dm644 "$srcdir/com.shumatech.wiimplay.desktop" -t "$pkgdir/usr/share/applications"
    install -Dm644 ui/res/wiim_icon.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/wiimplay.png"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
