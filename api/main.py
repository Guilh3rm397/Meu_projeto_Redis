from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
import redis
import json
import time
from datetime import datetime

from fastapi import FastAPI


app = FastAPI(title="API com Redis")


redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

QUEUE_NAME = "pedidos"


@app.get("/cache")
async def cache_endpoint(request: Request):
    cache_key = "dados_exemplo"
    
    
    cached = redis_client.get(cache_key)
    
    if cached:
        return JSONResponse(
            content=json.loads(cached),
            headers={"X-Cache": "HIT"}
        )
    
    
    time.sleep(1.5) 
    dados = {
        "mensagem": "Dados novos do servidor",
        "timestamp": datetime.now().isoformat()
    }
    
    
    redis_client.setex(cache_key, 30, json.dumps(dados))
    
    return JSONResponse(
        content=dados,
        headers={"X-Cache": "MISS"}
    )


@app.post("/pedidos")
async def criar_pedido(pedido: dict):
    pedido["timestamp"] = datetime.now().isoformat()
    pedido["id"] = int(time.time() * 1000)
    
    redis_client.lpush(QUEUE_NAME, json.dumps(pedido))
    
    return {"status": "Pedido enviado para fila", "pedido": pedido}


@app.get("/contador")
async def contador_requisicoes(request: Request):
    ip = request.client.host
    key = f"contador:{ip}"
    
    
    count = redis_client.incr(key)
    
    if count == 1:
        redis_client.expire(key, 60)
    

    if count > 10:
        raise HTTPException(status_code=429, detail="Muitas requisições. Aguarde 1 minuto.")
    
    return {
        "ip": ip,
        "requisicoes_neste_minuto": count,
        "limite": 10
    }


@app.get("/")
async def root():
    return {"message": "API rodando! Teste /cache, /pedidos e /contador"}