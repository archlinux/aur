# usbpoll

Raise the polling rate of low/full-speed USB devices (old mice, trackballs,
keyboards) on xHCI controllers.

`usbhid.mousepoll` does nothing on xHCI: the controller polls at the interval
from the endpoint descriptor's `bInterval`, read when the device is
configured. `usbpoll` rewrites `bInterval` for the devices you list and
reconfigures them, so the controller picks up the new interval. Devices
plugged in later are patched automatically.

Whether the device can deliver reports that fast depends on its firmware;
measure before and after (e.g. with `evhz`).

## Configuration

`/etc/modprobe.d/usbpoll.conf`:

    options usbpoll devices=047d:1022,046d:c077:2 interval=1

- `devices`: comma-separated `vid:pid[:interval_ms]` (hex ids, from `lsusb`)
- `interval`: default interval in ms (1-255) for entries without one

The module is loaded at boot. Apply changes with:

    sudo modprobe -r usbpoll && sudo modprobe usbpoll

Unloading restores the original intervals. Matching devices briefly
disconnect when patched or restored.

## Limits

- Only low- and full-speed devices; high-speed devices are skipped.
- Only interrupt endpoints whose interval is above the target are changed.
- Out-of-tree module: taints the kernel.
