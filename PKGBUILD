# Maintainer: Ignacio Galmarino <igalmarino@gmail.com>
#
# Kept in Pila's repository (packaging/aur/pila-desktop); the AUR repository is
# a copy of this file and its .SRCINFO (makepkg --printsrcinfo > .SRCINFO).
#
# A metapackage: no files, only Pila (pila-git, or any package that provides
# pila) and the standard tools its default configuration runs. Installing
# pila-git alone gives the compositor alone; the defaults that aren't installed
# are skipped. The same tools are in packaging/nfpm-desktop.yaml, flake.nix and
# docs/INSTALL.md. Its version is pila-git's, set with it at each release
# (epoch 1 in all three: this one's versions were 1 to 3 before, which pacman
# takes as newer than 0.x). A change to the list between releases goes out
# with pkgrel.

pkgname=pila-desktop
epoch=1
pkgver=1.0.0beta.1.r2080.g3e9af00
pkgrel=2
pkgdesc='Pila with a desktop: its settings app, default wallpaper, bar, launcher, notifications, lock and keys'
arch=(any)
url='https://github.com/igalmarino/pila'
license=(GPL-3.0-or-later)
depends=(
    pila
    # Pila's settings app.
    pila-settings
    # The wallpaper (Pila's, drawn by swaybg), terminal, bar, launcher and
    # notifications.
    swaybg
    kitty
    waybar
    fuzzel
    mako
    # The symbols in the waybar configuration Pila writes.
    otf-font-awesome
    # Locking and the monitors off after a while.
    swayidle
    swaylock
    # The volume, brightness, media and screenshot keys.
    wireplumber
    brightnessctl
    playerctl
    grim
    slurp
    wl-clipboard
    # What apps expect of a session: X11, portals (screen sharing and the file
    # chooser), and xdg-open. Optional dependencies of pila-git, which pacman
    # doesn't install; the .deb and .rpm of pila recommend them, and apt and
    # dnf do.
    xorg-xwayland
    xdg-desktop-portal
    xdg-desktop-portal-gtk
    pipewire
    xdg-utils
)
