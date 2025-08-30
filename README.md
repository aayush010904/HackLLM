
document-qa-system/
├── app.py                    # FastAPI application & main API endpoint
├── config.py                 # Environment configuration & API keys
├── document_processor.py     # Multi-format document text extraction
├── vector_store.py           # Pinecone vector operations & embeddings
├── llm_client.py             # Groq LLM integration & prompt engineering
├── pipeline.py               # Complete processing workflow orchestration
├── test_api.py               # Comprehensive API testing with metrics
├── requirements.txt          # Python dependencies specification
└── README.md                 # Complete project documentation

# Med-Summarize 🩺

[cite_start]A project by **Gemini Solutions** for the **HackLLM Medical Summarization Challenge**[cite: 2, 3].

[cite_start]Med-Summarize is a web application designed to bridge the medical communication gap[cite: 17]. [cite_start]It takes complex medical Question-Answer (Q&A) texts and generates two distinct, audience-specific summaries[cite: 7]:

  * [cite_start]A **patient-friendly summary** in simple, easy-to-understand language[cite: 7].
  * [cite_start]A **clinician-focused summary** that retains key technical terminology for medical professionals[cite: 7].

-----

## ✨ Key Features

  * [cite_start]**Dual Summary Generation:** Creates two summaries tailored for both patients and clinicians from a single source text[cite: 18].
  * [cite_start]**Side-by-Side View:** A clean user interface displays both summaries next to each other for easy comparison[cite: 25, 81].
  * [cite_start]**Safety First:** The application prominently displays a disclaimer advising that the output is for informational purposes and not a substitute for professional medical advice[cite: 25, 82].
  * [cite_start]**Interactive Provenance (Planned):** A feature to allow users to trace summarized text back to its original source sentence[cite: 25, 131].

-----

## 🏗️ Architecture

[cite_start]The project is built on a robust and scalable three-tier web architecture, which was fully implemented as originally planned[cite: 8, 9, 49]. [cite_start]This decoupled approach ensures each component can be developed and maintained independently[cite: 22].

1.  [cite_start]**Frontend (React):** A user-facing single-page application (SPA) that provides a clean and intuitive interface for users to input text and view the generated summaries[cite: 24, 79].
2.  **Backend (Node.js & Express):** Acts as the central logic layer. [cite_start]It receives requests from the React frontend, validates the input, and communicates with the AI model server[cite: 26, 84, 85].
3.  [cite_start]**Model Serving (Python & FastAPI):** A high-performance, dedicated server that hosts the fine-tuned summarization model and exposes it via a simple REST API endpoint[cite: 28, 29, 90].

-----

## 🧠 The AI Model

[cite_start]While our initial plan involved highly complex and novel models like a Graph-Augmented Transformer (GAT-Former) and a LoRA-tuned T5, we made a strategic pivot to ensure a high-quality, functional final product[cite: 10, 58, 59].

### The Final Approach: Fine-Tuned DistilBART

[cite_start]Our core innovation shifted from model architecture to a sophisticated fine-tuning strategy[cite: 12].

  * [cite_start]**Model:** We used the proven `sshleifer/distilbart-cnn-6-6`, a well-established summarization model[cite: 11, 60].
  * [cite_start]**Conditional Prompting:** This was the key to our success[cite: 94]. [cite_start]We taught a single model to perform two different tasks by adding special tokens (`<clinician>` and `<patient>`) to the input text during training[cite: 95, 96]. [cite_start]This conditions the model to adopt the correct "persona" for each summary type[cite: 99].
  * [cite_start]**Training:** The model was fine-tuned for three epochs using the Hugging Face `Seq2SeqTrainer`[cite: 101, 102]. [cite_start]The final version used is the one that performed best on the validation set[cite: 107].
  * [cite_start]**Evaluation:** The model achieved strong ROUGE scores, indicating its output is highly aligned with our target summaries[cite: 119, 121].

-----

## 💻 Tech Stack

  * [cite_start]**Frontend:** React [cite: 24]
  * [cite_start]**Backend:** Node.js, Express.js [cite: 26]
  * [cite_start]**ML Model Serving:** Python, FastAPI [cite: 28]
  * [cite_start]**ML Frameworks:** Hugging Face (Transformers, Seq2SeqTrainer) [cite: 41, 101]
  * [cite_start]**Initial ML Concepts:** TensorFlow, Keras, Spektral, spaCy [cite: 36, 37, 56]

-----

## 🔧 Getting Started

To get a local copy up and running, follow these simple steps.

1.  **Clone the repo**
    ```sh
    git clone https://github.com/your_username/Med-Summarize.git
    ```
2.  **Install Frontend Dependencies**
    ```sh
    cd frontend
    npm install
    ```
3.  **Install Backend Dependencies**
    ```sh
    cd backend
    npm install
    ```
4.  **Install Model Server Dependencies**
    ```sh
    cd model-server
    pip install -r requirements.txt
    ```
5.  **Run all three servers** and visit the frontend URL in your browser.

-----

## 🗺️ Future Roadmap

[cite_start]We have a clear roadmap for future enhancements based on our solid foundation[cite: 128].

1.  [cite_start]**Enhance the ML Core:** Revisit the LoRA-T5 strategy using our now-established data pipeline to potentially boost summary accuracy[cite: 129, 130].
2.  [cite_start]**Implement Full Provenance:** Complete the interactive tracing feature in the React frontend[cite: 131].
3.  [cite_start]**Containerize and Deploy:** Package the entire application into Docker containers for easy, reproducible deployment[cite: 132].
