
# Day 8 - Document Loading and Summarisation

## What I Learned

1. Learned about LangChain Documents.
2. Understood `page_content` and document metadata.
3. Learned how to load PDF, web pages and TXT files.
4. Understood the context window and token usage.
5. Learned Stuff and Map-Reduce summarisation techniques.

## Practical Tasks Completed

- Loaded a PDF using PyPDFLoader.
- Loaded a web page using WebBaseLoader.
- Loaded a text file using TextLoader.
- Printed document counts and metadata.
- Summarised web content using the Stuff method.
- Summarised PDF pages using the Map-Reduce method.

## Project Task

- Created `studybuddy/loaders.py`.
- Implemented `load_all(folder)` to load PDF and TXT files.
- Added `summarise_chain()` to `studybuddy/chains.py`.
- Added a Summarise My Notes feature to the StudyBuddy app.

## Stuff vs Map-Reduce

| Stuff | Map-Reduce |
|---|---|
| Combines content into one prompt. | Summarises smaller parts separately. |
| Suitable for smaller documents. | Useful for larger documents. |
| Simple and direct. | Uses multiple steps. |

## Day 8 Outcome

Successfully practised document loading and summarisation and extended StudyBuddy with a notes summarisation feature.
