# Secure Prompt Firewall

A Python AI safety tool that sits in front of any LLM app and checks every prompt before it reaches the model. It blocks prompt injection attempts and redacts personal data so private information never leaks to an AI.

Built as a local-first tool. No prompt is sent to an outside API by this project. All checks run on your machine.

## Problem It Solves

When you build AI tools, users can type anything. Two common risks are:

1. **Prompt injection:** A user tries to override the system instructions, for example with "ignore previous instructions" or "you are now..."
2. **PII leakage:** A user pastes an email, phone number, or ID number into a prompt that then gets logged or sent to a model.

This tool stops both before the prompt goes any further.

## Features

- **Prompt injection detection:** Checks prompts against a list of known injection phrases
- **PII redaction:** Finds and replaces emails, phone numbers, and 13-digit ID numbers
- **Clear verdicts:** Every prompt returns `SAFE` or `BLOCKED`, plus a cleaned version
- **Interactive mode:** Type prompts live and see the verdict immediately
- **No dependencies:** Uses only Python standard library, no API keys needed

## How It Works
