# SPDX-License-Identifier: 0BSD
# Maintainer: angrycore
# Contributor: Jan Alexander Steffens (heftig) <heftig@archlinux.org>
# Contributor: Ionut Biru <ibiru@archlinux.org>
# Contributor: Jakub Schmidtke <sjakub@gmail.com>

pkgname=firefox-system-wallet
_browser=firefox
_archsrc=https://gitlab.archlinux.org/archlinux/packaging/packages/firefox/-/raw/bda3b9490935e57dcb3db0b36d0c5f014115b3e8
pkgver=161.0.1
pkgrel=1
pkgdesc="Firefox with optional Primary Password unlock through the desktop Secret Service wallet"
provides=("firefox=$pkgver")
conflicts=(firefox)
url="https://www.firefox.com/"
arch=(x86_64)
license=(MPL-2.0)
depends=(
  alsa-lib
  at-spi2-core
  bash
  cairo
  dbus
  ffmpeg
  fontconfig
  freetype2
  gdk-pixbuf2
  glib2
  glibc
  gtk3
  hicolor-icon-theme
  libgcc
  libpulse
  libsecret
  libstdc++
  libx11
  libxcb
  libxcomposite
  libxdamage
  libxext
  libxfixes
  libxrandr
  libxss
  libxt
  mime-types
  nspr
  nss
  pango
  ttf-font
)
makedepends=(
  cbindgen
  clang
  diffutils
  imake
  jack
  lld
  llvm
  mesa
  nasm
  nodejs
  python
  rust
  unzip
  wasi-compiler-rt
  wasi-libc
  wasi-libc++
  wasi-libc++abi
  yasm
  zip
)
optdepends=(
  'kwallet: KDE Secret Service provider for wallet unlock'
  'gnome-keyring: alternative Secret Service provider for wallet unlock'
  'firefox-i18n: Localizations'
  'hunspell-dictionary: Spell checking'
  'libnotify: Notification integration'
  'networkmanager: Location detection via available WiFi networks'
  'onnxruntime: Local machine learning features such as smart tab groups'
  'speech-dispatcher: Text-to-Speech'
  'xdg-desktop-portal: Screensharing with Wayland'
)
options=(
  !emptydirs
  !lto
  !makeflags
  !debug
)
source=(
  https://archive.mozilla.org/pub/firefox/releases/$pkgver/source/firefox-$pkgver.source.tar.xz{,.asc}
  "$_archsrc/$_browser-symbolic.svg"
  "$_archsrc/$_browser.desktop"
  "$_archsrc/org.mozilla.$_browser.metainfo.xml"

  # Make different channels installable in parallel
  "$_archsrc/0001-Install-under-remoting-name.patch"

  # Fix SIGILL on CPUs without SSE4.1
  "$_archsrc/0002-Update-aho-corasick-to-1.1.5.patch"
  primary-password-desktop-wallet.patch
  LICENSE
)
validpgpkeys=(
  # Mozilla Software Releases <release@mozilla.com>
  # https://blog.mozilla.org/security/2026/08/10/updated-gpg-key-for-signing-firefox-and-thunderbird-releases/
  14F26682D0916CDD81E37B6D61B7B526D98F0353
)
sha256sums=('6b87d451c34a5d9887ba8943fd422b41178c0ec8e7fe5e06e96a9d7689947967'
            'SKIP'
            'cb00ea359d6daf37900102307be4f515f1b7ef9c98825c64cc55bb562449d0d8'
            '2a51d57d98fbda86f094bc991e1ad4dd6e8a9d32fd0836b1183bf70ec4b68915'
            '4e01a62e20026b67466943bad9dfba47874c5e1492375f8293aeb85ecedf2288'
            'a5e7f4f7636bddf797d607e561e4e1fa5427ed9810e2b226009d299d739b5081'
            'ee646bf43d6ff636e2420da42f177517acea0169eab2908ce3994d7a6589d71d'
        '09bd2a20179371da80346820cb2639c11109f0dd9a8f67092b6a4a7a7890e0ba'
        '7056c04df17a4e0f0bac9f787f347c9cd892cee6323d1c89528090afd0b934a3')
