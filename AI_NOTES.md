# AI Usage Notes

## AI Tools Used

- ChatGPT

## AI Assisted Tasks

- Discussed project structure.
- Helped design FastAPI endpoints.
- Suggested improvements for project organization.
- Suggested API response improvements.
- Helped create unit tests.
- Helped improve README documentation.

## What I Implemented and Verified

- Implemented all API endpoints.
- Tested every endpoint using Swagger UI.
- Fixed import issues.
- Improved ID generation logic.
- Verified JSON storage functionality.
- Executed and verified unit tests.

## AI Suggestions I Modified

Instead of generating IDs using:

len(expenses) + 1

I improved the logic by generating the next ID based on the maximum existing ID to avoid duplicate IDs after deletion.

## AI Suggestions Not Used

I chose not to introduce a separate service layer because the assignment is intentionally small and keeping the architecture simple improves readability.