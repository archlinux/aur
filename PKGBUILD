# Maintainer: Juliano Paiva Junho <jjunho at gmail dot com>
# SPDX-License-Identifier: 0BSD
pkgname=chatgpt-desktop-autoupdate
pkgver=1.0
pkgrel=1
pkgdesc='OpenAI ChatGPT desktop app with automatic twice-daily updates from OpenAI'
arch=('x86_64')
url='https://github.com/jjunho/chatgpt-desktop-autoupdate'
license=('0BSD' 'LicenseRef-OpenAI')
depends=('python>=3.12' 'gnupg' 'systemd' 'coreutils' 'shadow' 'ca-certificates'
         'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gdk-pixbuf2' 'glib2'
         'glibc' 'gtk3' 'libcups' 'libdrm' 'libgcc' 'libglvnd' 'libnotify'
         'libpulse' 'libsecret' 'libstdc++' 'libusb' 'libx11' 'libxcb'
         'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxrandr' 'libxss' 'mesa' 'nspr' 'nss' 'openssl' 'pango'
         'systemd-libs' 'sh' 'tpm2-tss' 'vulkan-driver' 'xdg-utils')
optdepends=('pipewire: WebRTC desktop sharing under Wayland'
            'org.freedesktop.secrets: secure credential storage'
            'git: repository workflows'
            'openssh: remote SSH workspaces'
            'xdg-desktop-portal: file dialogs and screen sharing under Wayland')
provides=('chatgpt' 'chatgpt-desktop')
conflicts=('chatgpt' 'chatgpt-desktop' 'openai-chatgpt' 'chatgpt-desktop-bin')
options=('!strip' '!debug')
install="$pkgname.install"
source=('chatgpt-desktop-update'
        'chatgpt-desktop'
        'chatgpt-desktop-update.service'
        'chatgpt-desktop-update.timer'
        'chatgpt-desktop-update.sysusers'
        'chatgpt-desktop-update.tmpfiles'
        'chatgpt-desktop-repo-key.gpg'
        "$pkgname.install"
        'README.md'
        'LICENSE'
        'test_chatgpt_desktop_update.py'
        'test_chatgpt_desktop_launch.py')
sha256sums=('a26eadfb292744c24b06aebf9b02ce3bd0c0e3ff4464ae0f7063f66db08f6281'
            'c0e58670ea781ecb071f3ca08fd4eb0ef19c33bbf6b598e8d1e2fc1c442451ef'
            '1673c9d3c1e0d6a04faf6c8a1db8fe305b0a21a7076d600e653fc44ff2cb98b6'
            'ea6fa8ea06b55444c3810d855b9082dbcc4716a2314ca2618dbe5c4d9d2a792e'
            '0426651e1ff93cc347b5d63cca6f6de7ea51cf5b20e30c49ff182485bb73bbd8'
            '91742c1228cbe690f10fb522d46f7330b8bdc5a688919c1ec826e8dd276e6310'
            '23e2cfbdef6afe95505f9e95a2cb63585da7ffe9b06a51ec08a32407c847d596'
            '7b6cb5e60a765f618d666eec41b50b1d649da480d3c40d1fccc90a08dea27994'
            'eeb7f3728eb4617a9e0e7e424073d5c0c137b7264e6ae410b2fa52ac0bee2fbd'
            '6668196519d52d349278e9b272ec3751aeb50d29a688a0eec45b3caae11b7159'
            '6093214f9781b266f52433bd99655223a8a4b902f908495b23fa4f205c9a10b4'
            'ec5601d7ffde34d8ffc5dc4822c7e3e92e43ea0139b72ac4d38ce4031bd9b6cd')

prepare() {
  # Fetch the current release and its signed metadata on every build, not a
  # cached "latest" archive.
  python -B - <<'PY'
from pathlib import Path
import runpy

root = Path('editor').resolve()
root.mkdir(exist_ok=True)
runpy.run_path('chatgpt-desktop-update')['update'](
    root, Path('chatgpt-desktop-repo-key.gpg').resolve())
PY
}

check() {
  python -B -m unittest discover -p 'test_*.py'
}

package() {
  local release
  release=$(readlink editor/current)
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -a "editor/$release" "$pkgdir/usr/lib/$pkgname/$release"
  ln -s "$release" "$pkgdir/usr/lib/$pkgname/bundled"
  install -Dm755 chatgpt-desktop-update "$pkgdir/usr/lib/$pkgname/chatgpt-desktop-update"
  install -Dm755 chatgpt-desktop "$pkgdir/usr/bin/chatgpt"
  install -Dm644 chatgpt-desktop-repo-key.gpg \
    "$pkgdir/usr/share/keyrings/$pkgname.gpg"
  install -Dm644 editor/current/usr/share/applications/chatgpt.desktop \
    "$pkgdir/usr/share/applications/chatgpt.desktop"
  install -Dm644 editor/current/usr/share/pixmaps/chatgpt.png \
    "$pkgdir/usr/share/pixmaps/chatgpt.png"
  install -Dm644 editor/current/usr/share/metainfo/com.openai.chatgpt.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.openai.chatgpt.metainfo.xml"
  install -Dm644 editor/current/usr/share/swcatalog/xml/com.openai.chatgpt.xml \
    "$pkgdir/usr/share/swcatalog/xml/com.openai.chatgpt.xml"
  install -Dm644 editor/current/usr/share/doc/chatgpt/copyright \
    "$pkgdir/usr/share/licenses/$pkgname/copyright"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 chatgpt-desktop-update.service \
    "$pkgdir/usr/lib/systemd/system/chatgpt-desktop-update.service"
  install -Dm644 chatgpt-desktop-update.timer \
    "$pkgdir/usr/lib/systemd/system/chatgpt-desktop-update.timer"
  install -Dm644 chatgpt-desktop-update.sysusers \
    "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
  install -Dm644 chatgpt-desktop-update.tmpfiles \
    "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
