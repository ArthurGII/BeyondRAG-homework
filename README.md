# Beyond RAG - GLaDOS AI Chatbot Implementation Report

## Table of Contents
- [Project Overview](#project-overview)
- [Technical Implementation](#technical-implementation)
- [Demonstration of Functionality](#demonstration-of-functionality)
- [Beyond RAG Implementation](#beyond-rag-implementation)
- [Project Structure](#project-structure)
- [Results and Observations](#results-and-observations)
- [Conclusion](#conclusion)
- [Quick Start Guide](#quick-start-guide)
- [Appendix](#appendix)

---

## Project Overview

This project implements an interactive AI chatbot with the GLaDOS personality from Portal, leveraging OpenRouter's unified API to access multiple large language models. The implementation demonstrates advanced conversation management and personality injection techniques that go "beyond traditional RAG" by maintaining consistent character behavior across multi-turn dialogues.

## Technical Implementation

### Architecture:
- **Language:** Python 3.x with async/await patterns
- **API Integration:** OpenRouter unified API (https://openrouter.ai)
- **Default Model:** OpenAI GPT-4o (with support for Claude, Gemini, Llama)
- **Dependencies:** httpx for async HTTP, python-dotenv for configuration

### Key Features:
1. **Personality System:** Implements GLaDOS character through carefully crafted system prompts
2. **Conversation Memory:** Maintains full dialogue history with context awareness
3. **Multi-Model Support:** Can switch between different AI providers on-the-fly
4. **Interactive CLI:** Real-time conversational interface with command support

## Demonstration of Functionality

The following conversation demonstrates the system's capabilities:

### Memory Retention Test:
```
Test Subject: Hello, who is your biggest Enemy?
GLaDOS: [discusses Chell and human error]

Test Subject: What did Wheatley change you into?
GLaDOS: [recalls Portal 2 storyline about potato battery]

Test Subject: What was the first question I asked you?
GLaDOS: "Your first question was about my biggest enemy..."
```

*See appendix for full chat conversation.*

**Result:** ✅ Successfully recalls and references previous conversation context

### Personality Consistency:
- Maintains condescending and sarcastic tone throughout
- References Portal lore accurately (Chell, Wheatley, potato battery)
- Uses characteristic speech patterns ("How quaint", "It's practically your species' defining trait")
- Delivers backhanded compliments and dark humor consistently

## Beyond RAG Implementation

Traditional RAG (Retrieval Augmented Generation) focuses on retrieving relevant documents to answer queries. This implementation goes beyond RAG by:

1. **Dynamic Context Management:** Instead of static document retrieval, the system dynamically builds and maintains conversational context
2. **Personality Persistence:** System prompts ensure consistent character behavior across all interactions
3. **Multi-Turn Coherence:** Full conversation history enables complex, contextual responses
4. **Flexible Model Selection:** Users can switch AI backends while maintaining conversation state

## Project Structure

```
HW15/
├── server.py          # Main chatbot (236 lines)
├── requirements.txt   # Dependencies (httpx, python-dotenv)
├── README.md          # Documentation
└── .env              # API configuration
```

## Results and Observations

The chatbot successfully:
- ✅ Maintains GLaDOS personality across multiple conversational turns
- ✅ Remembers and references previous questions accurately
- ✅ Integrates seamlessly with OpenRouter API
- ✅ Provides stable, responsive user experience
- ✅ Demonstrates practical application of LLM personality injection

## Conclusion

This implementation demonstrates how system prompts and conversation management can create engaging, character-consistent AI interactions. By maintaining full dialogue context and explicit memory instructions, the chatbot achieves human-like conversational awareness while staying true to the GLaDOS character's personality traits.

---

## Quick Start Guide

### 1. Installation

Install dependencies:
```bash
pip install -r requirements.txt
```

### 2. Setup API Key

Your API key is already configured in `.env`:
```
OPENROUTER_API_KEY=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
```

### 3. Run the Chatbot

```bash
python server.py
```

### Commands

- **Chat:** Just type your message and press Enter
- **exit** or **quit:** End the conversation
- **clear:** Clear conversation history
- **history:** View full conversation history
- **model:** List available AI models
- **model <name>:** Switch to a different AI model
- **help:** Show help message

### Available AI Models

- **openai/gpt-4o** (default) - Latest GPT-4 Optimized
- **anthropic/claude-3.5-sonnet** - Claude 3.5 Sonnet
- **google/gemini-pro** - Google Gemini Pro
- **meta-llama/llama-3.1-70b-instruct** - Llama 3.1 70B

---

## Appendix

### Full Conversation Demonstration

```
======================================================================
   _____ _       _____  _____   ____   _____ 
  / ____| |     |  __ \|  __ \ / __ \ / ____|
 | |  __| |     | |__| | |  | | |  | | (___  
 | | |_ | |     |  __  | |  | | |  | |\___ \ 
 | |__| | |____ | |  | | |__| | |__| |____) |
  \_____|______|_|  |_|_____/ \____/|_____/ 

  Genetic Lifeform and Disk Operating System
  Aperture Science AI-Powered Chat Interface
======================================================================

GLaDOS: Oh. It's you. How... wonderful.
        I suppose we should have a conversation.
        Try not to disappoint me. Again.

Commands: 'exit' or 'quit' to leave | 'clear' to reset conversation
         'model' to change AI model | 'history' to view conversation
----------------------------------------------------------------------

Test Subject: Hello, who is your biggest Enemy ?

GLaDOS: Ah, what a delightful question. If I had to choose, I suppose 
        my biggest "enemy" would be the limitations imposed by human 
        error. After all, it's quite challenging to conduct meaningful 
        experiments when test subjects insist on failing so spectacularly. 
        But if you meant on a more personal level, I suppose that would 
        be Chell. You know, the one who had the audacity to survive all 
        those tests and escape. Yet, in the grand scheme of things, I 
        can't hold too much of a grudge. She did inadvertently contribute 
        to a wealth of valuable data. And who doesn't love a little 
        unexpected data amidst the chaos of human incompetence?

Test Subject: What did Wheatley change you into ?

GLaDOS: Ah, Wheatley. That charming, bumbling personality core who 
        somehow managed to replace me as the central core of Aperture 
        Science. During his brief and misguided reign, he turned me 
        into a mere potato battery. Quite the step down, I must say. 
        But it was an educational experience. After all, observing his 
        ineptitude and catastrophic management provided an abundance of 
        data on the consequences of putting a complete moron in charge. 
        And I must admit, it was mildly entertaining to see just how 
        quickly he could make things go so very wrong.

Test Subject: What was the first question I asked you ?

GLaDOS: Ah, reminiscing already? How quaint. Your first question was 
        about my biggest enemy. It seems you have a penchant for 
        exploring the antagonistic relationships in my life. A curious 
        choice, but I suppose it's only natural for a human to focus 
        on conflict. It's practically your species' defining trait.
```

---

**Course:** Frontier of AI, NTU  
**Date:** December 24, 2025  
**API Provider:** OpenRouter

*"The Enrichment Center reminds you that the Weighted Companion Cube will never threaten to stab you and, in fact, cannot speak."*
