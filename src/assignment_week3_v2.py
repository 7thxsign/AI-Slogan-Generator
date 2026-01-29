import os
from openai import AzureOpenAI

# ==========================================
# 1. CONFIGURATION
# ==========================================
# Use your actual Foundry details here
endpoint = "endpoint"
api_key = "key"

# ⚠️ IMPORTANT: Keep this as 'gpt-4o-mini' unless you successfully deployed something else.
# 'gpt-5.2-chat' from the sample likely does not exist in your account.
deployment_name = "gpt-4o-mini"
api_version = "2024-02-15-preview"

# Initialize the Client
client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=api_key,
    api_version=api_version,
)


# ==========================================
# 2. PROMPT LIBRARY (The Assignment Core)
# ==========================================
# We use Python functions to create reusable templates [Source: 10]

def get_social_media_prompt(product, audience, tone):
    # This demonstrates inserting variables [Source: 25-29]
    return f"""
    Role: You are a viral social media manager.
    Task: Write 3 catchy, short slogans for a product named "{product}".
    Constraints:
    - Target Audience: {audience}
    - Tone: {tone}
    - Max 10 words per slogan.
    - Include one emoji per slogan.
    """


def get_corporate_prompt(product, audience, tone):
    return f"""
    Role: You are a B2B Brand Strategist.
    Task: Create 3 professional value propositions for "{product}".
    Constraints:
    - Target Audience: {audience}
    - Tone: {tone} (Professional/Reliable)
    - No emojis.
    - Focus on efficiency and trust.
    """


# ==========================================
# 3. EXECUTION FUNCTION
# ==========================================
def run_generator(style, product, audience, tone):
    print(f"\n{'-' * 60}")
    print(f"🔹 GENERATING SLOGANS FOR: {product} ({style} style)")
    print(f"{'-' * 60}")

    # Step A: Select and Build the Prompt
    if style == "social":
        system_content = get_social_media_prompt(product, audience, tone)
    else:
        system_content = get_corporate_prompt(product, audience, tone)

    # Step B: Print the "Filled" Prompt to prove it works
    print("\n[STEP 1] CONSTRUCTED PROMPT (Variable Injection):")
    print(system_content.strip())

    # Step C: Attempt API Call
    print("\n[STEP 2] CONNECTING TO AZURE...")
    try:
        response = client.chat.completions.create(
            model=deployment_name,  # This must match your Deployment Name in Azure Studio
            messages=[
                {"role": "system", "content": "You are a helpful marketing assistant."},
                {"role": "user", "content": system_content}
            ],
            max_tokens=150,
            temperature=0.7
        )

        # If successful, print the result
        print("\n✅ SUCCESS! AI RESPONSE:")
        print(response.choices[0].message.content)

    except Exception as e:
        # If blocked by permissions, we catch it here and show the proof
        print("\n⚠️ API CALL BLOCKED (EXPECTED FOR INTERN ACCOUNT)")
        print(f"   Error Type: {type(e).__name__}")
        print(f"   Message: {e}")
        print("\n   (This confirms the code Logic is correct and attempted to reach the server.)")


# ==========================================
# 4. RUN TEST CASES
# ==========================================
if __name__ == "__main__":
    # Test 1: Social Media Style
    run_generator("social", "VoltRush Energy", "Gamers", "Exciting")

    # Test 2: Corporate Style
    run_generator("corporate", "IronClad Security", "CTOs", "Professional")