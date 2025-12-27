# LangGraph Blog Title Generator

## Description
A Python-based AI agent using LangGraph that extracts topics from text and generates catchy blog titles.

## Features
- 🔄 State machine-based workflow
- 📊 Sequential processing with LangGraph
- 🎯 Topic extraction and title generation
- 🤖 Uses Windsurf API for AI capabilities

## Installation

1. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env and add your WINDSURF_API_KEY
```

## Usage

```bash
python main.py
```

## Architecture

### State Machine Flow
```
[Start]  [Extract Topics]  [Generate Titles]  [End]
```

### State Object
- `text`: Input text to analyze
- `topics`: Extracted topics (string)
- `titles`: Generated blog titles (string)

### Nodes
1. **extract_topics**: Analyzes text and extracts 1-3 key topics
2. **generate_titles**: Creates two blog titles per topic

## Pros
✅ Mature ecosystem with extensive documentation
✅ Large community and many examples
✅ Quick prototyping for simple workflows
✅ Integration with LangChain tools
✅ Visual workflow representation

## Cons
❌ Stringly-typed state (no compile-time safety)
❌ Workflow defined via magic strings (error-prone)
❌ No domain modeling encouragement
❌ Manual workflow construction required
❌ Limited parallelization support
❌ Python performance limitations
❌ Difficult to test in isolation
❌ Poor enterprise integration

## Key Limitations
- **Type Safety**: State is dictionary-based with string keys
- **Validation**: No compile-time checks for workflow correctness
- **Testing**: Node isolation requires mocking
- **Scalability**: Python GIL limits true parallelization
