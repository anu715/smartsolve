"""
Test script to verify gemini-2.5-pro model is working
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables from agent directory
agent_dir = r"C:\agentathon\agent"
env_path = os.path.join(agent_dir, ".env")
load_dotenv(env_path)

# Get API key
api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ ERROR: No API key found in environment variables")
    print("Please set GEMINI_API_KEY or GOOGLE_API_KEY in your .env file")
    exit(1)

print(f"✅ API Key found: {api_key[:10]}...")

# Test with google-genai SDK
try:
    from google import genai
    
    print("\n🔧 Initializing Gemini client...")
    client = genai.Client(api_key=api_key)
    
    print("📡 Testing gemini-1.5-pro model...")
    response = client.models.generate_content(
        model='gemini-1.5-pro',
        contents='Say "Hello, I am Gemini 1.5 Pro!" in a friendly way.'
    )
    
    print("\n✅ SUCCESS! Model response:")
    print("-" * 50)
    print(response.text)
    print("-" * 50)
    print("\n✨ gemini-1.5-pro is working correctly!")
    
except ImportError:
    print("\n⚠️  google-genai SDK not found, trying legacy SDK...")
    try:
        import google.generativeai as genai
        
        print("🔧 Configuring legacy Gemini SDK...")
        genai.configure(api_key=api_key)
        
        print("📡 Testing gemini-1.5-pro model...")
        model = genai.GenerativeModel('gemini-1.5-pro')
        response = model.generate_content('Say "Hello, I am Gemini 1.5 Pro!" in a friendly way.')
        
        print("\n✅ SUCCESS! Model response:")
        print("-" * 50)
        print(response.text)
        print("-" * 50)
        print("\n✨ gemini-1.5-pro is working correctly!")
        
    except Exception as e:
        print(f"\n❌ ERROR with legacy SDK: {e}")
        
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nPossible issues:")
    print("1. API quota exceeded (429 error)")
    print("2. Invalid API key")
    print("3. Model name incorrect")
    print("4. Network connectivity issue")
