import redis
import time
import random
import string
import threading

# Configuration
REDIS_HOST = 'localhost'
REDIS_PORT = 6380  # Note: You changed the mapped port to 6380 in docker-compose
NUM_THREADS = 50
OPS_PER_THREAD = 20000

def generate_random_string(length=20):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def stress_test_worker(worker_id):
    # Create a separate connection for each thread to simulate concurrent clients
    try:
        r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0, socket_timeout=5)
        # Test connection
        r.ping()
    except Exception as e:
        print(f"Worker {worker_id}: Connection failed - {e}")
        return

    print(f"Worker {worker_id} started...")
    
    for i in range(OPS_PER_THREAD):
        key = f"test_key:{worker_id}:{i}"
        value = generate_random_string(500)
        
        try:
            # 1. SET operation
            r.set(key, value)
            
            # 2. GET operation
            r.get(key)
            
            # 3. Simulate random additional load (e.g., expiry or list push)
            action = random.random()
            if action < 0.2:
                r.expire(key, 60)
            elif action < 0.4:
                r.lpush(f"test_list:{worker_id}", value)
            elif action < 0.6:
                r.hset(f"test_hash:{worker_id}", key, value)
            elif action < 0.8:
                r.sadd(f"test_set:{worker_id}", value)
                
        except Exception as e:
            print(f"Worker {worker_id}: Error on iteration {i} - {e}")
            break

    print(f"Worker {worker_id} finished.")

def main():
    print(f"Starting Redis stress test...")
    print(f"Target: {REDIS_HOST}:{REDIS_PORT}")
    print(f"Threads: {NUM_THREADS}")
    print(f"Operations per thread: {OPS_PER_THREAD}")
    
    start_time = time.time()
    
    threads = []
    for i in range(NUM_THREADS):
        t = threading.Thread(target=stress_test_worker, args=(i,))
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()
        
    duration = time.time() - start_time
    # Roughly calculating total commands (SET + GET + occasional others)
    estimated_ops = NUM_THREADS * OPS_PER_THREAD * 2.3
    
    print("-" * 30)
    print("Stress test completed!")
    print(f"Total time: {duration:.2f} seconds")
    print(f"Estimated throughput: {estimated_ops / duration:.2f} commands/second")

if __name__ == "__main__":
    main()
