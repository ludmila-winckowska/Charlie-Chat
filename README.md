# Charlie Chat

Charlie Chat is a Python project for communicating with AI models through the OpenAI API.

The project is currently under development. Its main goal is to explore how APIs, local conversation storage, context management, long-term memory, and information retrieval work in AI applications.

## Current Features

- Communication with GPT-4o through the OpenAI API
- Custom assistant personality stored in a separate module
- Conversation continuity during the current session
- Automatic local storage of user messages and model responses in JSONL format
- API credentials kept outside the source code using an environment variable

## Project Goal

The long-term goal is to build a chat application with its own local memory system.

Instead of sending the entire conversation history to the model, Charlie Chat will use a moving context window containing recent messages. Older conversations will remain stored locally and relevant memories will be retrieved when they are needed.

The planned memory system will eventually search not only by matching words, but also by meaning, allowing relevant information from previous conversations to be included in the model's context.

The goal is to create a continuous conversation experience without having to start a completely new chat when the active context becomes too large.

## Planned Development

- Token-based moving context window
- Long-term local memory
- Retrieval of relevant information from conversation history
- Semantic search
- RAG (Retrieval-Augmented Generation)
- Further development of the chat interface

## Learning Goal

This is also a learning project. I am building Charlie Chat step by step while learning the technologies required for each new task.

My goal is to understand how AI applications manage API requests, conversation history, context, memory, and information retrieval, and then implement these mechanisms myself in Python.

## Status

Work in progress.

## Usage

This repository is public for portfolio and educational purposes.

The source code may be viewed for learning, evaluation, and demonstration purposes. Commercial use, redistribution, modification, or incorporation of this code into other projects is not permitted without my explicit permission.

All rights reserved.