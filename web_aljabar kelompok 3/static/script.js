// GANTI ISI SCRIPT.JS DENGAN INI

const fileInput = document.getElementById('upload');
const fileNameDisplay = document.getElementById('file-name');
const previewImg = document.getElementById('preview');
const processBtn = document.getElementById('processBtn');

// Elemen Gambar
const imgDamaged = document.getElementById('img-damaged');
const imgResult = document.getElementById('img-result');

// Elemen Loader
const loaderDamaged = document.getElementById('loader-damaged');
const loaderResult = document.getElementById('loader-result');

fileInput.addEventListener('change', function() {
    if (this.files && this.files[0]) {
        fileNameDisplay.textContent = this.files[0].name;
        processBtn.disabled = false;
        
        const reader = new FileReader();
        reader.onload = (e) => {
            previewImg.src = e.target.result;
            // Reset tampilan hasil
            imgDamaged.classList.add('hidden');
            imgResult.classList.add('hidden');
            imgDamaged.src = "";
            imgResult.src = "";
        };
        reader.readAsDataURL(this.files[0]);
    }
});

async function processImage() {
    if (!fileInput.files[0]) return;

    processBtn.innerText = "⏳ Sedang Merusak & Memperbaiki...";
    processBtn.disabled = true;
    
    // Tampilkan Loader
    loaderDamaged.classList.remove('hidden');
    loaderResult.classList.remove('hidden');
    imgDamaged.classList.add('hidden');
    imgResult.classList.add('hidden');

    const reader = new FileReader();
    reader.readAsDataURL(fileInput.files[0]);

    reader.onload = async function() {
        try {
            const response = await fetch('/process', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ image: reader.result })
            });
            
            const data = await response.json();
            
            if (data.damaged && data.restored) {
                // Tampilkan Gambar Rusak (Tengah)
                imgDamaged.src = data.damaged;
                imgDamaged.onload = () => {
                    loaderDamaged.classList.add('hidden');
                    imgDamaged.classList.remove('hidden');
                };

                // Tampilkan Gambar Hasil (Kanan)
                imgResult.src = data.restored;
                imgResult.onload = () => {
                    loaderResult.classList.add('hidden');
                    imgResult.classList.remove('hidden');
                    processBtn.disabled = false;
                    processBtn.innerText = "Coba Gambar Lain";
                };
            } else {
                alert("Gagal memproses data.");
            }
        } catch (error) {
            console.error(error);
            alert("Error koneksi ke server.");
            processBtn.disabled = false;
        }
    };
}