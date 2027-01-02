# Day 13 – Building My First AI Agent in n8n

## Objective
Built my first AI Agent using n8n as part of the 14 Days AI Agent Challenge.

## Concepts Learned
- Difference between Basic LLM Chain and AI Agent.
- How AI Agents make decisions and select tools.
- Chat Model as the brain of an AI Agent.
- Simple Memory for maintaining conversation context.
- Tool integration with AI Agents.
- Customising agent behaviour using System Messages.
- Inspecting execution logs.

## Workflow Components
1. Chat Trigger
2. AI Agent
3. Groq Chat Model
4. Simple Memory (Context Window Length: 5)
5. Wikipedia Tool
6. Calculator Tool

## StudyBuddy AI Agent
Created a beginner-friendly AI study assistant with the following behaviour:

- Uses Wikipedia for background facts and dates.
- Uses Calculator for mathematical calculations.
- Remembers previous conversation details.
- Provides simple and clear explanations.
- Ends explanations with a check-your-understanding question.

## Testing

### Test 1 – Conversation
Input: Hi! Today I am studying attention mechanisms.

Purpose: Test conversation handling and memory.

### Test 2 – Wikipedia
Input: Who introduced the Transformer paper and when?

Purpose: Test Wikipedia tool integration.

### Test 3 – Calculator
Input: If an attention matrix is 512 by 512, how many cells is that?

Expected result: 262,144 cells.

Purpose: Test automatic Calculator tool selection.

### Test 4 – Memory
Input: What topic did I say I am studying today?

Expected result: Attention mechanisms.

Purpose: Test conversation memory.

## What I Learned
- How AI Agents differ from fixed LLM Chains.
- How agents select tools based on user questions.
- How Simple Memory maintains conversation context.
- How to connect external tools to an AI Agent.
- How to inspect workflow execution logs.

## Project Update
**StudyBuddy v0.3**

Created an AI Agent workflow using n8n, Groq, Simple Memory, Wikipedia and Calculator.

## Files
- `n8n/day13-studybuddy-agent.json`
- `daily/day13.md`
