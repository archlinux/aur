#!/usr/bin/python3 -I
"""Keep BEITONG (Betop) wireless receivers in XINPUT mode on Linux.

Observed with the BTP-KP40E receiver on Linux:

* While nobody reads the gamepad interface it re-enumerates about every 4 s.
  xpad only polls the interrupt IN endpoint while its input device is open.
* With the controller off the receiver shows up as a vendor HID device
  (20dd:5195, "BTP-KP40E DONGLE") and re-enumerates about every 2.7 s until
  something opens it; usbhid only polls a HID device while it is open.
* When the controller links to a receiver that is already enumerated, the
  receiver falls back from XINPUT to Switch (NS) and then to its Android
  identity (BFM) after about 1.5 s, unless it receives the Microsoft OS 1.0
  descriptor requests that the Windows XUSB driver sends.

This daemon sends those two requests as soon as a receiver shows up as XINPUT
(20bc:5195) and keeps the receiver's gamepad evdev node open, or, while the
controller is off (20dd:5195), its hidraw node. It never grabs or reads them.
NS and BFM identities are left alone. It exits once no receiver has been present
for a while; the udev rule starts it again on the next plug.
"""
import ctypes
import glob
import os
import select
import socket
import sys
import time

XINPUT_IDS = ("20bc", "5195")
DONGLE_IDS = ("20dd", "5195")
DEVICES = {XINPUT_IDS, DONGLE_IDS}
IDLE_EXIT = 30.0
HOLD_WAIT = 3.0
SYSFS_USB = "/sys/bus/usb/devices"
NETLINK_KOBJECT_UEVENT = 15

libc = ctypes.CDLL(None, use_errno=True)


class CtrlTransfer(ctypes.Structure):
    _fields_ = [("bRequestType", ctypes.c_uint8), ("bRequest", ctypes.c_uint8),
                ("wValue", ctypes.c_uint16), ("wIndex", ctypes.c_uint16),
                ("wLength", ctypes.c_uint16), ("timeout", ctypes.c_uint32),
                ("data", ctypes.c_void_p)]


USBDEVFS_CONTROL = (3 << 30) | (ctypes.sizeof(CtrlTransfer) << 16) | (ord("U") << 8) | 0


def log(msg):
    print(msg, flush=True)


def read_attr(path, name):
    try:
        with open(os.path.join(path, name)) as f:
            return f.read().strip()
    except OSError:
        return None


def control_in(fd, request_type, request, value, index, length):
    buf = ctypes.create_string_buffer(length)
    xfer = CtrlTransfer(request_type, request, value, index, length, 300,
                        ctypes.cast(buf, ctypes.c_void_p))
    n = libc.ioctl(fd, ctypes.c_ulong(USBDEVFS_CONTROL), ctypes.byref(xfer))
    if n < 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err))
    return buf.raw[:n]


def ms_os_handshake(busnum, devnum):
    """GET_DESCRIPTOR(string 0xEE), then the Extended Compat ID vendor request."""
    fd = os.open("/dev/bus/usb/%03d/%03d" % (busnum, devnum), os.O_RDWR)
    try:
        os_string = control_in(fd, 0x80, 0x06, 0x03EE, 0x0000, 0x12)
        vendor_code = os_string[16] if len(os_string) >= 17 else 0xEE
        compat_id = control_in(fd, 0xC0, vendor_code, 0x0000, 0x0004, 40)
        return b"XUSB10" in compat_id
    finally:
        os.close(fd)


def is_receiver(syspath):
    return (read_attr(syspath, "idVendor"), read_attr(syspath, "idProduct")) in DEVICES


def find_receivers():
    found = []
    for d in glob.glob(SYSFS_USB + "/[0-9]*-*"):
        if ":" not in os.path.basename(d) and is_receiver(d):
            found.append(os.path.realpath(d))
    return found


def gamepad_node(syspath):
    name = os.path.basename(syspath)
    for e in glob.glob(os.path.join(syspath, name + ":1.0", "input", "input*", "event*")):
        return "/dev/input/" + os.path.basename(e)
    return None


def hidraw_node(syspath):
    name = os.path.basename(syspath)
    for h in glob.glob(os.path.join(syspath, name + ":1.0", "*", "hidraw", "hidraw*")):
        return "/dev/" + os.path.basename(h)
    return None


def parse_uevent(data):
    parts = data.split(b"\0")
    action, _, _ = parts[0].partition(b"@")
    env = {"ACTION": action.decode(errors="replace")}
    for p in parts[1:]:
        key, sep, value = p.partition(b"=")
        if sep:
            env[key.decode(errors="replace")] = value.decode(errors="replace")
    return env


