from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from .models import ProtectedLink, Device
import hashlib


def generate_link(request):
    if request.method == "POST":
        original_url = request.POST.get("original_url")
        device_limit = request.POST.get("device_limit")

        if not original_url or not device_limit:
            return render(request, "index.html", {
                "error": "All fields are required."
            })

        link = ProtectedLink.objects.create(
            original_url=original_url,
            device_limit=int(device_limit)
        )

        protected_url = request.build_absolute_uri(
            f"/go/{link.token}/"
        )

        return render(request, "index.html", {
            "protected_url": protected_url
        })

    return render(request, "index.html")


def get_fingerprint(request):
    ip = request.META.get("HTTP_X_FORWARDED_FOR")
    if ip:
        ip = ip.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR", "")

    ua = request.META.get("HTTP_USER_AGENT", "")
    raw = ip + ua
    return hashlib.sha256(raw.encode()).hexdigest()


def protected_view(request, token):
    link = get_object_or_404(ProtectedLink, token=token)
    fingerprint = get_fingerprint(request)

    if Device.objects.filter(link=link, fingerprint=fingerprint).exists():
        return redirect(link.original_url)

    current_count = Device.objects.filter(link=link).count()

    if current_count >= link.device_limit:
        return HttpResponseForbidden("DEVICE LIMIT REACHED")

    Device.objects.create(link=link, fingerprint=fingerprint)

    return redirect(link.original_url)
