import queue
import threading
import time

def microservice_auth(q):
    print("Microsserviço de Autenticação iniciado.")
    q.put({"user_id": 123, "authenticated": True})
    print("Dados de autenticação enviados para Billing.")
    time.sleep(2)

def microservice_billing(q):
    print("Microsserviço de Billing iniciado.")
    try:
        data = q.get(timeout=5)
        print("Usuário autenticado, processando pagamento.")
    except queue.Empty:
        print("Nenhuma mensagem recebida - falha isolada, mas serviço continua.")

q = queue.Queue()

t1 = threading.Thread(target=microservice_auth, args=(q,))
t2 = threading.Thread(target=microservice_billing, args=(q,))

t1.start(); t2.start()
t1.join(); t2.join()

print("\nSimulando falha no Microsserviço de Autenticação...")
t3 = threading.Thread(target=microservice_billing, args=(queue.Queue(),))
t3.start(); t3.join()

print("Sistema principal (streaming) não afetado pela falha.")
