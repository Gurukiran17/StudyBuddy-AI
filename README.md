# StudyBuddy AI
A generative AI student chatbot using Flask and Google Gemini. Python 3.10+ recommended.

## Run in VS Code on Windows
1. Extract the ZIP and open the StudyBuddy_AI folder in VS Code.
2. Open a terminal and run `python -m pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` (PowerShell: `Copy-Item .env.example .env`).
4. Obtain a Gemini API key at https://aistudio.google.com/apikey and paste it after GEMINI_API_KEY= in .env. Keep the key private. API availability, quotas and charges depend on your account.
5. Run `python app.py`.
6. Open http://127.0.0.1:5000 in your browser.

## Architecture
Browser -> Flask /chat endpoint -> Gemini API -> Flask -> Browser.
Conversation history is held in browser memory and sent with each request. Clear chat or reload to reset. No database or XAMPP is required. Questions are sent to Google's API; avoid confidential information.

## Example questions
- Explain object-oriented programming with an example.
- Generate five practice questions on computer networks.
- Explain the difference between AI and machine learning.

## Troubleshooting
If the model is unavailable, change GEMINI_MODEL in .env to a supported model for your account. If port 5000 is occupied, change the port in app.py. Internet access and a valid API key are required for generated answers.
