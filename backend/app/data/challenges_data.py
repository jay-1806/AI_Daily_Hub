challenges = [
    {
        "id": 1,
        "title": "Build a Prompt Optimizer",
        "description": "Create a simple tool that takes a user's prompt and suggests 3 improvements to make it more effective for AI models. Use basic string manipulation and add specific instructions like 'be more specific' or 'add context'.",
        "difficulty": "Beginner",
        "timeEstimate": "15 minutes",
        "category": "AI Prompting",
        "hints": [
            "Start with a simple HTML input field",
            "Use JavaScript to analyze the prompt length",
            "Display suggestions based on common patterns"
        ],
        "solution": "Check if prompt is too short (< 20 chars), lacks context, or is too vague. Suggest adding specific details, context, and desired output format."
    },
    {
        "id": 2,
        "title": "Compare AI Image Generators",
        "description": "Research and create a comparison table for DALL-E, Midjourney, and Stable Diffusion. Include pricing, speed, quality, and ease of use. Present your findings in a simple HTML table or document.",
        "difficulty": "Beginner",
        "timeEstimate": "20 minutes",
        "category": "Research",
        "hints": [
            "Visit each tool's official website for pricing",
            "Check Reddit or Twitter for user opinions on quality",
            "Create a simple 4-column table (Tool, Price, Speed, Quality)"
        ],
        "solution": "DALL-E: $15/115 images, fast, good quality via ChatGPT. Midjourney: $10-60/mo, slower, artistic. SD: Free/self-host, variable speed, technical."
    },
    {
        "id": 3,
        "title": "Analyze GPT vs Claude Responses",
        "description": "Take the same prompt and send it to ChatGPT and Claude. Document differences in response length, tone, structure, and accuracy. Write a 200-word analysis comparing which is better for different use cases.",
        "difficulty": "Intermediate",
        "timeEstimate": "30 minutes",
        "category": "AI Analysis",
        "hints": [
            "Use a complex prompt that requires reasoning",
            "Count words in each response",
            "Note if one is more conversational vs formal",
            "Check which provides more actionable advice"
        ],
        "solution": "ChatGPT tends to be more conversational and creative. Claude excels at analysis, following complex instructions, and nuanced reasoning. GPT better for brainstorming, Claude better for technical accuracy."
    },
    {
        "id": 4,
        "title": "Create an AI News Summarizer",
        "description": "Build a simple web page that takes an AI news article URL and displays a 3-sentence summary. You can simulate this by manually writing summaries for 3 sample articles.",
        "difficulty": "Beginner",
        "timeEstimate": "25 minutes",
        "category": "Web Development",
        "hints": [
            "Create an input field for URL and a button",
            "Store 3 pre-made summaries in an object/dictionary",
            "Display the summary when button is clicked",
            "Add basic styling to make it look professional"
        ],
        "solution": "Use JavaScript to match input URL to pre-stored summaries. Display in a formatted div with nice styling. Focus on clean UI and user feedback."
    },
    {
        "id": 5,
        "title": "Design an AI Tool Recommendation Quiz",
        "description": "Create a 5-question quiz that recommends an AI tool based on user answers. Questions should cover use case, budget, technical skill, and preferences.",
        "difficulty": "Intermediate",
        "timeEstimate": "40 minutes",
        "category": "Interactive",
        "hints": [
            "Start with 5 multiple choice questions",
            "Assign points to each answer",
            "Calculate total score to determine recommendation",
            "Show different tools based on score ranges"
        ],
        "solution": "Q1: Use case (writing/coding/images). Q2: Budget (free/paid). Q3: Skill level. Q4: Speed vs quality. Q5: Privacy concerns. Map scores to tool recommendations."
    }
]