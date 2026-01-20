Software Setup Assistance Chatbot
About the Project

When beginners install development and programming tools, they often face issues after installation.
Tools such as compilers, IDEs, databases, and runtime environments usually require additional setup steps like permissions, environment variables, system settings, or background services.

Even though many tutorials are available online, especially on YouTube, users still get confused because:

software versions change frequently,

screens and options look different,

and some important steps are skipped or assumed.

In this project, I focused on commonly used beginner tools such as Android Studio, Node.js, and MongoDB as example cases, since these tools are widely used by students and often cause confusion during setup.

To solve this problem, I built a simple AI-powered chatbot that helps users understand:

why setup steps may look different,

what common mistakes beginners make,

and what to check when something doesn’t work.

Instead of searching through multiple videos or articles, users can ask questions in text and get clear, guided answers.

Objective

The main goal of this project is to:

help beginners during software setup,

reduce confusion caused by outdated tutorials,

give clear explanations for common installation problems,

and demonstrate how AI can be used in a practical, real-world scenario.

The focus of this project is on clarity and usefulness, not on building a complex user interface.

Target Users

This chatbot is useful for:

students who are new to programming,

beginners installing development tools for the first time,

users confused when tutorial steps don’t match their screen,

anyone struggling with permissions, PATH variables, or system settings.

How the Chatbot Works

The user asks a question in the terminal

The chatbot loads a setup guide (setup_guide.txt)

This guide is passed to a cloud-based LLM as context

The LLM generates an answer based on the guide

The response is shown to the user

This approach helps the chatbot give relevant and controlled answers instead of random AI responses.
AI and Tools Used

Programming Language: Python

LLM Platform: Groq AI

Model Used: LLaMA 3.1 (llama-3.1-8b-instant)

Groq was used because it provides free and fast access to cloud-hosted large language models, which is suitable for learning, testing, and demonstrations without requiring paid credits.
Limitations

The chatbot runs only in the terminal

It supports only the tools included in the setup guide

No web or graphical interface is implemented

Future Improvements

Add screenshot-based troubleshooting

Extend support to more software tools

Convert the chatbot into a web-based application

Deploy the same architecture using Azure OpenAI or AWS Bedrock

Key Learnings

Learned how to integrate a cloud-based LLM into a Python project

Understood how prompt design affects response quality

Gained experience handling real API changes and limitations

Learned to design AI systems with a focus on user clarity

Conclusion

This project demonstrates how AI can be used in a simple and practical way to help beginners during software setup.
Instead of building a complex system, the focus was on solving a real and common problem clearly and effectively.