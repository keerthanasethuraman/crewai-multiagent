# CrewAI Live News Multi-Agent

A command-line application that uses two CrewAI agents to find and summarize current news:

1. A **News Researcher** searches the live web with Serper and collects three news items.
2. A **Content Creator** rewrites the results as short, easy-to-understand bullet points.

## Features

- Searches live news for a topic entered by the user.
- Uses the Serper News endpoint.
- Returns headlines, sources, dates, links, and short summaries.
- Passes the research task output as context to the writing agent.

## Project Structure

```text
crewai-multiagent/
|-- news_crew.py
|-- readme.md
`-- .env
```

## Requirements

- Python 3.10 or later
- An OpenAI API key
- A Serper API key

Install the required Python packages:

```powershell
pip install crewai crewai-tools python-dotenv
```

## Environment Setup

Create a `.env` file in this project directory:

```dotenv
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
```

`SERP_API_KEY` is also accepted as a fallback for compatibility, but `SERPER_API_KEY` is recommended.

Do not commit `.env` or expose API keys in source code. Add `.env` to `.gitignore`.

## Run the Application

From the project directory, run:

```powershell
python news_crew.py
```

The CrewAI researcher searches for today's top three technology news stories. The writer then formats the findings as exactly five newsletter lines.

## How It Works

- `LLM(model="gpt-4o-mini")` creates the language model used by both agents.
- `SerperDevTool(search_type="news", n_results=3)` connects the researcher to live Serper news search.
- `get_news` assigns the live-news research task to the researcher.
- `write_news` assigns the final writing task to the content creator.
- `context=[get_news]` provides the research output to the writer.
- `crew.kickoff()` executes the tasks in sequence and prints the final result.

## Troubleshooting

### Missing Serper API key

Confirm that `.env` exists and contains:

```dotenv
SERPER_API_KEY=your_serper_api_key
```

Restart the terminal or script after changing environment variables.

### Missing OpenAI API key

Confirm that `.env` contains:

```dotenv
OPENAI_API_KEY=your_openai_api_key
```
