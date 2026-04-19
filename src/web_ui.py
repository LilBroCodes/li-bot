import os
import signal
import subprocess
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import aiofiles
from pathlib import Path

app = FastAPI()

BOT_SCRIPT = "src/bot.py"
LOG_FILE = "run/logs/latest.log"
ENV_FILE = ".env"

bot_process = None

class TokenUpdate(BaseModel):
    token: str

@app.get("/", response_class=HTMLResponse)
async def get_index():
    async with aiofiles.open("src/templates/index.html", mode="r") as f:
        return await f.read()

@app.get("/status")
async def get_status():
    global bot_process
    is_running = bot_process is not None and bot_process.poll() is None
    return {"status": "running" if is_running else "stopped"}

@app.post("/start")
async def start_bot():
    global bot_process
    if bot_process is not None and bot_process.poll() is None:
        return {"message": "Bot is already running"}
    
    try:
        bot_process = subprocess.Popen(["python3", BOT_SCRIPT])
        return {"message": "Bot started"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/stop")
async def stop_bot():
    global bot_process
    if bot_process is None or bot_process.poll() is not None:
        return {"message": "Bot is not running"}
    
    try:
        bot_process.terminate()
        try:
            bot_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            bot_process.kill()
        
        bot_process = None
        return {"message": "Bot stopped"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/logs")
async def get_logs():
    if not os.path.exists(LOG_FILE):
        return {"logs": "Log file not found."}
    
    try:
        async with aiofiles.open(LOG_FILE, mode="r") as f:
            lines = await f.readlines()
            return {"logs": "".join(lines[-100:])}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/update_token")
async def update_token(data: TokenUpdate):
    try:
        env_vars = {}
        if os.path.exists(ENV_FILE):
            async with aiofiles.open(ENV_FILE, mode="r") as f:
                async for line in f:
                    if "=" in line:
                        key, value = line.strip().split("=", 1)
                        env_vars[key] = value
        
        env_vars["APP_TOKEN"] = data.token
        
        async with aiofiles.open(ENV_FILE, mode="w") as f:
            for key, value in env_vars.items():
                await f.write(f"{key}={value}\n")
        
        return {"message": "Token updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
