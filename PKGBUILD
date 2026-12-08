# Maintainer: Groctel <git@taxorubio.com>
# Contributor: Maximilian Stein <theoddbird@posteo.org>
# Contributor: josephgbr <rafael.f.f1@gmail.com>

_name="libsoup3"

pkgbase="lib32-$_name"
pkgname="lib32-$_name"
pkgver=3.8.1
pkgrel=1
pkgdesc="HTTP client/server library for GNOME (32-bit)"
url="https://libsoup.gnome.org/"
arch=(x86_64)
license=(LGPL-2.0-or-later)
depends=(
    "lib32-brotli"
    "lib32-glib-networking"
    "lib32-glib2"
    "lib32-glibc"
    "lib32-krb5"
    "lib32-libnghttp2"
    "lib32-libpsl"
    "lib32-sqlite"
    "lib32-zlib"
    "$_name"
)
makedepends=(
    "git"
    "glib2-devel"
    "meson"
    "python-quart"
    "samba"
)
checkdepends=(
    "apache"
    "php-apache"
)
source=("git+https://gitlab.gnome.org/GNOME/libsoup.git#tag=$pkgver")
b2sums=('f08a41fbf00fd087a653111e66c8bed8a64612994f568dc72453b7e03c6f02769071602b3ed26181a277c076964a648ac1738cf0b20556a57e86e4ec1a36d11d')

build() {
    local meson_options=(
        --cross-file lib32
        -D autobahn=disabled
        -D docs=disabled
        -D introspection=disabled
        -D sysprof=disabled
        -D vapi=disabled
    )

    arch-meson libsoup build "${meson_options[@]}"
    meson compile -C build
}

check() {
    # Some tests fail in 32bit architectures. See https://gitlab.gnome.org/GNOME/libsoup/-/work_items/556
    test_list="$(meson test --list -C build \
        | grep -v "libsoup:auth-test" \
        | grep -v "libsoup:connection-test" \
        | grep -v "libsoup:logger-test" \
        | grep -v "libsoup:multithread-test" \
        | grep -v "libsoup:proxy-test" \
        | grep -v "libsoup:range-test"
    )"

    # Python's output buffering messes with the tests reading stdout lines from
    # http2-server.py through a pipe
    PYTHONUNBUFFERED=1 meson test -C build --print-errorlogs $test_list
}

package() {
    depends+=(
        libbrotlidec.so
        libgssapi_krb5.so
        libg{lib,object,io}-2.0.so
        libpsl.so
    )
    optdepends=('samba: Windows Domain SSO')
    provides+=(libsoup-3.0.so)

    meson install -C build --destdir "$pkgdir"
    rm -r "$pkgdir"/usr/{include,share}
}
