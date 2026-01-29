import time
from common.database import SessionLocal, get_db


def perform_task(session):
   print("Some logic...")


def worker_loop():
   print("Worker is working...")

while True:
    with SessionLocal() as session:
        try:
          perform_task(session)
          session.commit()
        except Exception as e:
           session.rollback()
           print(f"Error in cycle: {e}")
        
        print("Task completed. Sleep...")
        time.sleep(28000)



if __name__ == "__main__":
   worker_loop()