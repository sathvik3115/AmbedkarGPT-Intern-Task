# AmbedkarGPT-Intern-Task

A local Q&A system that uses RAG (Retrieval-Augmented Generation) with Ollama's Mistral 7B and ChromaDB.

## Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/AmbedkarGPT-Intern-Task.git
   cd AmbedkarGPT-Intern-Task
   ```

2. **Set up a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Ollama**:
   ```bash
   curl -fsSL https://ollama.ai/install.sh | sh
   ```

5. **Download the Mistral model**:
   ```bash
   ollama pull mistral
   ```

## Usage

1. **Run the application**:
   ```bash
   python main.py
   ```

2. **Rebuild the vector store** (if needed):
   ```bash
   python main.py --rebuild
   ```

3. **Try these example questions**:
   - What is the main argument about shastras?
   - What does the text say about social reform?
   - What is the comparison made about the gardener?

## Commands
- Ask any question about the text
- Type `sources` to see the source documents
- Type `help` to see available commands
- Type `exit` or `quit` to exit

## Troubleshooting

### Ollama not running
```bash
# Start the Ollama server
ollama serve
```

### Model not found
```bash
# Pull the required model
ollama pull mistral
```

### Torch installation issues
```bash
# Try reinstalling with specific version
pip install torch --force-reinstall --index-url https://download.pytorch.org/whl/cu118
```

## Demo Script
Run the demo script to test the system:
```bash
chmod +x run_demo.sh
./run_demo.sh
```

## License
MIT
