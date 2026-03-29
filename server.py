import socket
import time
import json
import threading

# Configurações de Rede
HOST = '0.0.0.0'
PORT = 5005
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

# Estado do Jogo (Autoridade)
state = {
    "ball_x": 400, "ball_y": 300,
    "ball_vx": 250, "ball_vy": 250, # Pixels por segundo
    "p1_y": 250, "p2_y": 250,
    "score1": 0, "score2": 0,
    "timestamp": 0
}

clientes_conectados = []

def processar_rede():
    while True:
        try:
            data, addr = server_socket.recvfrom(1024)
            if addr not in clientes_conectados:
                clientes_conectados.append(addr)
                print(f"Novo cliente: {addr}")
            
            # Recebe o input do cliente (ex: "UP" ou "DOWN")
            mensagem = json.loads(data.decode())
            cliente_id = clientes_conectados.index(addr)
            
            # Move as raquetes baseado no input
            if cliente_id == 0:
                state["p1_y"] += mensagem.get("move", 0)
            elif cliente_id == 1:
                state["p2_y"] += mensagem.get("move", 0)
                
        except Exception as e:
            pass

def loop_do_jogo():
    last_time = time.time()
    while True:
        current_time = time.time()
        dt = current_time - last_time
        last_time = current_time
        
        # Atualiza a física da bola
        state["ball_x"] += state["ball_vx"] * dt
        state["ball_y"] += state["ball_vy"] * dt
        
        # Colisão simples com teto e chão
        if state["ball_y"] <= 0 or state["ball_y"] >= 600:
            state["ball_vy"] *= -1
            
        # (Aqui você adicionaria a lógica de colisão com as raquetes e pontuação)
        
        # Prepara o pacote para envio
        state["timestamp"] = current_time
        pacote = json.dumps(state).encode()
        
        # Envia o estado do jogo para todos os clientes a ~30 ticks por segundo
        for addr in clientes_conectados:
            server_socket.sendto(pacote, addr)
            
        time.sleep(1/30) # Tickrate do servidor

# Inicia as threads
threading.Thread(target=processar_rede, daemon=True).start()
print(f"Servidor UDP rodando em {HOST}:{PORT}")
loop_do_jogo()
