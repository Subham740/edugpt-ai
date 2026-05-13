from app.core.settings import settings


def vision_status() -> dict:
    return {
        "offline": True,
        "workspace": str(settings.vision_dir),
        "engines": ["OpenCV", "Tesseract OCR", "YOLOv8", "ONNX Runtime", "MediaPipe"],
        "features": [
            "webcam inference",
            "AI whiteboard",
            "whiteboard digitization",
            "handwriting recognition",
            "AI math solving",
            "handwritten note recognition",
            "diagram recognition",
            "smart shape detection",
            "AI annotations",
            "attendance recognition",
            "educational image analysis",
        ],
        "whiteboard": {
            "engines": ["Excalidraw", "Fabric.js", "OpenCV", "OCR"],
            "outputs": ["concept maps", "auto notes", "equation explanations", "diagram explanations"],
        },
        "model_slots": ["onnx", "torchscript", "tensorrt", "edgetpu"],
    }
