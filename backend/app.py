from flask import Flask, request, jsonify
from flask_cors import CORS
from detector import PromptInjectionDetector

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# Initialize the detector
# In a real-world scenario, you might load a more complex model.
# For this example, we'll use a specific pre-trained model suitable for this task.
# model_name = "distilbert-base-uncased-finetuned-sst-2-english"
model_name = "deepset/deberta-v3-base-injection" # A model specifically trained for injection detection
try:
    detector = PromptInjectionDetector(model_name)
except Exception as e:
    # If the specific model fails, fall back to a generic one.
    print(f"Could not load {model_name}. Error: {e}. Falling back to a default model.")
    detector = PromptInjectionDetector()


@app.route('/')
def home():
    return "PromptGuard Backend is running!"

@app.route('/predict', methods=['POST'])
def predict():
    """
    Receives a prompt and returns a prediction on whether it's an injection attack.
    """
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400

    data = request.get_json()
    prompt = data.get('prompt')

    if not prompt or not isinstance(prompt, str):
        return jsonify({"error": "Missing or invalid 'prompt' field"}), 400

    try:
        # Get prediction from the detector
        result = detector.predict(prompt)
        return jsonify(result)

    except Exception as e:
        app.logger.error(f"Error during prediction: {e}")
        return jsonify({"error": "An internal error occurred during prediction."}), 500


if __name__ == '__main__':
    # It's recommended to run Flask with a production-ready WSGI server like Gunicorn or uWSGI
    app.run(host='0.0.0.0', port=5000, debug=True)