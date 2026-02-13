import hashlib

def get_fingerprint(request):
    # Get real IP behind proxy (Render)
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR", "")

    ua = request.META.get("HTTP_USER_AGENT", "")
    lang = request.META.get("HTTP_ACCEPT_LANGUAGE", "")

    raw = f"{ua}|{ip}|{lang}"
    return hashlib.sha256(raw.encode()).hexdigest()
