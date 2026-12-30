# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=aug-bin
pkgver=0.16.1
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
b2sums=('9454ef7929002e60e5fad8ab39f7f9cadcd00e2dbc2fb765f4731997a4af7235e1f20c9861b400f3da8cc353fb7a968b20a63266e20214351e218aa6240b0bf9'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        'c5cad178c1f771570d6e6c97cfe827111c6945df7e8f250edbf86d85846314121cbb0e87eb16e3048155b2c4a5b79eb48fb719ebc9d747cb5962c58eff07570b'
        'fbd1ad28b211f1d47a037bb8c811ab64f865dfb4bbbfcad62ce57f12be9e194c8f90814981c545d54597d50189d7b19237cd3431f44be5bc1f2f6fe6081f0aca'
        'd643d18c57f681d14446f60fb6e8b4835394b14af47ad6741f4998f9e410d2d9d3ee9b910be39d46173ca4e42c5ea8070d5b25ae1f5eb87bd8938a967c1cdff5')

package() {
    install -Dm755 "aug-${pkgver}-x86_64"   "$pkgdir/usr/bin/aug"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "aug-${pkgver}.1"        "$pkgdir/usr/share/man/man1/aug.1"
    install -Dm644 "aug-${pkgver}.desktop"  "$pkgdir/usr/share/applications/aug.desktop"
    install -Dm644 "aug-${pkgver}.config"   "$pkgdir/etc/xdg/aug/config"
}
