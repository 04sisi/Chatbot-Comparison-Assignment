# Chatbot-Comparison-Assignment
This project explores the evolution of chatbots by implementing and comparing a rule-based ELIZA chatbot with a modern language model (LLM). The lab demonstrates differences in response generation, flexibility, and contextual understanding using Python.

## Overview

This lab explores the evolution of chatbots from early rule-based systems to modern AI-driven language models. The objective is to implement, test, and compare a traditional ELIZA chatbot with a modern Large Language Model (LLM) to understand differences in response generation, flexibility, and contextual awareness.


## Part 1: ELIZA Chatbot (Past AI)

A custom rule-based ELIZA chatbot was implemented in Python. The chatbot uses pattern matching techniques to generate responses based on predefined rules.

### Features:

* Matches user input using regular expressions
* Generates responses based on predefined patterns
* Handles greetings, emotions, and personal statements

### Testing:

The chatbot was tested using prompts such as:

* Hello
* My name is David
* I feel stressed
* I am tired
* Because I have exams
* My mother is strict
* I need more sleep

### Results:

The chatbot responded correctly based on pattern matching. Responses were predictable and structured, demonstrating that ELIZA simulates conversation without understanding context.


## Part 2: Modern LLM Chatbot (Present AI)

A modern chatbot was implemented using a lightweight language model (`distilgpt2`) from the Hugging Face Transformers library.

### Features:

* Generates responses dynamically
* Does not rely on predefined rules
* Produces human-like text using learned language patterns

### Testing:

The same prompts used for ELIZA were applied to the LLM to ensure consistency.

### Results:

The LLM produced more flexible and varied responses. However, some outputs were less structured or contextually inaccurate, showing the probabilistic nature of text generation.


## Part 3: Comparison Experiment

Both chatbots were compared using identical prompts.

### Key Differences:

| Feature           | ELIZA      | LLM              |
| ----------------- | ---------- | ---------------- |
| Type              | Rule-based | Machine Learning |
| Response Style    | Fixed      | Generated        |
| Context Awareness | None       | Limited          |
| Flexibility       | Low        | High             |
| Resource Usage    | Low        | High             |

### Observations:

* ELIZA relies strictly on pattern matching and produces predictable responses.
* The LLM generates responses dynamically and demonstrates more natural language capabilities.
* The LLM can handle a wider range of inputs but may produce inconsistent or irrelevant answers.

### Note:

The comparison was conducted manually using equivalent prompts, as running the full comparison script required downloading a large model. Both chatbots were executed successfully, confirming that the Python environment and required libraries are properly configured.


## Conclusion

This lab demonstrates the progression of chatbot technology from simple rule-based systems to advanced AI models. ELIZA represents early AI with limited capabilities, while modern LLMs provide more flexible and natural interactions at the cost of increased computational resources.

## Files Included

* `eliza.py` – Custom rule-based chatbot
* `LLM.py` – Modern LLM chatbot implementation
* Screenshots – Outputs from both chatbots

## Requirements

* Python 3.x
* transformers library
* nltk (optional for reference)

