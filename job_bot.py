import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from openai import OpenAI
from dotenv import load_dotenv
import json

class JobApplicationBot:
    def __init__(self):
        load_dotenv()
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.user_data = {
            'name': os.getenv('USER_NAME'),
            'email': os.getenv('USER_EMAIL'),
            'phone': os.getenv('USER_PHONE'),
            'linkedin': os.getenv('USER_LINKEDIN'),
            'resume_path': os.getenv('USER_RESUME_PATH')
        }
        self.driver = None
        
    def setup_driver(self):
        options = webdriver.ChromeOptions()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        return self.driver
    
    def get_ai_response(self, question, context=""):
        prompt = f"""
        You are helping fill out a job application. Answer this question professionally and concisely:
        
        Question: {question}
        Context: {context}
        
        User Profile:
        - Name: {self.user_data['name']}
        - Email: {self.user_data['email']}
        - Phone: {self.user_data['phone']}
        - LinkedIn: {self.user_data['linkedin']}
        
        Provide a direct, professional answer suitable for a job application.
        """
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    
    def detect_form_fields(self):
        fields = []
        
        # Common input selectors
        selectors = [
            "input[type='text']",
            "input[type='email']",
            "input[type='tel']",
            "textarea",
            "select"
        ]
        
        for selector in selectors:
            elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
            for element in elements:
                if element.is_displayed():
                    field_info = {
                        'element': element,
                        'type': element.get_attribute('type') or element.tag_name,
                        'name': element.get_attribute('name') or '',
                        'placeholder': element.get_attribute('placeholder') or '',
                        'label': self.get_field_label(element)
                    }
                    fields.append(field_info)
        
        return fields
    
    def get_field_label(self, element):
        # Try to find associated label
        try:
            element_id = element.get_attribute('id')
            if element_id:
                label = self.driver.find_element(By.CSS_SELECTOR, f"label[for='{element_id}']")
                return label.text
        except:
            pass
        
        # Try to find nearby text
        try:
            parent = element.find_element(By.XPATH, "..")
            return parent.text.split('\n')[0][:100]
        except:
            return ""
    
    def fill_basic_fields(self, field):
        field_text = (field['label'] + ' ' + field['name'] + ' ' + field['placeholder']).lower()
        
        if any(keyword in field_text for keyword in ['name', 'full name', 'first name', 'last name']):
            return self.user_data['name']
        elif any(keyword in field_text for keyword in ['email', 'e-mail']):
            return self.user_data['email']
        elif any(keyword in field_text for keyword in ['phone', 'telephone', 'mobile']):
            return self.user_data['phone']
        elif any(keyword in field_text for keyword in ['linkedin', 'profile']):
            return self.user_data['linkedin']
        
        return None
    
    def fill_form(self, url):
        self.driver.get(url)
        time.sleep(3)
        
        fields = self.detect_form_fields()
        
        for field in fields:
            try:
                # Skip if already filled
                if field['element'].get_attribute('value'):
                    continue
                
                # Try basic field filling first
                basic_value = self.fill_basic_fields(field)
                if basic_value:
                    field['element'].clear()
                    field['element'].send_keys(basic_value)
                    continue
                
                # Use AI for complex fields
                question = f"{field['label']} {field['placeholder']} {field['name']}"
                if question.strip():
                    ai_response = self.get_ai_response(question)
                    
                    if field['type'] == 'select':
                        # Handle dropdown
                        options = field['element'].find_elements(By.TAG_NAME, "option")
                        best_match = None
                        for option in options:
                            if ai_response.lower() in option.text.lower():
                                best_match = option
                                break
                        if best_match:
                            best_match.click()
                    else:
                        field['element'].clear()
                        field['element'].send_keys(ai_response)
                
                time.sleep(0.5)
                
            except Exception as e:
                print(f"Error filling field: {e}")
                continue
    
    def upload_resume(self):
        try:
            file_inputs = self.driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
            for file_input in file_inputs:
                if file_input.is_displayed():
                    file_input.send_keys(self.user_data['resume_path'])
                    time.sleep(2)
                    break
        except Exception as e:
            print(f"Resume upload failed: {e}")
    
    def submit_application(self):
        try:
            submit_buttons = self.driver.find_elements(By.CSS_SELECTOR, 
                "button[type='submit'], input[type='submit'], button:contains('Submit'), button:contains('Apply')")
            
            for button in submit_buttons:
                if button.is_displayed() and button.is_enabled():
                    button.click()
                    time.sleep(3)
                    return True
        except Exception as e:
            print(f"Submit failed: {e}")
        return False
    
    def apply_to_job(self, url):
        try:
            self.setup_driver()
            print(f"Processing application at: {url}")
            
            self.fill_form(url)
            self.upload_resume()
            
            # Ask user before submitting
            submit = input("Submit application? (y/n): ").lower() == 'y'
            if submit:
                success = self.submit_application()
                print("Application submitted!" if success else "Submit failed")
            
            time.sleep(5)
            
        except Exception as e:
            print(f"Application error: {e}")
        finally:
            if self.driver:
                self.driver.quit()

if __name__ == "__main__":
    bot = JobApplicationBot()
    
    # Example usage
    job_url = input("Enter job application URL: ")
    bot.apply_to_job(job_url)