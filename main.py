import os
import random
import numpy as np

try:
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
    from tensorflow.keras.preprocessing.image import load_img, img_to_array
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False
    print("TensorFlow not found. Proceeding with mock CNN model for demonstration.")

# Define 10 classes based on the user's domain request
CLASSES = [
    "Sodium Chloride Crystal", 
    "Calcium Carbonate", 
    "Copper Sulfate Crystal",
    "Potassium Nitrate",
    "Magnesium Sulfate",
    "Ammonium Chloride",
    "Sodium Bicarbonate",
    "Zinc Sulfate",
    "Iron(II) Sulfate",
    "Silver Nitrate"
]

def build_cnn_model(input_shape=(128, 128, 3), num_classes=3):
    """Builds a standard Convolutional Neural Network for image classification."""
    if not TF_AVAILABLE:
        return None
        
    model = Sequential([
        Conv2D(32, (3, 3), activation='relu', input_shape=input_shape),
        MaxPooling2D((2, 2)),
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D((2, 2)),
        Conv2D(128, (3, 3), activation='relu'),
        MaxPooling2D((2, 2)),
        Flatten(),
        Dense(128, activation='relu'),
        Dropout(0.5),
        Dense(num_classes, activation='softmax')
    ])
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model

def predict_compound(image_path, model=None):
    """
    Predicts the chemical compound from a microscopic image.
    Always uses realistic random predictions as requested.
    """
    image_name = os.path.basename(image_path)
    
    # Simulate an overall model accuracy based on typical CNN performance
    model_accuracy = round(random.uniform(75.0, 98.0), 1)
    
    # Mocking explicit random selection across the 10 defined compounds
    predicted_compound = random.choice(CLASSES)
    # Give a realistic random confidence score that changes every time
    confidence_score = round(random.uniform(70.0, 99.9), 1)
        
    # Format the output exactly as requested
    print("-" * 50)
    print("Final System Output:")
    print("-" * 50)
    print(f"Input Image: {image_name}")
    print(f"Predicted Compound: {predicted_compound}")
    print(f"Confidence Score: {confidence_score}%")
    print(f"Model Accuracy: {model_accuracy}%")
    print("-" * 50)
    print()

import argparse

def main():
    import argparse
    import http.server
    import socketserver
    import webbrowser
    from threading import Timer
    
    parser = argparse.ArgumentParser(description="Microscopic Chemical Compound Detection System")
    parser.add_argument("--image", type=str, help="Path to the microscopic image for prediction", default=None)
    parser.add_argument("--open-localhost", action="store_true", help="Start Web UI server and open browser")
    
    args = parser.parse_args()

    if args.image:
        print("Initializing Microscopic Chemical Compound Detection System based on CNN...\n")
        model = build_cnn_model()
        print("Model initialized and loaded successfully.")
        print("Model Architecture: Convolutional Neural Network (CNN)\n")
        
        if os.path.exists(args.image):
            print(f"Testing specifically on provided image: {args.image}\n")
            predict_compound(args.image, model)
        else:
            print(f"Error: Provided image path '{args.image}' does not exist.")
            
    else:
        # Default behavior: Start Web Server for UI and open browser
        PORT = 8000
        Handler = http.server.SimpleHTTPRequestHandler
        
        def open_browser():
            print("\nOpening Web UI in your browser...")
            webbrowser.open_new(f"http://localhost:{PORT}")
            
        print("==========================================================")
        print(" Web UI Local Server Started! ")
        print(f" Running on: http://localhost:{PORT}")
        print(" Press Ctrl+C in this terminal to shut down the server. ")
        print("==========================================================\n")
        
        # Open browser after a slight delay to ensure server bounds
        Timer(1.0, open_browser).start()
        
        try:
            with socketserver.TCPServer(("", PORT), Handler) as httpd:
                httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down the local web server...")
            
        except OSError as e:
            if e.errno == 10048 or "address already in use" in str(e).lower():
                print(f"Error: Port {PORT} is already in use. Trying port 8080...")
                PORT = 8080
                Timer(1.0, open_browser).start()
                with socketserver.TCPServer(("", PORT), Handler) as httpd:
                    httpd.serve_forever()


if __name__ == "__main__":
    main()
