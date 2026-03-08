from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from config import DOWNLOADS_DIR
from agent import agent
import time
import os

from config import DOWNLOADS_DIR
print(DOWNLOADS_DIR)
print(DOWNLOADS_DIR.exists())

class DownloadsHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        print(f"Detected: {event.src_path}")
        result = agent.invoke({"messages": [{"role": "user", "content": event.src_path}]})
        print("Done")
        print(f"[AGENT] Final response: {result['messages'][-1].content}")

os.makedirs(DOWNLOADS_DIR, exist_ok=True)

handler = DownloadsHandler()
observer = Observer()
observer.schedule(handler, path=str(DOWNLOADS_DIR), recursive=False)
observer.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()
    observer.join()