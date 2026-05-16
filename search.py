from prompts import (
    prompts,
    save_prompt
)

def search_prompts(keyword):
    
    results = []
    
    for prompt in prompts:
        
        if keyword.lower() in prompt["title"].lower():
            results.append(prompt)
    
    return results


if __name__ == "__main__":
    
    save_prompt(
        "AI Thumbnail",
        "Generate cinematic thumbnail prompt"
    )
    
    result = search_prompts("thumbnail")
    
    print(result)