b2sums=('9fb340251cd2ababc2174c621aff16db113b9f247f072d895f6fe6aa3423c7d38fed222c6076f1cbb0b5962ba3318573194dd4c59ad8b20439d6eb948fdffff2'
        'SKIP'
        'f2a9cfb758692584dd8057ab30d0ed9d22f5356d0021e1c8111a061866ee66d6b2d891351e11064f904fe8c90032e78f9def61ed54ae4208c8be4de6b4226277'
        '63c62c85ee70e22b02e9ea34e69f04f50403b7634b99fb0e996a83c963916dc4224041a0b265e54f6c224bd1777ddfdeb255037e3e30fec288695f3050278b05'
        '607d592b164a88a11a1041002d67339a9a0001469cd979d24d0fda547cec472f602f6299c198f626f2c854df3ff05bd0b1fd84ae47ee52b97a7906575f5a5f36'
        '0328c5b03023ba3b8263aac601c92d817db98e89f81b3984e9fd90cfffcdf12611d2595acaa7232298971e6240135e8eabe0fe09da7562d1b7f5c7d3c222ff38'
        'ac895999865fcdfcfaabc0292aa40bf711c374e1883121659cc2a080738224ce8130807c7f084ea0e7e151b46a70d36a0824af434e4aa4304c0b050ba9c7572d'
        '298c93635837d07787e9dc6b6a533bea3652404e0a74545702b500bdd6a64ddb633e0920c1099290eb9d60b983f75b91966d225675bd1c5081914147280efc1e'
        'a29664104e1ee73ca0aee1d633e9095d92a57c92787f8d8740bdb7211ba3205782ed8677f539bdb8cae3dd75a3694be3132e185fa3fc4b3f401e1f88eb776101')

prepare() {
  mkdir -p mozbuild
  cd firefox-$pkgver

  local src
  for src in "${source[@]}"; do
    src="${src%%::*}"
    src="${src##*/}"
    src="${src%.zst}"
    [[ $src = *.patch ]] || continue
    echo "Applying patch $src..."
    patch --batch --forward --fuzz=0 -p1 < "../$src"
  done

  cat >.mozconfig <<END
ac_add_options --enable-application=browser
mk_add_options MOZ_OBJDIR=${srcdir@Q}/obj

ac_add_options --prefix=/usr
ac_add_options --enable-release
ac_add_options --enable-hardening
ac_add_options --enable-optimize
ac_add_options --enable-rust-simd
ac_add_options --enable-linker=lld
ac_add_options --disable-debug-symbols
ac_add_options --disable-install-strip
ac_add_options --disable-bootstrap
ac_add_options --with-wasi-sysroot=/usr/share/wasi-sysroot

# Branding
ac_add_options --enable-official-branding
ac_add_options --enable-update-channel=release
ac_add_options --with-distribution-id=org.archlinux.aur.firefox-system-wallet
ac_add_options --with-unsigned-addon-scopes=app,system
ac_add_options --allow-addon-sideload
export MOZILLA_OFFICIAL=1
export MOZ_APP_REMOTINGNAME=$_browser

# System libraries
ac_add_options --with-system-nspr
ac_add_options --with-system-nss

# Features
ac_add_options --enable-alsa
ac_add_options --enable-jack
ac_add_options --enable-crashreporter
ac_add_options --disable-updater
ac_add_options --disable-tests
END
}

