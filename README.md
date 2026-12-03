The Persistent AI Prompt Vault is a structured Python application built to solve a common workflow challenge in generative AI content creation: losing track of effective prompts across multiple sessions. Unlike basic memory-only scripts, this application integrates local JSON file storage to maintain a permanent, searchable database of AI video prompts and scripts.
​Key Features:
• Permanent Data Storage: Automatically saves and loads prompts using a local prompts_database.json file so data persists even after closing the program.
• Category-Based Organization: Allows users to tag and group prompts by genre (e.g., Cinematic, Reels, Storytelling, Study).
• Interactive CLI Menu: Features a continuous loop-driven menu for seamless adding, viewing, and managing of prompt entries.
• Error-Safe File Handling: Uses Python's os and json modules to safely check for existing databases and prevent data loss.
​Technologies & Concepts Used:
• Python 3
• JSON Data Serialization (json module)
• File Handling & OS Path Management (os module)
• Dictionaries, Lists & Control Loops
