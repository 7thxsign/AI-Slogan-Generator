## Description
This project contains scripts for generating social media and corporate slogans using OpenAI and Azure OpenAI.

## Structure
- `src/`: Contains the source code.
    - `assignment_week3.py`: Implementation using LangChain.
    - `assignment_week3_v2.py`: Implementation using AzureOpenAI client directly.
- `requirements.txt`: Project dependencies.

## Setup
1. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the scripts from the root directory:
```bash
python src/assignment_week3.py
# or
python src/assignment_week3_v2.py
```
