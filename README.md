# Cloud LLaMA Chatbot

Streamlit Chatbot Using Hugging Face Inference API and Llama Models.

### Features
- Streamlit UI with conversation history
- Uses Hugging Face Router-backed chat completion API via `huggingface_hub`
- Environment-based secret handling with `.env`

### Project Structure
- `src/app.py` - Streamlit app (chat UI + HF call)
- `requirements.txt` - Python dependencies
- `.env` - Local secrets (not committed)

### Setup
1. Create a Hugging Face account and generate an access token.
2. Create a `.env` file in the project root:
   ```bash
   HF_TOKEN=your_hugging_face_token_here
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Quick start using the template:
   ```bash
   # Copy the template and fill in your real token
   cp .env.example .env
   ```

### Run
```bash
streamlit run src/app.py
```

### Demo Screenshot
Add a screenshot to show the UI in your GitHub README:
```bash
# Option 1: Place an image in a folder (recommended)
docs/demo.png
```
Then reference it in the README:
```markdown
![Chatbot Demo](docs/demo.png)
```

### Configure Model
In `src/app.py`, update the model string:
```python
MODEL = "meta-llama/Llama-3.2-1B-Instruct"
```

### Notes
- Some models require you to accept their license on the model page.
- If you see authorization errors, confirm your token and model permissions.

### GitHub Tips
- Add `.env` to `.gitignore` so secrets never get committed.
- Consider adding a sample file like `.env.example`.
