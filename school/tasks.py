from tasks.registry import task
import time

@task
def send_student_notification(student_id, message="Hello student"):
    print(f"🎓 Sending notification to student {student_id}: {message}")
    time.sleep(1)  # Simulate processing time

@task
def process_grade_report(class_id):
    print(f"📊 Processing grade report for class {class_id}")
    time.sleep(2)  # Simulate report generation
    print(f"✅ Grade report for class {class_id} completed!")

@task
def backup_student_data():
    print("💾 Starting student data backup...")
    time.sleep(3)  # Simulate backup process
    print("✅ Student data backup completed!") 