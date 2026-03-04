from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import json
from ollama import chat
from auth.jwt import verify_token_str

router = APIRouter()


@router.websocket("/ws/generate")
async def websocket_generate(websocket: WebSocket):
    await websocket.accept()

    token = websocket.cookies.get("access_token")

    if not token:
        await websocket.send_json({"error": "Missing access_token cookie"})
        await websocket.close(code=1008)
        return

    try:
        user = verify_token_str(token)
    except Exception:
        await websocket.send_json({"error": "Invalid token"})
        await websocket.close(code=1008)
        return

    conversation = [{"role": "system", "content": "You are a helpful assistant"}]

    try:
        while True:
            req = json.loads(await websocket.receive_text())
            prompt = req.get("prompt")
            model = req.get("model")

            if not prompt:
                await websocket.send_json({"error": "Missing prompt"})
                continue

            if not model:
                await websocket.send_json({"error": "Missing model"})
                continue

            # ✅ add user message
            conversation.append({"role": "user", "content": prompt})

            result = chat(
                model=model,
                messages=conversation,
                options={
                    # "num_predict": max(200, min(req.get("max_tokens", 300), 800)),
                    "temperature": req.get("temperature", 0.7),
                },
            )

            msg = result.get("message", {})
            content = msg.get("content") or ""

            # ✅ add assistant message
            conversation.append({"role": "assistant", "content": content})


            await websocket.send_json(
                {
                    "user": user,
                    # "conversation": conversation,
                    "last_message": content,
                    "model": model,
                }
            )

    except WebSocketDisconnect:
        return
    except Exception:
        await websocket.close(code=1011)
