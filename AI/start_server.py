import uvicorn
import os

if __name__ == "__main__":
    # Ensure env loaded (if not using dotenv via pydantic in main, but we are)
    # Just run uvicorn
    # Use 0.0.0.0 to accessible from network if needed, or 127.0.0.1
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
