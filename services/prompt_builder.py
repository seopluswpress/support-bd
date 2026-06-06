def build_prompt(system_prompt,file_description,dataset_summary,user_prompt):
    return f'''SYSTEM PROMPT:
{system_prompt}

DATASET DESCRIPTION:
{file_description}

DATASET STRUCTURE:
{dataset_summary}

USER REQUEST:
{user_prompt}

Analyze thoroughly and provide evidence-based findings.
'''
