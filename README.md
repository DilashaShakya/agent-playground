# Agent Playground

Small AI apps you can run in your browser. Each one is a separate project. You type something in, the AI does the work, and you see the result on the page.

I built these projects in order. Each one taught me one agent skill.

| Project | What I learned |
| --- | --- |
| Story Creator | Creating one agent |
| Quiz Generator | Passing information from one agent to the next |
| Email Assistant | Handing work from one agent to another |
| Debate Club | Running agents at the same time |
| Study Buddy | Keeping the conversation history |
| Meeting Summarizer | Getting a structured answer with named fields |

## What you need

- Python 3.12 or newer
- uv
- An OpenAI API key

## Setup

1. Open a terminal in this folder.

2. Install the packages:

```bash
uv sync
```

3. Create a file named `.env` in this folder and put your key in it:

```bash
OPENAI_API_KEY=your_openai_api_key
```

Keep this file private. Do not share it or upload it.

## How to run a project

1. Go into the project folder. For example:

```bash
cd story_creator
```

2. Start the app:

```bash
uv run app.py
```

3. Open the link shown in the terminal. It looks like `http://127.0.0.1:7861`.

4. When you are done, press `Ctrl+C` in the terminal to stop the app.

Run one project at a time. Each project uses its own port number.

## The projects

### Story Creator

Folder: `story_creator`  
Port: `7861`  
What I learned: how to create one agent, give it instructions, and show its answer on a page.

Type a theme, such as "a lost dog in a snowy town". The app writes a short story with a title.

### Quiz Generator

Folder: `quiz_generator`  
Port: `7862`  
What I learned: how to run agents in order, and pass the first agent's answer into the next agent.

Type a topic. The app writes a short lesson and 5 quiz questions. Answer the questions, then click **Check answers** to see your score and feedback.

### Email Assistant

Folder: `email_assistant`  
Port: `7863`  
What I learned: how agents can hand work to each other. The drafter writes, the editor improves it, and the sender presents the final email.

Describe the email you want, such as "ask my manager for Friday off". The app drafts the email, cleans up the wording, and shows a version that is ready to send.

### Debate Club

Folder: `debate_club`  
Port: `7864`  
What I learned: how to run two agents at the same time, then give both answers to a third agent.

Type a motion, such as "Should cities ban cars from downtown?". One speaker argues for it, one speaker argues against it, and a judge picks the stronger side.

### Study Buddy

Folder: `study_buddy`  
Port: `7865`  
What I learned: how to keep the earlier messages, so the agent can answer follow-up questions.

Ask about a topic and keep chatting. Study Buddy explains things in simple language and can quiz you if you ask. Click **New session** to start over.

### Meeting Summarizer

Folder: `meeting_summarizer`  
Port: `7866`  
What I learned: how to ask an agent for a structured answer, with a summary, decisions, action items, and owners in separate fields.

Paste meeting notes. The app returns a short summary, the decisions, the action items, and who owns each action item.

## If something goes wrong

- If the app says it cannot find a key, check that `.env` is in this folder and that `OPENAI_API_KEY` is spelled correctly.
- If a package is missing, run `uv sync` again.
- If the page does not open, copy the link from the terminal into your browser.
