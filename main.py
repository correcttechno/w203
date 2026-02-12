from ultralytics import YOLO

# Modeli yüklə
model = YOLO("yolov8n.pt")  # ilk işə düşəndə özü yükləyəcək

# Şəkil üzərində test (lokal fayl da ola bilər)
image_path = "https://ultralytics.com/images/bus.jpg"

results = model(image_path)

# Nəticələri oxu və konsola yaz
for r in results:
    boxes = r.boxes  # tapılan obyektlər
    
    print(f"\nŞəkil: {image_path}")
    print(f"Tapılan obyekt sayı: {len(boxes)}")
    print("-" * 40)

    for box in boxes:
        cls_id = int(box.cls[0])           # sinif ID
        conf = float(box.conf[0])          # dəqiqlik faizi
        class_name = model.names[cls_id]   # sinif adı
        xyxy = box.xyxy[0].tolist()        # koordinatlar

        print(f"Obyekt: {class_name}")
        print(f"Confidence: {conf:.2f}")
        print(f"Koordinatlar (x1,y1,x2,y2): {xyxy}")
        print("-" * 40)
