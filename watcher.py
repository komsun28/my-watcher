import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MyHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            print(f"NEW file created: {event.src_path}")

    def on_modified(self, event):
        if not event.is_directory:
            print(f"EDIT file modified: {event.src_path}")

    def on_deleted(self, event):
        if not event.is_directory:
            print(f"DEL file deleted: {event.src_path}")

if __name__ == "__main__":
    path = "."
    event_handler = MyHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    print(f"WATCHING folder: {path}")
    print("Press Ctrl+C to stop")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
    print("STOPPED")
