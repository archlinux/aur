# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=aug-bin
pkgver=0.16.0
pkgrel=1
pkgdesc="PDF and image editor: edit PDF text in its original font, move and remove elements, add text, shapes and notes, rearrange pages; annotate, crop and rotate images"
arch=(x86_64)
url="https://gitlab.com/bullbytes/aug"
license=(AGPL-3.0-or-later)
depends=(
    # Linked: Aug doesn't start without these.
    dbus         # libdbus-1: the desktop portal (light/dark preference, file dialogs)
    dav1d        # libdav1d: decodes AVIF images
    libgcc       # libgcc_s: stack unwinding, so that Aug can catch panics (e.g. when rendering a broken page)
    glibc        # libc, libm
    # Loaded at run time, for the window.
    wayland      # libwayland-client, libwayland-egl: the window in Wayland sessions
    libxkbcommon # Keyboard layouts
    libglvnd     # libEGL, libGL: drawing the user interface with OpenGL
    # Run as a program.
    curl         # Downloads fonts that a PDF lacks characters of
)
# Loaded at run time when an image needs them: libheif, libjxl, libwebp, libraw.
optdepends=(
    'xdg-desktop-portal-gtk: Open/Save dialogs (or another portal backend with a file chooser, e.g. -kde, -gnome)'
    'libx11: run in X11 sessions'
    'libxcursor: run in X11 sessions'
    'libxi: run in X11 sessions'
    'libxrandr: run in X11 sessions'
    'libheif: open HEIC/HEIF images; save AVIF and HEIC'
    'libjxl: open JPEG XL images'
    'libwebp: save WebP images'
    'libraw: decode camera raw files (else their embedded preview shows)'
)
provides=(aug)
conflicts=(aug)
# The binary is already stripped by CI (see the project's .gitlab-ci.yml),
# so there's nothing left for makepkg to strip and no debug info to split
# into a -debug package.
options=('!strip' '!debug')
# The default settings and key bindings (aug --default-config): pacman keeps a
# locally edited copy on upgrades.
backup=('etc/xdg/aug/config')
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
source=(
    "aug-${pkgver}-x86_64::https://gitlab.com/api/v4/projects/bullbytes%2Faug/packages/generic/aug/${pkgver}/aug-x86_64"
    "LICENSE-${pkgver}::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/LICENSE"
    "aug-${pkgver}.1::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/man/aug.1"
    "aug-${pkgver}.desktop::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/data/aug.desktop"
    "aug-${pkgver}.config::https://gitlab.com/bullbytes/aug/-/raw/v${pkgver}/data/config"
)
b2sums=('08aac6696483f2623404cde9cd342f8fcbd0e5bbc9da210dde8550d7f5da019fb5de3d6f4a4a30df88e23799c12dbd2ec40f3fdb242f58ac4108c6295712aa34'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        'ac22c4bb10ce784c60033ba530edc8af29cc25ce1b489bcd401cbd1db96037b258b3cf9072dcee23dc3141d9f4b1c16c0d350effc30f98dbfe5a63c929123a03'
        'fbd1ad28b211f1d47a037bb8c811ab64f865dfb4bbbfcad62ce57f12be9e194c8f90814981c545d54597d50189d7b19237cd3431f44be5bc1f2f6fe6081f0aca'
        '2947a6c5bced69630f458c27e7fbb0b7986679c47726c52de994e64cae7bc556cd662b721a3bda91ca4309d2429f368c7bc1f0227f54ad7fd730abcbc86d2dfc')

package() {
    install -Dm755 "aug-${pkgver}-x86_64"   "$pkgdir/usr/bin/aug"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "aug-${pkgver}.1"        "$pkgdir/usr/share/man/man1/aug.1"
    install -Dm644 "aug-${pkgver}.desktop"  "$pkgdir/usr/share/applications/aug.desktop"
    install -Dm644 "aug-${pkgver}.config"   "$pkgdir/etc/xdg/aug/config"
}
