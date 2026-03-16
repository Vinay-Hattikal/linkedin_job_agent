# LinkedIn Job Agent 🚀

An automated AI-powered job discovery and notification agent specifically designed for the Indian tech market. 

## Features
- **Targeted Discovery**: X-Ray searches across LinkedIn Jobs, Naukri, and top company career portals.
- **AI Analysis**: Uses Groq (Llama 3.1) for sub-second relevance scoring and data extraction.
- **Instant Notifications**: Sends high-quality job alerts to Telegram in under 2 minutes.
- **Strict Filtering**: Focuses on India-based software engineering and Python roles.

## Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd linkedin_job_agent
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**:
   Create a `.env` file with the following keys:
   ```env
   TELEGRAM_TOKEN=your_token
   TELEGRAM_CHAT_ID=your_id
   GROQ_API_KEY=your_groq_key
   SERPAPI_KEY=your_serpapi_key
   ```

4. **Run the agent**:
   ```bash
   python main.py
   ```

## Project Structure
- `main.py`: Entry point and main orchestration logic.
- `agents/`: AI agents for discovery, extraction, and ranking.
- `tools/`: Utility scripts for scraping, searching, and link extraction.
- `filters/`: Logic for deduplication and keyword matching.

## Disclaimer
This tool is for educational purposes. Ensure compliance with the Terms of Service of the platforms being searched.
