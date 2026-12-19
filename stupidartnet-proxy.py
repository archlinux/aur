#!/usr/bin/python
"""Art-Net hold-last-look proxy: receive DMX on UDP 6454, re-send it at a steady rate to a node.

Configured via STUPIDARTNET_* environment variables (see stupidartnet-proxy.env).
"""
import itertools
import os
import signal
import sys
import threading

from stupidArtnet import StupidArtnet, StupidArtnetServer

P = "STUPIDARTNET_"


def env(name, default=None, cast=str):
    v = os.environ.get(P + name, "").strip()
    if not v:
        if default is None:
            sys.exit(f"error: {P}{name} is required (set it in ~/.config/stupidartnet-proxy/stupidartnet-proxy.env)")
        return default
    if cast is bool:
        return v.lower() in ("1", "true", "yes", "on")
    try:
        return cast(v)
    except ValueError:
        sys.exit(f"error: {P}{name}={v!r} is not a valid {cast.__name__}")


def spec(name, hi):
    """Parse '3', '0-3', '0,2,5' or '0-2,5' into a sorted list of ints in 0..hi."""
    raw = os.environ.get(P + name, "").strip() or "0"
    out = set()
    try:
        for part in raw.split(","):
            a, _, b = part.strip().partition("-")
            out.update(range(int(a), int(b or a) + 1))
    except ValueError:
        sys.exit(f"error: {P}{name}={raw!r} must be a number, range (0-3) or list (0,2,5)")
    if not out or min(out) < 0 or max(out) > hi:
        sys.exit(f"error: {P}{name}={raw!r} out of range 0-{hi}")
    return sorted(out)


def forward(sender):
    def on_dmx(data):  # one-arg callbacks get just the buffer
        # pad/truncate so a differently sized source frame is never silently dropped by set()
        sender.set(bytearray(data[:sender.packet_size]).ljust(sender.packet_size, b"\0"))
    return on_dmx


def main():
    # required
    target_ip = env("TARGET_IP")
    # optional, strong defaults
    nets, subs, unis = spec("NET", 127), spec("SUBNET", 15), spec("UNIVERSE", 15)
    packet_size = env("PACKET_SIZE", 512, int)
    fps = env("FPS", 40, int)
    even = env("EVEN_PACKET_SIZE", True, bool)
    broadcast = env("BROADCAST", False, bool)
    artsync = env("ARTSYNC", False, bool)
    port = env("PORT", 6454, int)
    listen_port = env("LISTEN_PORT", 6454, int)
    src_ip = os.environ.get(P + "SOURCE_IP", "").strip()
    src_port = env("SOURCE_PORT", 0, int)

    server = StupidArtnetServer(listen_port)
    senders = []
    for net, sub, uni in itertools.product(nets, subs, unis):
        sender = StupidArtnet(target_ip, 0, packet_size, fps, even, broadcast,
                              (src_ip, src_port) if src_ip else None, artsync, port)
        sender.set_simplified(False)  # use real net/subnet/universe addressing
        sender.set_net(net)
        sender.set_subnet(sub)
        sender.set_universe(uni)
        senders.append(sender)

        server.register_listener(universe=uni, sub=sub, net=net, is_simplified=False,
                                 callback_function=forward(sender))

    stop = threading.Event()
    for s in (signal.SIGTERM, signal.SIGINT):
        signal.signal(s, lambda *_: stop.set())

    print(f"stupidartnet-proxy: :{listen_port} -> {target_ip}:{port}, {len(senders)} universe(s) "
          f"net {nets} sub {subs} uni {unis} ({senders[0].packet_size}ch @ {fps}Hz)", flush=True)
    # Own loop instead of sender.start(), which spawns a new thread per frame.
    # Event.wait gives a steady period and returns immediately on shutdown.
    period = 1.0 / fps
    while not stop.wait(period):
        for sender in senders:
            sender.show()  # ponytail: wait-then-send drifts by send time; fine at 40Hz
    server.close()
    for sender in senders:
        sender.close()


if __name__ == "__main__":
    main()
