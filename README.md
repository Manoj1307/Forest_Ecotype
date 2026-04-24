# EcoType Forest

🌲 Forest Cover Type Prediction using Machine Learning

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Train the model
python scripts/train.py

# Run the web app
streamlit run app.py
```

## Project Structure

```
EcoType_Forest/
├── app.py                    # Streamlit web app
├── requirements.txt          # Dependencies
├── README.md                 # This file
│
├── ecotype_forest/           # Python package
│   ├── __init__.py           # Package exports
│   └── core.py               # Core ML utilities
│
├── scripts/
│   └── train.py              # Training script
│
├── data/
│   └── raw/
│       └── cover_type.csv    # Training data
│
└── models/                    # Trained model artifacts
    ├── best_model.pkl
    ├── final_scaler.pkl
    ├── cols_to_keep.pkl
    └── label_encoder.pkl
```

## Supported Cover Types

- Aspen
- Cottonwood/Willow
- Douglas-fir
- Krummholz
- Lodgepole Pine
- Ponderosa Pine
- Spruce/Fir

## Features

- Elevation, Aspect, Slope
- Distance to hydrology, roadways, fire points
- Hillshade indices

## Usage (Python API)

```python
from ecotype_forest import load_all_models, predict

# Load model
model, scaler, cols_to_keep, le = load_all_models('models')

# Make prediction
input_data = {
    'Elevation': 3000,
    'Aspect': 180,
    'Slope': 15,
    ...
}
result = predict(model, scaler, le, input_data)
print(result['prediction'])  # e.g., 'Lodgepole Pine'
```

## License

MIT
