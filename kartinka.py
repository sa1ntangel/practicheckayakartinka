from PIL import Image
import os
import time
import multiprocessing as mp

def save_image(img, original_name, operation):
    os.makedirs('processed', exist_ok=True)
    base_name = os.path.splitext(os.path.basename(original_name))[0]
    full_path = os.path.join('processed', f'out_{base_name}_{operation}.jpg')
    img.save(full_path)

def rotate(image_path):
    img = Image.open(image_path)
    start = time.time()
    rotated_image = img.rotate(90, expand=True)
    elapsed = time.time() - start
    save_image(rotated_image, image_path, 'rotated')
    return elapsed

def resize(image_path):
    img = Image.open(image_path)
    start = time.time()
    resized_image = img.resize((800, 600), Image.LANCZOS)
    elapsed = time.time() - start
    save_image(resized_image, image_path, 'resized')
    return elapsed

def grayscale(image_path):
    img = Image.open(image_path)
    start = time.time()
    gray_image = img.convert('L')
    elapsed = time.time() - start
    save_image(gray_image, image_path, 'grayscale')
    return elapsed

def clear_processed_folder():
    if os.path.exists('processed'):
        for file in os.listdir('processed'):
            file_path = os.path.join('processed', file)
            if os.path.isfile(file_path):
                os.remove(file_path)

def sequential_processing(images):
    clear_processed_folder()
    total_processing = 0
    for img_path in images:
        total_processing += rotate(img_path)
        total_processing += resize(img_path)
        total_processing += grayscale(img_path)
    print(f"Sequential time: {total_processing:.4f} seconds")
    return total_processing

def parallel_processing(images):
    clear_processed_folder()
    with mp.Pool(processes=3) as pool:
        results = []
        for img_path in images:
            results.append(pool.apply_async(rotate, (img_path,)))
            results.append(pool.apply_async(resize, (img_path,)))
            results.append(pool.apply_async(grayscale, (img_path,)))
        total_processing = sum(r.get() for r in results)
    print(f"Parallel time: {total_processing:.4f} seconds")
    return total_processing

if __name__ == '__main__':
    desktop_path = os.path.expanduser('~/OneDrive/Desktop')
    images_list = [
        os.path.join(desktop_path, 'собакен.jpg'),
        os.path.join(desktop_path, 'котик.jpg'),
        os.path.join(desktop_path, 'птичка.jpg')
    ]
    time_seq = sequential_processing(images_list)
    time_par = parallel_processing(images_list)