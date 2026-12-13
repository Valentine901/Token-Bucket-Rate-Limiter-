def get_key(request):
    api_key = request["headers"].get("x-api-key")
    if api_key:
        return api_key
    return request["ip"]

