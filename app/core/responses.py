# پاسخ موفق
def ok(data=None):
    return {"success": True, "data": data, "error": None}


# پاسخ ناموفق
def fail(code: str, message: str):
    return {"success": False, "data": None, "error": {"code": code, "message": message}}
