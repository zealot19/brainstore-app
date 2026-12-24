"""An agency installation serving the other computers of its branch over the local network.

The paired server listens on every interface. Requests must be addressed to this
machine's own name or to a private/link-local address, so the service cannot be
reached through a public name (DNS rebinding) even if a firewall is misconfigured."""
import ipaddress
import socket

from django.http import HttpResponseBadRequest
from django.http.request import split_domain_port


def local_names():
    names = {"localhost"}
    try:
        host = socket.gethostname().lower()
        names |= {host, host + ".local", host.split(".")[0]}
        names.add(socket.getfqdn().lower())
    except OSError:
        pass
    return {n for n in names if n}


def lan_addresses():
    """Private IPv4 addresses other computers can use to reach this server."""
    found = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            found.add(info[4][0])
    except OSError:
        pass
    try:
        probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            probe.connect(("10.255.255.255", 1))  # no packet is sent: selects the LAN interface
            found.add(probe.getsockname()[0])
        finally:
            probe.close()
    except OSError:
        pass
    return sorted(ip for ip in found if _private(ip) and not ipaddress.ip_address(ip).is_loopback)


def _private(value):
    try:
        address = ipaddress.ip_address(value.strip("[]"))
    except ValueError:
        return False
    return address.is_private or address.is_loopback or address.is_link_local


def allowed(host):
    domain, _port = split_domain_port(host)
    if not domain:
        return False
    return _private(domain) or domain.rstrip(".") in local_names()


class LanHostMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not allowed(request.get_host()):
            return HttpResponseBadRequest("Adresse non autorisée pour ce serveur d’agence.")
        return self.get_response(request)


def context(request):
    """On the server itself, show the addresses the branch's other computers open."""
    from django.conf import settings
    if not getattr(settings, "AGENCY_LAN", False) or not _private(request.META.get("REMOTE_ADDR", "")):
        return {}
    remote = ipaddress.ip_address(request.META.get("REMOTE_ADDR", "0.0.0.0").strip("[]"))
    if not remote.is_loopback:
        return {}
    port = getattr(settings, "AGENCY_INSTANCE", {}).get("port", 8790)
    return {"agency_lan_urls": [f"http://{ip}:{port}/" for ip in lan_addresses()]}
