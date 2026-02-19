# PromptGuard: AI-Powered Prompt Injection Detection

PromptGuard is a web application designed to detect and prevent prompt injection attacks on Large Language Models (LLMs). It uses a sophisticated NLP model to analyze user input and identify potentially malicious prompts that could compromise the security or integrity of an AI system. This tool is built with a Flask backend for the detection logic and a Streamlit frontend for an interactive user experience.

## Features

-   **Advanced Threat Detection**: Utilizes a transformer-based model to analyze and classify prompts, identifying potential injection attacks.
-   **Interactive Interface**: A user-friendly web interface built with Streamlit that allows for real-time prompt analysis.
-   **Scalable Backend**: A robust Flask API that handles the processing and classification of prompts.
-   **Adversarial ML Defense**: Implements techniques to defend against adversarial machine learning tactics aimed at fooling the detection model.

## Tech Stack

-   **Backend**: Flask, Transformers, PyTorch/TensorFlow
-   **Frontend**: Streamlit
-   **Natural Language Processing**: Hugging Face Transformers
-   **Deployment**: Can be deployed using Docker, Gunicorn, and a web server like Nginx.

## Project Structure


├── backend
│   ├── app.py                  # Flask application
│   └── detector.py             # Prompt injection detection logic
├── frontend
│   └── app.py                  # Streamlit user interface
├── .gitignore
├── README.md
└── requirements.


## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/PromptGuard.git](https://github.com/your-username/PromptGuard.git)
    cd PromptGuard
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

1.  **Start the Flask backend:**
    ```bash
    python backend/app.py
    ```
    The backend server will start on `http://127.0.0.1:5000`.

2.  **Run the Streamlit frontend in a new terminal:**
    ```bash
    streamlit run frontend/app.py
    ```
    The frontend application will be available at `http://localhost:8501`.

## Usage

-   Open your web browser and navigate to the Streamlit URL.
-   Enter the prompt you want to analyze in the text area.
-   Click the "Analyze" button to see the classification result.
-   The application will indicate whether the prompt is considered "Benign" or "Malicious".

## System Design

PromptGuard is designed with a decoupled architecture. The Streamlit frontend acts as the client, capturing user input and sending it to the Flask backend for analysis. The backend houses the core logic, including the transformer model for prompt injection detection. This separation of concerns allows for independent development, scaling, and maintenance of the frontend and backend.



[Image of a system architecture diagram]


## Contributing

Contributions are welcome! If you have suggestions for improvements or new features, please open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for details.