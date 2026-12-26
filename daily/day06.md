
# Day 6 – A Chatbot That Remembers

## What I Learned
- LLMs are stateless by default.
- Chat history helps a chatbot remember previous conversations.
- System messages define the chatbot's personality.
- Long conversation histories use more tokens.
- Trimming history reduces the conversation context.

## Project
Built a StudyBuddy chatbot using LangChain.

Features:
- Maintains conversation history.
- Remembers user details while they remain in history.
- Uses a friendly study-helper personality.
- Keeps the system message and last four messages.

## Experiment Observations

### Before trimming
StudyBuddy remembered my name (Deepika) and exam date (January 10).

### After trimming
StudyBuddy forgot my name and exam date after several new messages because older messages were removed.

## Conclusion
Conversation history gives an LLM short-term conversational memory. Trimming controls the amount of history sent to the model, but can remove important older information.
