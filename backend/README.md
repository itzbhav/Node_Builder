# Backend Setup Guide

## OpenAI API Key Setup (Required)

The Integration Builder uses OpenAI's API to analyze platforms and suggest capabilities. Follow these steps to set up your API key:

1. Get your OpenAI API key:
   - Go to [OpenAI's website](https://platform.openai.com/api-keys)
   - Sign in or create an account
   - Create a new API key

2. Create a `.env` file in the `backend` directory:
   ```bash
   cd backend
   touch .env
   ```

3. Add your API key to the `.env` file:
   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_MODEL=gpt-3.5-turbo
   OPENAI_MAX_TOKENS=2000
   OPENAI_TEMPERATURE=0.7
   ```

4. Restart the backend server:
   ```bash
   python main.py
   ```

5. Verify the setup:
   - Open your browser
   - Go to `http://localhost:8000/api/health`
   - You should see: `{"status": "healthy", "openai_configured": true}`

## Troubleshooting

If you see "OpenAI API key not configured" errors:
1. Check that your `.env` file exists in the `backend` directory
2. Verify the API key is correct
3. Make sure there are no spaces around the `=` in the `.env` file
4. Restart the backend server after making changes 