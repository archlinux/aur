# shellcheck shell=sh
# SPDX-License-Identifier: GPL-3.0-or-later
# What every package does around installing and removing. Pacman uses this file
# as its .install file; the .deb and .rpm scripts include it.
# Nothing here may start a service or trigger udev: that would move the camera.

# Not in a container or chroot, where there is nothing to reload or stop.
_clm_systemd_runs() {
  [ -d "${CLM_SYSTEMD_DIR:-/run/systemd/system}" ]
}

_clm_reload() {
  _clm_systemd_runs || return 0
  systemctl daemon-reload || :
  # Reloads each logged-in user's units.
  systemctl reload 'user@*.service' || :
  udevadm control --reload || :
}

post_install() {
  _clm_reload
  cat <<'MSG'
==> Plug in the camera, or replug it if it is already connected.
    It turns to its limits and back, then appears in apps as
    "Creative Live! Motion".
    If it does not appear:
      - v4l2loopback may have to be built for your kernel. That needs the
        kernel headers for the kernel you run.
      - Secure Boot may refuse v4l2loopback until its signing key is enrolled.
MSG
}

post_upgrade() {
  _clm_reload
  cat <<'MSG'
==> A camera in use keeps running the old version. To switch to the new one,
    replug the camera when you no longer need the picture.
MSG
}

pre_remove() {
  _clm_systemd_runs || return 0
  # The users' services first: they hold the virtual camera open, and the
  # system service cannot delete it until they let go.
  for _clm_uid in $(loginctl list-users --no-legend | awk '{ print $1 }'); do
    systemctl --user --machine="$_clm_uid@.host" stop 'creative-live-motion@*.service' || :
  done
  systemctl stop 'creative-live-motion@*.service' || :
}

post_remove() {
  _clm_reload
}
