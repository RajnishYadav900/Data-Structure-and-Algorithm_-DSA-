from Queue import Queue
import time
if __name__ == "__main__":
    print_queue=Queue()
    print_queue.enqueue("document1.pdf")
    print_queue.enqueue("Image2.png")
    print_queue.enqueue("Report3.docx")
    print_queue.enqueue("presentation4.pptx")
    
    while not print_queue.isempty():
        current_job = print_queue.dequeue()
        print(f"printing:{current_job}...")
        time.sleep(4)
        print(f"finished printing:{current_job}...\n")