build() {
  cd firefox-$pkgver

  export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=none
  export MOZBUILD_STATE_PATH="$srcdir/mozbuild"
  export MOZ_BUILD_DATE="$(date -u${SOURCE_DATE_EPOCH:+d @$SOURCE_DATE_EPOCH} +%Y%m%d%H%M%S)"
  export MOZ_NOSPAM=1

  # malloc_usable_size is used in various parts of the codebase
  CFLAGS="${CFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"
  CXXFLAGS="${CXXFLAGS/_FORTIFY_SOURCE=3/_FORTIFY_SOURCE=2}"

  # Breaks compilation since https://bugzilla.mozilla.org/show_bug.cgi?id=1896066
  CFLAGS="${CFLAGS/-fexceptions/}"
  CXXFLAGS="${CXXFLAGS/-fexceptions/}"

  ./mach build --priority normal
}

package() {
  cd firefox-$pkgver
  export MOZBUILD_STATE_PATH="$srcdir/mozbuild"
  export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=none
  DESTDIR="$pkgdir" ./mach install

  local appdir="$pkgdir/usr/lib/$_browser"
  touch "$appdir/is-packaged-app"

  install -Dvm644 /dev/stdin "$appdir/browser/defaults/preferences/vendor.js" <<END
// Use LANG environment variable to choose locale
pref("intl.locale.requested", "");

// Use system-provided dictionaries
pref("spellchecker.dictionary_path", "/usr/share/hunspell");

// Disable default browser checking.
pref("browser.shell.checkDefaultBrowser", false);

// Don't disable extensions in the application directory
pref("extensions.autoDisableScopes", 11);

// Enable GNOME Shell search provider
pref("browser.gnome-search-provider.enabled", true);
END

  install -Dvm644 /dev/stdin "$appdir/distribution/distribution.ini" <<END
[Global]
id=firefox-system-wallet
version=1.0
about=Local Firefox build with desktop wallet support

[Preferences]
app.distributor=firefox-system-wallet
app.distributor.channel=release
END

  # Link up system ONNX runtime
  ln -srv "$pkgdir/usr/lib/libonnxruntime.so" -t "$appdir"

  # Install desktop icons and metadata
  local i theme=official
  for i in 16 22 24 32 48 64 128 256; do
    install -Dvm644 browser/branding/$theme/default$i.png \
      "$pkgdir/usr/share/icons/hicolor/${i}x${i}/apps/$_browser.png"
  done
  install -Dvm644 browser/branding/$theme/content/about-logo.png \
    "$pkgdir/usr/share/icons/hicolor/192x192/apps/$_browser.png"
  install -Dvm644 browser/branding/$theme/content/about-logo@2x.png \
    "$pkgdir/usr/share/icons/hicolor/384x384/apps/$_browser.png"
  install -Dvm644 browser/branding/$theme/content/about-logo.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_browser.svg"

  install -Dvm644 ../$_browser-symbolic.svg -t "$pkgdir/usr/share/icons/hicolor/symbolic/apps"
  install -Dvm644 ../$_browser.desktop -t "$pkgdir/usr/share/applications"
  install -Dvm644 ../org.mozilla.$_browser.metainfo.xml -t "$pkgdir/usr/share/metainfo"

  # Install a wrapper to avoid confusion about binary path
  install -Dvm755 /dev/stdin "$pkgdir/usr/bin/$_browser" <<END
#!/bin/sh
exec /usr/lib/$_browser/firefox "\$@"
END

  # Replace duplicate binary with wrapper
  # https://bugzilla.mozilla.org/show_bug.cgi?id=658850
  ln -srfv "$pkgdir/usr/bin/$_browser" "$appdir/firefox-bin"

  # Use system certificates
  if [[ -e $appdir/libnss3.so ]]; then
    ln -sfv ../libnssckbi.so -t "$appdir"
  fi

  # Register GNOME search provider
  install -Dvm644 /dev/stdin "$pkgdir/usr/share/gnome-shell/search-providers/$_browser.search-provider.ini" <<END
[Shell Search Provider]
DesktopId=$_browser.desktop
BusName=org.mozilla.${_browser//-/_}.SearchProvider
ObjectPath=/org/mozilla/${_browser//-/_}/SearchProvider
Version=2
END
}

# vim:set sw=2 sts=-1 et:
