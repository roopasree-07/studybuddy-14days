# Day 12 – Introduction to n8n Workflow Automation

## What I Learned

Today, I explored **n8n**, a visual workflow automation tool that connects different services and AI models using nodes.

### Key Concepts

- **Triggers:** Start a workflow when an event occurs.
- **Action Nodes:** Perform tasks such as fetching data or processing information.
- **JSON:** Transfers structured data between workflow nodes.
- **Expressions:** Dynamically access values using expressions like `{{ $json.title }}`.
- **AI Nodes:** Connect language models to generate AI-powered responses.

## Practical Implementation – StudyBuddy

I built my first n8n workflow to generate simple study notes from Wikipedia content.

### Workflow

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

**Groq Chat Model** was connected to the Basic LLM Chain to generate the response.

### What Each Node Does

1. **Manual Trigger:** Starts the workflow when I click Execute Workflow.
2. **HTTP Request:** Fetches information about Transformer architecture from Wikipedia.
3. **Edit Fields:** Selects the topic title and extracts the first 800 characters.
4. **Basic LLM Chain:** Sends the topic and content to the AI model and generates three beginner-friendly bullet points.
5. **Groq Chat Model:** Provides the language model for generating the response.

### Expressions Used

- `{{ $json.title }}`
- `{{ $json.extract.slice(0, 800) }}`

## Outcome

Successfully created and executed my first visual AI workflow using n8n and Groq.

This helped me understand how a Python-based AI workflow can also be built visually using connected nodes.

**Day 12 Completed!** 🚀
