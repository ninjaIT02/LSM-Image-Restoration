from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
import base64

app = Flask(__name__)

def least_squares_restore(image, mask):
    # Logika LSM (Interpolasi Polinomial)
    restored = image.copy()
    height, width = image.shape
    r = 1 
    damaged_pixels = np.argwhere(mask == 0)
    
    for (y, x) in damaged_pixels:
        if y < r or y >= height-r or x < r or x >= width-r:
            continue
        A = []
        b = []
        for dy in range(-r, r+1):
            for dx in range(-r, r+1):
                ny, nx = y + dy, x + dx
                if mask[ny, nx] == 255: # Ambil pixel sehat
                    A.append([1, dx, dy]) 
                    b.append(restored[ny, nx])
        
        if len(b) >= 3:
            A = np.array(A)
            b = np.array(b)
            # Rumus Sakti LSM: (A^T A)^-1 A^T b
            solution, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
            restored[y, x] = np.clip(solution[0], 0, 255)
            
    return restored

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_image():
    try:
        # 1. Terima Gambar
        image_data = request.json['image']
        if ',' in image_data: image_data = image_data.split(',')[1]
        img_bytes = base64.b64decode(image_data)
        np_img = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(np_img, cv2.IMREAD_GRAYSCALE)
        
        # Resize agar proses cepat (lebar 150px)
        scale = 150 / img.shape[1]
        dim = (150, int(img.shape[0] * scale))
        img_small = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)

        # 2. BUAT KERUSAKAN (Simulasi)
        mask = np.ones_like(img_small) * 255
        noise_prob = 0.25 # 25% pixel dibuang/dirusak
        noise_indices = np.random.choice([0, 1], size=img_small.shape, p=[noise_prob, 1-noise_prob])
        mask[noise_indices == 0] = 0
        
        # Buat gambar rusak visual
        damaged_img = img_small.copy()
        damaged_img[mask == 0] = 0 

        # 3. LAKUKAN PERBAIKAN (LSM)
        restored_img = least_squares_restore(damaged_img, mask)

        # 4. Kirim Balik (Resize output agar jelas dilihat)
        display_size = (300, int(300 * (img_small.shape[0]/img_small.shape[1])))
        
        # Encode Gambar Rusak
        dmg_display = cv2.resize(damaged_img, display_size, interpolation=cv2.INTER_NEAREST)
        _, buf_d = cv2.imencode('.png', dmg_display)
        dmg_b64 = base64.b64encode(buf_d).decode('utf-8')

        # Encode Gambar Hasil
        res_display = cv2.resize(restored_img, display_size, interpolation=cv2.INTER_NEAREST)
        _, buf_r = cv2.imencode('.png', res_display)
        res_b64 = base64.b64encode(buf_r).decode('utf-8')

        return jsonify({
            'damaged': 'data:image/png;base64,' + dmg_b64,
            'restored': 'data:image/png;base64,' + res_b64
        })

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)