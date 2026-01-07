from job_bot import JobApplicationBot
import os

def test_setup():
    print("Testing AI Job Application Bot Setup...")
    
    # Check environment variables
    required_vars = ['OPENAI_API_KEY', 'USER_NAME', 'USER_EMAIL']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        print("Please update your .env file")
        return False
    
    # Test AI connection
    try:
        bot = JobApplicationBot()
        response = bot.get_ai_response("What is your name?")
        print(f"✅ AI Response Test: {response}")
    except Exception as e:
        print(f"❌ AI Connection Failed: {e}")
        return False
    
    # Test WebDriver
    try:
        bot.setup_driver()
        bot.driver.get("https://www.google.com")
        print("✅ WebDriver Test: Success")
        bot.driver.quit()
    except Exception as e:
        print(f"❌ WebDriver Failed: {e}")
        return False
    
    print("✅ All tests passed! Bot is ready to use.")
    return True

if __name__ == "__main__":
    test_setup()