from fastapi import HTTPException

def not_found_exception():
    return HTTPException(status_code=404, detail="Summary not found")
