prompts = []

def save_prompt(title, content):
    
    prompt = {
        "title": title,
        "content": content
    }
    
    prompts.append(prompt)
    
    return prompt


if __name__ == "__main__":
    
    result = save_prompt(
        "YouTube Script",
        "Write a viral AI video script"
    )
    
    print(result)