# Shared lab preparation

The team used a single GNS3 server VM hosted in Hyper-V on a teammate's Windows computer. Two GNS3 GUI clients (Linux and Windows) opened the same server-hosted project. Tailscale provided private connectivity without public router port forwarding. Personal notes report matching GNS3 2.2.61 versions and KVM support.

## Troubleshooting reported in the notes

- Devices initially belonged to different tailnets; correcting membership restored peer connectivity.
- A relayed Tailscale path worked but sometimes introduced latency. Direct-path optimization was deferred.
- The remote GNS3 API initially accepted anonymous requests. After server authentication was enabled and the service restarted, unauthenticated requests returned HTTP 401, and authenticated access was reported working.
- Separate GNS3 client profiles preserved existing local projects.
- The WebAPP Ubuntu Server installation initially failed to unmount the installer media during reboot. Detaching the ISO and setting disk boot priority resolved it; the notes record Ubuntu 24.04.3 LTS booting in KVM.
- Earlier EtherSwitch cabling used native routed ports rather than switching-module ports; the notes record moving those links to the correct switching interfaces. Subsequent execution guides use IOSvL2 for the core workstream.

Private tailnet addresses, server login details and authentication values are omitted. The original notes acknowledge shared credentials/identity; this is a lab arrangement, not a recommended production collaboration model.