def product_ids(env):
    """PRODUCT=20bc/5195/100 -> ("20bc", "5195")."""
    try:
        vid, pid = env.get("PRODUCT", "").split("/")[:2]
        return "%04x" % int(vid, 16), "%04x" % int(pid, 16)
    except ValueError:
        return None


class Receiver:
    def __init__(self, syspath):
        self.syspath = syspath
        self.name = os.path.basename(syspath)
        self.fd = -1
        self.node = None
        self.find_node = None
        self.since = 0.0
        self.deadline = 0.0


class Keeper:
    def __init__(self):
        self.receivers = {}

    def attach(self, syspath):
        self.release(syspath, None)
        r = self.receivers[syspath] = Receiver(syspath)
        ids = (read_attr(syspath, "idVendor"), read_attr(syspath, "idProduct"))
        product = read_attr(syspath, "product") or ""
        if ids == DONGLE_IDS:
            r.find_node = hidraw_node
            r.deadline = time.monotonic() + HOLD_WAIT
            return
        if "XINPUT" not in product:
            return
        r.find_node = gamepad_node
        try:
            ok = ms_os_handshake(int(read_attr(syspath, "busnum")), int(read_attr(syspath, "devnum")))
            log("%s: %s, handshake sent%s" % (r.name, product, "" if ok else " (no XUSB10 in reply)"))
        except (OSError, TypeError, ValueError) as e:
            log("%s: %s, handshake failed: %s" % (r.name, product, e))
        r.deadline = time.monotonic() + HOLD_WAIT

    def try_hold(self, r):
        node = r.find_node(r.syspath)
        if not node:
            if time.monotonic() > r.deadline:
                log("%s: no device node appeared" % r.name)
                r.deadline = 0.0
            return
        try:
            r.fd = os.open(node, os.O_RDONLY | os.O_NONBLOCK | os.O_CLOEXEC)
            r.node, r.since = node, time.monotonic()
            log("%s: holding %s" % (r.name, node))
        except OSError as e:
            if time.monotonic() > r.deadline:
                log("%s: cannot open %s: %s" % (r.name, node, e))
                r.deadline = 0.0

    def release(self, syspath, why):
        r = self.receivers.pop(syspath, None)
        if r and r.fd >= 0:
            os.close(r.fd)
            if why:
                log("%s: released %s after %.0f s (%s)" % (r.name, r.node, time.monotonic() - r.since, why))

    def handle(self, env):
        if env.get("SUBSYSTEM") != "usb" or env.get("DEVTYPE") != "usb_device":
            return
        if product_ids(env) not in DEVICES or "DEVPATH" not in env:
            return
        syspath = "/sys" + env["DEVPATH"]
        if env["ACTION"] == "add":
            self.attach(syspath)
        elif env["ACTION"] == "remove":
            self.release(syspath, "receiver re-enumerated or unplugged")

    def rescan(self):
        present = set(find_receivers())
        for syspath in list(self.receivers):
            if syspath not in present:
                self.release(syspath, "receiver gone")
        for syspath in present - set(self.receivers):
            self.attach(syspath)


def main():
    sock = socket.socket(socket.AF_NETLINK, socket.SOCK_DGRAM | socket.SOCK_NONBLOCK | socket.SOCK_CLOEXEC,
                         NETLINK_KOBJECT_UEVENT)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 20)
    sock.bind((0, 1))
    keeper = Keeper()
    keeper.rescan()
    last_present = time.monotonic()
    next_rescan = time.monotonic() + 30.0
    while True:
        now = time.monotonic()
        pending = [r for r in keeper.receivers.values() if r.fd < 0 and r.deadline > 0]
        for r in pending:
            keeper.try_hold(r)
        ready, _, _ = select.select([sock], [], [], 0.01 if pending else 5.0)
        if ready:
            while True:
                try:
                    keeper.handle(parse_uevent(sock.recv(65536)))
                except BlockingIOError:
                    break
                except OSError as e:
                    log("uevent socket: %s, rescanning" % e)
                    keeper.rescan()
                    break
        now = time.monotonic()
        if now >= next_rescan:
            keeper.rescan()
            next_rescan = now + 30.0
        if keeper.receivers:
            last_present = now
        elif now - last_present > IDLE_EXIT:
            log("no receiver for %.0f s, exiting" % IDLE_EXIT)
            return 0


if __name__ == "__main__":
    sys.exit(main())
