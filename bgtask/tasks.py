from tasks.registry import task
import time

@task
def send_notification(user_id, msg="Hello"):
    print(f"📨 Sending to user {user_id}: {msg}")
    time.sleep(1)  # Simulate network delay
    # Here you'd send email, push, etc.

@task
def fetch_movie_data(movie_id):
    print(f"🎬 Fetching data for movie ID: {movie_id}")
    time.sleep(2) 