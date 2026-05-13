import redis
import json
import time
from datetime import datetime


redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)
QUEUE_NAME = "pedidos"

print("🚀 Worker iniciado - aguardando pedidos...")

while True:
    
    item = redis_client.brpop(QUEUE_NAME, timeout=5)
    
    if item:
        _, pedido_json = item
        pedido = json.loads(pedido_json)
        
        print(f"✅ Processando pedido {pedido.get('id')}")
        print(f"   Cliente: {pedido.get('cliente')}")
        print(f"   Produto: {pedido.get('produto')}")
        print(f"   Horário: {datetime.now().strftime('%H:%M:%S')}")
        print("-" * 50)
        
       
        time.sleep(2)