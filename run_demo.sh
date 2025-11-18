#!/bin/bash

# Run the script with sample questions
echo "Running AmbedkarGPT demo..."
echo "============================"

# Question 1
echo -e "\nQuestion 1: What is the main argument about shastras?"
python main.py --query "What is the main argument about shastras?"

# Question 2
echo -e "\nQuestion 2: What does the text say about social reform?"
python main.py --query "What does the text say about social reform?"

# Question 3
echo -e "\nQuestion 3: What is the comparison made about the gardener?"
python main.py --query "What is the comparison made about the gardener?"

echo -e "\nDemo complete!"
