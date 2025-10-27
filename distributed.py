import os
import cv2
import time
import multiprocessing as mp
from math import ceil

INPUT_DIR = "data_set"
OUTPUT_DIR = "output_distributed"
SEQ_OUTPUT_DIR = "output_sequential"
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(SEQ_OUTPUT_DIR, exist_ok=True)

def process_image(image_path, save_path):
    img = cv2.imread(image_path)
    if img is None:
        return
    img = cv2.resize(img, (128, 128))
    cv2.putText(img, "WM", (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)
    cv2.imwrite(save_path, img)

def node_worker(node_id, image_paths, results_dict):
    start = time.time()
    count = 0

    for img_path in image_paths:
        rel_path = os.path.relpath(img_path, INPUT_DIR)
        save_path = os.path.join(OUTPUT_DIR, rel_path)
        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        process_image(img_path, save_path)
        count += 1

    elapsed = time.time() - start
    results_dict[node_id] = (count, elapsed)

def sequential_worker(image_paths):
    start = time.time()
    count = 0

    for img_path in image_paths:
        rel_path = os.path.relpath(img_path, INPUT_DIR)
        save_path = os.path.join(SEQ_OUTPUT_DIR, rel_path)
        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        process_image(img_path, save_path)
        count += 1

    elapsed = time.time() - start
    return count, elapsed

def get_all_images():
    imgs = []
    for root, _, files in os.walk(INPUT_DIR):
        for file in files:
            if file.lower().endswith((".jpg", ".png", ".jpeg")):
                imgs.append(os.path.join(root, file))
    return imgs

if __name__ == "__main__":
    mp.set_start_method("spawn")
    images = get_all_images()
    total_images = len(images)
    
    if total_images == 0:
        print("No images found in the input directory!")
        exit(1)

    print(f"Found {total_images} images to process")

    # First, run sequential processing to get baseline time
    print("Running sequential processing...")
    seq_count, seq_time = sequential_worker(images)
    print(f"Sequential processing completed: {seq_count} images in {seq_time:.2f}s")

    # Now run distributed processing
    print("\nRunning distributed processing...")
    
    # Split images between nodes
    half = ceil(total_images / 2)
    node1_imgs = images[:half]
    node2_imgs = images[half:]

    manager = mp.Manager()
    results = manager.dict()

    total_start = time.time()

    p1 = mp.Process(target=node_worker, args=(1, node1_imgs, results))
    p2 = mp.Process(target=node_worker, args=(2, node2_imgs, results))

    p1.start()
    p2.start()
    p1.join()
    p2.join()

    distributed_time = time.time() - total_start

    # Calculate efficiency
    efficiency = seq_time / distributed_time

    # Print results
    print("\n" + "="*50)
    print("DISTRIBUTED PROCESSING RESULTS")
    print("="*50)
    
    if 1 in results:
        print(f"Node 1 processed {results[1][0]} images in {results[1][1]:.2f}s")
    if 2 in results:
        print(f"Node 2 processed {results[2][0]} images in {results[2][1]:.2f}s")
    
    print(f"\nTotal distributed time: {distributed_time:.2f}s")
    print(f"Sequential time: {seq_time:.2f}s")
    print(f"Efficiency: {efficiency:.2f}x over sequential")
    
    total_processed = sum(results[node][0] for node in results)
    print(f"Total images processed: {total_processed}")