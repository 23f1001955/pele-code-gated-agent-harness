import asyncio
import json
import os
from pathlib import Path
import websockets
from harness import CodeGatedEngineeringHarness

HARNESS = CodeGatedEngineeringHarness(os.environ.get("PLE_MODEL_API", "google-cloud/gemini-4-neon"))

async def handle_connection(websocket):
    async for raw in websocket:
        msg = json.loads(raw)
        task_id = str(msg.get("task_id", "smoke_test"))
        prompt = str(msg.get("prompt", ""))
        workspace = Path(msg.get("workspace", "/tmp/ple_workspace"))
        workspace.mkdir(parents=True, exist_ok=True)
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(HARNESS.run_task, task_id, prompt, workspace),
                timeout=float(os.environ.get("PLE_TASK_TIMEOUT_S", "20000")),
            )
            await websocket.send(json.dumps({"type": "done", "task_id": task_id, "result": result}))
        except Exception as exc:
            await websocket.send(json.dumps({"type": "error", "task_id": task_id, "message": str(exc)}))

async def main():
    port = int(os.environ.get("PORT", "8080"))
    async with websockets.serve(handle_connection, "0.0.0.0", port):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
